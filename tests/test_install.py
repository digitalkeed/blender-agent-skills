import argparse
from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('studio_install',ROOT/'install.py')
INSTALL=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(INSTALL)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name).resolve()
        self.dest=self.base/'skills'
        self.output=io.StringIO()
        self.redirect=redirect_stdout(self.output);self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__,None,None,None)

    def test_install_is_complete_and_links_are_local(self):
        INSTALL.install(self.dest)
        self.assertEqual(len(list(self.dest.glob('*/SKILL.md'))),8)
        for instructions in self.dest.glob('*/SKILL.md'):
            for link in re.findall(r'\]\(([^)]+)\)',instructions.read_text()):
                if '://' not in link:
                    self.assertTrue((instructions.parent/link).exists(),(instructions,link))
        resources=self.dest/'3d-art-director/resources'
        self.assertEqual((resources/'scene_audit.py').read_bytes(),(ROOT/'shared/blender-scripts/scene_audit.py').read_bytes())
        self.assertEqual((resources/'build_examples.py').read_bytes(),(ROOT/'shared/blender-scripts/build_examples.py').read_bytes())

    def test_dry_run_does_not_create_destination(self):
        INSTALL.install(self.dest,dry_run=True)
        self.assertFalse(self.dest.exists())

    def test_existing_skill_is_preserved_without_partial_install(self):
        existing=self.dest/'3d-lighting';existing.mkdir(parents=True)
        (existing/'SKILL.md').write_text('my existing skill')
        with self.assertRaises(FileExistsError): INSTALL.install(self.dest)
        self.assertEqual((existing/'SKILL.md').read_text(),'my existing skill')
        self.assertEqual([p.name for p in self.dest.iterdir()],['3d-lighting'])

    def test_unrelated_files_survive_rollback(self):
        self.dest.mkdir();(self.dest/'unrelated.txt').write_text('keep')
        original=Path.rename
        calls=[]
        def fail_second(path,target):
            calls.append(path)
            if len(calls)==2: raise OSError('simulated failure')
            return original(path,target)
        with patch.object(Path,'rename',fail_second):
            with self.assertRaises(OSError): INSTALL.install(self.dest)
        self.assertEqual([p.name for p in self.dest.iterdir()],['unrelated.txt'])
        self.assertEqual((self.dest/'unrelated.txt').read_text(),'keep')

    def test_scope_and_agent_select_expected_paths(self):
        args=argparse.Namespace(dest=None,agent='codex',scope='project',project_root=self.base)
        self.assertEqual(INSTALL.destination(args),self.base/'.agents/skills')
        args.agent='claude'
        self.assertEqual(INSTALL.destination(args),self.base/'.claude/skills')
        args.scope='user'
        with patch.object(Path,'home',return_value=self.base/'home'):
            self.assertEqual(INSTALL.destination(args),self.base/'home/.claude/skills')
        args.dest=self.base/'custom'
        self.assertEqual(INSTALL.destination(args),args.dest)


if __name__=='__main__': unittest.main()
