import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cases
import collect


class QATests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def test_exact_coverage(self):
        suites = cases.groups()
        all_cases = [n for k,v in suites.items() if k not in ('qa-18','qa-guardrails') for n in v]
        self.assertEqual(len(all_cases),18)
        self.assertCountEqual(all_cases,suites['qa-18'])
        self.assertEqual(len(suites['qa-guardrails']),6)
        self.assertFalse(set(cases.GUARDS).intersection(all_cases))

    def test_workflow_selectors(self):
        workflow = (cases.ROOT/'.github/workflows/validate-native.yml').read_text()
        matrix = json.loads(re.search(r"""inputs.ui_focus == 'qa-18' && '([^']+)'""", workflow)[1])
        self.assertCountEqual(matrix,['qa-core','qa-pan','qa-saved-widget','qa-custom-widget'])
        self.assertIn('default: qa-18', workflow)
        self.assertNotIn('self-hosted',workflow)
        self.assertNotIn('xcode-27',workflow)
        self.assertIn('screen-check-{0}',workflow)
        self.assertIn('TEST_RUNNER_ELSEPIN_LIVE_CYCLING: '+chr(36)+"{{ (matrix.suite == 'qa-core'",workflow)
        for key in matrix+['qa-guardrails']:
            output = subprocess.check_output([sys.executable,str(cases.ROOT/'qa/cases.py'),key],text=True)
            self.assertEqual(output.splitlines(),cases.groups()[key])

    def test_missing_and_skipped_do_not_pass(self):
        method = cases.groups()['qa-pan'][0]
        (self.folder/'selected-tests.txt').write_text(method+'\n')
        log = self.folder/'ui-tests.log'
        for state in ['skipped','failed','started','passed']:
            log.write_text("Test Case '-["+method.replace('/',' ')+"]' "+state+'\n')
            if state=='passed':
                cases.check_results(self.folder,'qa-pan')
            else:
                with self.assertRaises(ValueError):
                    cases.check_results(self.folder,'qa-pan')
        log.unlink()
        with self.assertRaises(ValueError):
            cases.check_results(self.folder,'qa-pan')

    def test_attempts_and_images(self):
        names = cases.groups()['qa-core'][:4]
        outcomes = dict(zip(names,[['failed','passed'],['skipped'],['failed'],[]]))
        (self.folder/'outcomes.json').write_text(json.dumps(outcomes))
        sub = self.folder/'attachments'
        sub.mkdir()
        (sub/'one frame.png').touch()
        attachments = [{'exportedFileName':name,'suggestedHumanReadableName':'<test>'}
                       for name in ['one frame.png','missing.png']]
        (sub/'manifest.json').write_text(json.dumps([{'testIdentifier':names[0]+'()','attachments':attachments}]))
        record = collect.summarize(self.folder,names)
        self.assertEqual([row[1] for row in record],['retry-pass','skip','fail','incomplete'])
        self.assertEqual(record[0][-1],'1/2')
        report = (self.folder/'review.html').read_text(encoding='utf-8')
        self.assertIn('one%20frame.png',report)
        self.assertIn('&lt;test&gt;',report)
        self.assertIn('Missing screen evidence',report)

    def test_run_metadata_uses_the_workflow_path(self):
        data = dict(head_sha='abc',head_branch='qa/fix-18',status='completed',
                    conclusion='success',display_title='Validate Elsepin · qa-pan',
                    html_url='https://github.com/N3moStudio/Elsepin-QA',run_attempt=2,
                    path='.github/workflows/validate-native.yml')
        with patch.object(collect.subprocess,'check_output',return_value=json.dumps(data)) as command:
            info = collect.run_info(123)
        self.assertEqual(info['attempt'],2)
        self.assertEqual(info['path'],data['path'])
        self.assertEqual(command.call_args.args[0],['gh','api','repos/N3moStudio/Elsepin-QA/actions/runs/123'])

    def test_missing_artifacts_leave_all_18_unverified(self):
        info = dict(path='.github/workflows/validate-native.yml',status='completed',attempt=1,
                    displayTitle='Validate Elsepin · qa-18',headSha='abc',headBranch='qa/fix-18',
                    conclusion='failure',url='https://github.com/N3moStudio/Elsepin-QA')
        with patch.object(collect,'CACHE',self.folder),patch.object(collect,'run_info',return_value=info), \
             patch.object(collect,'download',return_value=False), patch('builtins.print'):
            self.assertEqual(collect.fetch(123,False,None),1)
        rows = (self.folder/'123-1/summary.csv').read_text().splitlines()[1:]
        self.assertEqual(len(rows),18)
        self.assertTrue(all(',incomplete,' in line for line in rows))

    def test_skill_format(self):
        skills = list((cases.ROOT/'.agents/skills').glob('*/SKILL.md'))
        self.assertEqual(len(skills),13)
        for path in skills:
            self.assertLess(path.stat().st_size,48000)
            name = path.parent.name
            self.assertRegex(name,r'^elsepin-[a-z0-9]+(-[a-z0-9]+)*$')
            self.assertRegex(path.read_text(encoding='utf-8'),rf'^---\nname: {name}\ndescription: [^\n]{{1,1024}}\n---\n')
