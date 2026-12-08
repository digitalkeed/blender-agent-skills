#!/usr/bin/env python3
"""Install the eight local skill folders, with no downloads or config edits."""
import argparse
from pathlib import Path
import shutil
import tempfile

ROOT=Path(__file__).resolve().parent


def destination(args):
    if args.dest:
        return args.dest.expanduser().resolve()
    config='.agents' if args.agent=='codex' else '.claude'
    base=Path.home() if args.scope=='user' else args.project_root.expanduser().resolve()
    return base/config/'skills'


def install(dest, dry_run=False):
    sources=sorted(p for p in (ROOT/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').is_file())
    if len(sources)!=8:
        raise ValueError('Expected the complete eight-skill collection beside install.py.')
    conflicts=[p.name for p in sources if (dest/p.name).exists() or (dest/p.name).is_symlink()]
    if conflicts:
        raise FileExistsError('Existing skills would be overwritten: '+', '.join(conflicts)+'. Choose a new destination or remove those installations after reviewing them.')
    for source in sources:
        print(('Would install ' if dry_run else 'Installing ')+source.name+' -> '+str(dest/source.name))
    if dry_run:
        return
    dest.mkdir(parents=True,exist_ok=True)
    committed=[]
    with tempfile.TemporaryDirectory(prefix='.blender-skills-',dir=str(dest)) as staging:
        staging=Path(staging)
        for source in sources:
            shutil.copytree(source,staging/source.name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        main=staging/'3d-art-director'
        resources=main/'resources';resources.mkdir()
        for filename in ['scene_audit.py','build_examples.py']:
            shutil.copy2(ROOT/'shared/blender-scripts'/filename,resources/filename)
        shutil.copy2(ROOT/'evaluations/briefs.md',resources/'briefs.md')
        instructions=main/'SKILL.md'
        content=instructions.read_text().replace('../../shared/blender-scripts/scene_audit.py','resources/scene_audit.py').replace('../../shared/blender-scripts/build_examples.py','resources/build_examples.py').replace('../../evaluations/briefs.md','resources/briefs.md')
        instructions.write_text(content)
        try:
            for source in sources:
                target=dest/source.name
                # Recheck immediately before committing each new folder.
                if target.exists() or target.is_symlink():
                    raise FileExistsError(str(target))
                (staging/source.name).rename(target)
                committed.append(target)
        except Exception:
            for path in committed:
                shutil.rmtree(path)
            raise
    print('Installed 8 skills. Open a new agent session if they are not discovered yet.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agent',choices=['codex','claude'],required=True)
    parser.add_argument('--scope',choices=['user','project'],default='project')
    parser.add_argument('--project-root',type=Path,default=Path.cwd())
    parser.add_argument('--dest',type=Path,help='Custom skill directory; overrides scope.')
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    try:
        install(destination(args),args.dry_run)
    except (OSError,ValueError) as exc:
        parser.exit(1,str(exc)+'\n')


if __name__=='__main__': main()
