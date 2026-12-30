"""Pruebas unitarias para CommandStore."""

import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from store import CommandStore  # noqa: E402


class TestCommandStore(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.store_path = Path(self.tmp_dir.name) / 'commands.json'
        self.store = CommandStore(path=self.store_path)

    def tearDown(self) -> None:
        self.tmp_dir.cleanup()

    def test_seed_initializes_tabs_settings_and_commands(self) -> None:
        self.assertTrue(self.store_path.exists())
        self.assertGreaterEqual(len(self.store.tabs), 4)
        self.assertGreaterEqual(len(self.store.commands), 5)
        self.assertEqual(self.store.settings['theme'], 'dark')

    def test_add_update_and_delete_command(self) -> None:
        created = self.store.add_command(
            title='Ver uso de disco',
            command='df -h',
            description='Muestra espacio libre en particiones.',
            tab='sistema',
            tags=['disco', 'espacio'],
        )
        self.assertEqual(created['title'], 'Ver uso de disco')
        self.assertEqual(created['tags'], ['disco', 'espacio'])

        updated = self.store.update_command(
            created['id'],
            title='Uso de disco legible',
            command='df -hT',
            description='Incluye tipo de sistema de archivos.',
            tab='sistema',
            tags=['disco'],
        )
        self.assertIsNotNone(updated)
        self.assertEqual(updated['command'], 'df -hT')

        self.assertTrue(self.store.delete_command(created['id']))
        self.assertFalse(self.store.delete_command(created['id']))

    def test_search_matches_description_tags_and_command(self) -> None:
        self.store.add_command(
            title='Reiniciar KWin',
            command='busctl --user call org.kde.KWin /KWin org.kde.KWin reconfigure',
            description='Recarga efectos de escritorio Plasma.',
            tab='sistema',
            tags=['kde', 'plasma'],
        )
        self.assertEqual(len(self.store.filter_commands('all', 'plasma')), 1)
        self.assertEqual(len(self.store.filter_commands('all', 'reconfigure kde')), 1)
        self.assertEqual(len(self.store.filter_commands('docker', 'reconfigure')), 0)

    def test_usage_history_and_recent_ordering(self) -> None:
        c1 = self.store.commands[0]
        c2 = self.store.commands[1]
        self.store.record_usage(c1['id'])
        self.store.record_usage(c2['id'])
        self.store.record_usage(c2['id'])

        recent = self.store.filter_commands('recent', '')
        self.assertEqual(recent[0]['id'], c2['id'])
        self.assertEqual(recent[0]['use_count'], 2)
        self.assertEqual(recent[1]['id'], c1['id'])

    def test_tab_crud_reassigns_commands_on_delete(self) -> None:
        new_tab = self.store.add_tab('Seguridad', '🛡️')
        cmd = self.store.add_command(
            title='Escaneo rápido',
            command='nmap -F 127.0.0.1',
            description='Escanea puertos comunes locales.',
            tab=new_tab['id'],
        )
        self.assertTrue(self.store.rename_tab(new_tab['id'], 'Pentest', '🔐'))
        self.assertTrue(any(t['name'] == 'Pentest' and t['icon'] == '🔐' for t in self.store.tabs))

        self.assertTrue(self.store.delete_tab(new_tab['id'], fallback_tab='sistema'))
        reloaded = CommandStore(path=self.store_path)
        found = next(c for c in reloaded.commands if c['id'] == cmd['id'])
        self.assertEqual(found['tab'], 'sistema')

    def test_settings_persistence(self) -> None:
        self.store.update_settings(theme='light', accent_color='#00e5ff', opacity=0.9, close_on_copy=False)
        reloaded = CommandStore(path=self.store_path)
        self.assertEqual(reloaded.settings['theme'], 'light')
        self.assertEqual(reloaded.settings['accent_color'], '#00e5ff')
        self.assertAlmostEqual(reloaded.settings['opacity'], 0.9)
        self.assertFalse(reloaded.settings['close_on_copy'])


if __name__ == '__main__':
    unittest.main()
