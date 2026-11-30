"""Complete creation uses one note write; fixtures never dispatch hook events."""
import json
import unittest
from unittest.mock import patch
import test_obia as core

obia = core.obia


class CompleteCreationTests(unittest.TestCase):
    setUp = core.MemoryTests.setUp
    invoke = core.MemoryTests.invoke

    def data(self):
        data = core.payload()
        data['sections'] = {'Renderer accounting': 'Use ledger costs. [S1]',
                            'Deferred diagnostics': 'Still deferred. [S1]'}
        return data

    def test_one_persist_and_one_note_write_contains_every_section(self):
        data = self.data()
        with patch.object(obia, 'persist', wraps=obia.persist) as persist, patch.object(obia, 'atomic_write', wraps=obia.atomic_write) as write:
            receipt = obia.save(self.root, data)
        self.assertEqual(persist.call_count, 1)
        note_path = self.root / receipt['path']
        note_writes = [c for c in write.call_args_list if c.args[0] == note_path]
        self.assertEqual(len(note_writes), 1)
        self.assertTrue(receipt['verified'])
        self.assertTrue(receipt['project_index_current'])
        self.assertFalse((self.root / 'OBIA/.history').exists())
        read = obia.read_note(self.root, 'sample', 'cache', expected=receipt['sha256'])
        for title, body in data['sections'].items():
            self.assertIn('## ' + title + '\n\n' + body, read['content'])
        selected = obia.recall(self.root, 'sample', task='cache', focus='renderer ledger')['notes'][0]
        self.assertIn('Renderer accounting', selected['included_sections'])
        self.assertIn('S1', selected['source_definitions'])
        self.assertEqual(selected['sha256'], receipt['sha256'])

    def test_invalid_sections_fail_before_persist_without_partial_note(self):
        cases = [[], {'Resume': 'replace'}, {'sources': 'replace'},
                 {'Details': 'x', 'details': 'y'}, {'Details ###': 'x'},
                 {' Details': 'x'}, {'Details': None}, {'Details': ''},
                 {'Details': '## Injected\ntext'}, {'Details': '[S99]'},
                 {'Details': '```python\nunclosed'}, {'Details': '[[missing]]'},
                 {'Details': '[[../outside]]'}, {'Details': '[[broken'},
                 {'Details': '[[OBIA/project#anchor]]'},
                 {'Details': 'large ' * obia.MAX_BYTES}]
        for custom in cases:
            with self.subTest(custom=str(custom)[:50]), patch.object(obia, 'persist', side_effect=AssertionError('Must validate before persistence')):
                data = self.data(); data['sections'] = custom
                with self.assertRaises(obia.ObiaError): obia.save(self.root, data)
                self.assertFalse((self.root / obia.task_relative('sample', 'cache')).exists())

    def test_balanced_fences_and_existing_links_remain_readable(self):
        other = obia.save(self.root, core.payload(task='storage'))
        data = self.data()
        data['sections']['Code example'] = '```md\n## Not a section\n[[example-not-a-link]]\n```\n\n### Detail\nSee [[OBIA/projects/sample/tasks/storage]]. [S1]'
        saved = obia.save(self.root, data)
        note = obia.read_note(self.root, 'sample', 'cache', expected=saved['sha256'])
        spans = obia.sections(note['content'])
        self.assertNotIn('Not a section', spans)
        self.assertIn('Sources', spans)
        self.assertEqual(obia.source_records(note['content']).keys(), {'S1'})
        self.assertTrue((self.root / other['path']).exists())

    def test_existing_human_note_needs_sha_and_explicit_replacement(self):
        data = self.data(); first = obia.save(self.root, data)
        same = obia.save(self.root, data, first['sha256'])
        self.assertEqual(same['status'], 'unchanged')
        path = self.root / first['path']; original = path.read_text(encoding='utf-8')
        path.write_text(original + '\n## Human observations\n\nPreserve this.\n', encoding='utf-8')
        human = obia.read_note(self.root, 'sample', 'cache')
        for sha in (None, first['sha256'], human['sha256']):
            with self.assertRaises(obia.ObiaError): obia.save(self.root, data, sha)
        self.assertIn('Preserve this.', path.read_text(encoding='utf-8'))
        changed = obia.patch(self.root, 'sample', 'cache', {'sections': {'Renderer accounting': 'Updated. [S1]'}}, human['sha256'])
        self.assertTrue(changed['verified'])
        self.assertIn('Preserve this.', path.read_text(encoding='utf-8'))
        snapshot = self.root / 'OBIA/.history/sample/cache' / (human['sha256'] + '.md')
        self.assertEqual(snapshot.read_text(encoding='utf-8'), human['content'])

    def test_cli_accepts_complete_payload_and_duplicate_json_keys_are_rejected(self):
        receipt = self.invoke('save', '--input', '-', input_data=self.data())
        self.assertTrue(receipt['verified'])
        duplicate = json.dumps(self.data()).replace('"Renderer accounting": "Use ledger costs. [S1]"', '"Renderer accounting": "first", "Renderer accounting": "second"')
        with self.assertRaises(obia.ObiaError): obia.load_payload(duplicate)
        self.assertEqual(obia.load_payload(json.dumps(core.payload())), core.payload())


if __name__ == '__main__':
    unittest.main()
