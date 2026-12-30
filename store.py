"""Capa de persistencia, búsqueda e historial para CmdVault."""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CONFIG_DIR = Path.home() / '.config' / 'cmd-vault'
DEFAULT_STORE_PATH = CONFIG_DIR / 'commands.json'

DEFAULT_ACCENT_PRESETS = [
    ('Cyber Pink', '#ff2a6d'),
    ('Electric Cyan', '#00e5ff'),
    ('Neon Violet', '#b86bff'),
    ('Matrix Green', '#39ff14'),
    ('Solar Amber', '#ffb703'),
]

DEFAULT_SETTINGS = {
    'theme': 'dark',
    'accent_color': '#ff2a6d',
    'opacity': 0.96,
    'close_on_copy': True,
    'font_size': 'normal',
}

DEFAULT_TABS = [
    {'id': 'alejandria', 'name': 'Alejandría', 'icon': '🏛️'},
    {'id': 'sin', 'name': 'Proyectos SIN', 'icon': '🏢'},
    {'id': 'git', 'name': 'Git', 'icon': '🌿'},
    {'id': 'docker', 'name': 'Docker', 'icon': '🐳'},
    {'id': 'sistema', 'name': 'Sistema', 'icon': '⚡'},
    {'id': 'red', 'name': 'Red & SSH', 'icon': '🌐'},
]


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _alejandria_and_sin_commands(now: str) -> list[dict[str, Any]]:
    return [
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Iniciar todo (script principal)',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run start:alejandria',
            'description': 'Arranca el ecosistema local de Alejandría usando scripts/iniciar-alejandria.mjs.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'start', 'dev'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Modo Demo + Cloudflare',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run start:demo',
            'description': 'Inicia Alejandría en modo --demo con túnel Cloudflare.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'demo', 'cloudflare'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Levantar bases de datos',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run db:up',
            'description': 'Inicia CockroachDB y MongoDB con docker compose y backend/.env.local.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'db', 'docker', 'mongo', 'cockroachdb'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Bajar bases de datos',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run db:down',
            'description': 'Detiene los contenedores de CockroachDB y MongoDB sin borrar volúmenes.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'db', 'down'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Backend NestJS (dev)',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run start:backend',
            'description': 'Levanta únicamente el backend NestJS en modo desarrollo con watch.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'backend', 'nestjs'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Frontend Expo (LAN)',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run start:frontend',
            'description': 'Inicia Expo en modo LAN para móvil y web.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'frontend', 'expo', 'lan'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Frontend Web (Expo)',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run start:web',
            'description': 'Levanta el frontend Expo directamente en modo web.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'frontend', 'expo', 'web'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Frontend Expo (--clear caché)',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm --prefix frontend run start:clear',
            'description': 'Inicia Expo limpiando la caché de Metro bundler.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'frontend', 'clear', 'metro'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría: Verificar Backend + Lint Frontend',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm run verificar',
            'description': 'Ejecuta las verificaciones del backend y lint del frontend.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'test', 'lint', 'verificar'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría Backend: Tests Vitest',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm --prefix backend run test',
            'description': 'Ejecuta la suite de pruebas unitarias del backend con Vitest.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'backend', 'vitest', 'test'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría Backend: Typecheck + Lint',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm --prefix backend run typecheck && npm --prefix backend run lint',
            'description': 'Verifica tipos TypeScript y reglas de oxlint en el backend.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'backend', 'typecheck', 'oxlint'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría Backend: Pruebas E2E',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm --prefix backend run test:e2e',
            'description': 'Ejecuta las pruebas end-to-end del backend.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'backend', 'e2e'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría Frontend: Tests Jest + Typecheck',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm --prefix frontend run test && npm --prefix frontend run typecheck',
            'description': 'Corre Jest y tsc --noEmit en el frontend Expo.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'frontend', 'jest', 'typecheck'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Alejandría Frontend: Build Web producción',
            'command': 'cd /var/home/grokster/Proyectos/SIN/alejandria && npm --prefix frontend run build:web',
            'description': 'Exporta la web de Expo optimizada y ejecuta la ofuscación de dist.',
            'tab': 'alejandria',
            'tags': ['alejandria', 'frontend', 'build', 'web'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'DeviceQRGenerator: Levantar con Docker Compose',
            'command': 'cd /var/home/grokster/Proyectos/SIN/DeviceQRGenerator && docker compose up -d',
            'description': 'Inicia backend, frontend y Caddy del proyecto DeviceQRGenerator (CAIN).',
            'tab': 'sin',
            'tags': ['sin', 'deviceqr', 'cain', 'docker'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'MVP-TEVI: Iniciar servidor dev',
            'command': 'cd /var/home/grokster/Proyectos/SIN/MVP-TEVI && npm run dev',
            'description': 'Compila y ejecuta el backend NestJS de MVP-TEVI con llaves y .env.',
            'tab': 'sin',
            'tags': ['sin', 'mvp-tevi', 'dev', 'nest'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Valkiria Second Brain: Inicio rápido',
            'command': 'cd /var/home/grokster/Proyectos/SIN/valkiria-second-brain && ./inicio-rapido.sh',
            'description': 'Ejecuta el script de arranque rápido de Valkiria (Angular + gateway Rust).',
            'tab': 'sin',
            'tags': ['sin', 'valkiria', 'rust', 'angular'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'WikiGenerator: Iniciar proyecto',
            'command': 'cd /var/home/grokster/Proyectos/SIN/WikiGenerator && ./iniciar.sh',
            'description': 'Arranca WikiGenerator mediante su script iniciar.sh.',
            'tab': 'sin',
            'tags': ['sin', 'wiki', 'wikigenerator'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Ir a carpeta de proyectos SIN',
            'command': 'cd /var/home/grokster/Proyectos/SIN && ls -la',
            'description': 'Abre la raíz de todos los proyectos del SIN (Alejandría, MATEO, TEVI, etc.).',
            'tab': 'sin',
            'tags': ['sin', 'proyectos', 'cd'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
    ]


def _seed_commands() -> list[dict[str, Any]]:
    now = _now_iso()
    return _alejandria_and_sin_commands(now) + [
        {
            'id': str(uuid.uuid4()),
            'title': 'Estado corto de Git',
            'command': 'git status -sb',
            'description': 'Muestra la rama actual y los archivos modificados de forma compacta.',
            'tab': 'git',
            'tags': ['git', 'status', 'rama'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Log visual de commits',
            'command': 'git log --oneline --graph --decorate -n 20',
            'description': 'Historial gráfico de los últimos 20 commits con ramas y etiquetas.',
            'tab': 'git',
            'tags': ['git', 'log', 'historial'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Subir rama actual a origin',
            'command': 'git push -u origin "$(git branch --show-current)"',
            'description': 'Publica la rama activa en origin y configura el upstream automáticamente.',
            'tab': 'git',
            'tags': ['git', 'push', 'origin'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Listar contenedores activos',
            'command': 'docker ps --format "table {{.Names}}\\t{{.Status}}\\t{{.Ports}}"',
            'description': 'Tabla limpia con nombre, estado y puertos expuestos de cada contenedor.',
            'tab': 'docker',
            'tags': ['docker', 'ps', 'contenedores'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Logs en vivo de contenedor',
            'command': 'docker logs -f --tail 100 <contenedor>',
            'description': 'Sigue las últimas 100 líneas de log en tiempo real. Cambia <contenedor>.',
            'tab': 'docker',
            'tags': ['docker', 'logs', 'debug'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Puertos escuchando en la laptop',
            'command': 'ss -tulnp',
            'description': 'Lista todos los puertos TCP/UDP abiertos y el proceso asociado.',
            'tab': 'red',
            'tags': ['red', 'puertos', 'ss'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
        {
            'id': str(uuid.uuid4()),
            'title': 'Buscar texto en proyecto',
            'command': 'grep -rn --exclude-dir=node_modules --exclude-dir=.git "<texto>" .',
            'description': 'Busca recursivamente ignorando node_modules y .git.',
            'tab': 'sistema',
            'tags': ['grep', 'buscar', 'codigo'],
            'use_count': 0,
            'last_used_at': None,
            'created_at': now,
        },
    ]


@dataclass
class CommandStore:
    """Almacén JSON de comandos, pestañas, historial y personalización."""

    path: Path = field(default_factory=lambda: DEFAULT_STORE_PATH)
    data: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.load()

    def load(self) -> None:
        if self.path.exists():
            try:
                raw = json.loads(self.path.read_text(encoding='utf-8'))
                if isinstance(raw, dict):
                    self.data = raw
            except (json.JSONDecodeError, OSError):
                self.data = {}

        changed = False
        if 'settings' not in self.data or not isinstance(self.data['settings'], dict):
            self.data['settings'] = dict(DEFAULT_SETTINGS)
            changed = True
        else:
            for k, v in DEFAULT_SETTINGS.items():
                if k not in self.data['settings']:
                    self.data['settings'][k] = v
                    changed = True

        if 'tabs' not in self.data or not isinstance(self.data['tabs'], list):
            self.data['tabs'] = [dict(t) for t in DEFAULT_TABS]
            changed = True

        if 'commands' not in self.data or not isinstance(self.data['commands'], list):
            self.data['commands'] = _seed_commands()
            changed = True
        else:
            existing_tab_ids = {t['id'] for t in self.data['tabs']}
            missing_proj_tabs = [t for t in DEFAULT_TABS if t['id'] in ('alejandria', 'sin') and t['id'] not in existing_tab_ids]
            if missing_proj_tabs:
                for t in reversed(missing_proj_tabs):
                    self.data['tabs'].insert(0, dict(t))
                changed = True

            empty_proj_tabs = {
                tid
                for tid in ('alejandria', 'sin')
                if any(t['id'] == tid for t in self.data['tabs'])
                and not any(c.get('tab') == tid for c in self.data['commands'])
            }
            if empty_proj_tabs:
                for cmd in reversed(_alejandria_and_sin_commands(_now_iso())):
                    if cmd['tab'] in empty_proj_tabs:
                        self.data['commands'].insert(0, cmd)
                changed = True

        if changed:
            self.save()

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix('.tmp')
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding='utf-8')
        tmp.replace(self.path)

    @property
    def settings(self) -> dict[str, Any]:
        return self.data['settings']

    @property
    def tabs(self) -> list[dict[str, str]]:
        return self.data['tabs']

    @property
    def commands(self) -> list[dict[str, Any]]:
        return self.data['commands']

    def update_settings(self, **kwargs: Any) -> dict[str, Any]:
        for key, value in kwargs.items():
            if key in DEFAULT_SETTINGS:
                self.data['settings'][key] = value
        self.save()
        return self.data['settings']

    def add_tab(self, name: str, icon: str = '📁') -> dict[str, str]:
        clean = name.strip()
        if not clean:
            raise ValueError('El nombre de la pestaña no puede estar vacío.')
        base_id = ''.join(ch.lower() if ch.isalnum() else '-' for ch in clean).strip('-') or 'tab'
        tab_id = base_id
        existing = {t['id'] for t in self.tabs}
        suffix = 2
        while tab_id in existing:
            tab_id = f'{base_id}-{suffix}'
            suffix += 1
        tab = {'id': tab_id, 'name': clean, 'icon': icon.strip() or '📁'}
        self.tabs.append(tab)
        self.save()
        return tab

    def rename_tab(self, tab_id: str, new_name: str, new_icon: str | None = None) -> bool:
        clean = new_name.strip()
        if not clean:
            return False
        for tab in self.tabs:
            if tab['id'] == tab_id:
                tab['name'] = clean
                if new_icon is not None and new_icon.strip():
                    tab['icon'] = new_icon.strip()
                self.save()
                return True
        return False

    def delete_tab(self, tab_id: str, fallback_tab: str = 'sistema') -> bool:
        idx = next((i for i, t in enumerate(self.tabs) if t['id'] == tab_id), None)
        if idx is None or len(self.tabs) <= 1:
            return False
        self.tabs.pop(idx)
        target_fallback = fallback_tab if any(t['id'] == fallback_tab for t in self.tabs) else self.tabs[0]['id']
        for cmd in self.commands:
            if cmd.get('tab') == tab_id:
                cmd['tab'] = target_fallback
        self.save()
        return True

    def add_command(
        self,
        title: str,
        command: str,
        description: str,
        tab: str,
        tags: list[str] | None = None,
    ) -> dict[str, Any]:
        if not title.strip() or not command.strip():
            raise ValueError('Título y comando son obligatorios.')
        item = {
            'id': str(uuid.uuid4()),
            'title': title.strip(),
            'command': command.strip(),
            'description': description.strip(),
            'tab': tab,
            'tags': [t.strip().lower() for t in (tags or []) if t.strip()],
            'use_count': 0,
            'last_used_at': None,
            'created_at': _now_iso(),
        }
        self.commands.insert(0, item)
        self.save()
        return item

    def update_command(
        self,
        cmd_id: str,
        *,
        title: str,
        command: str,
        description: str,
        tab: str,
        tags: list[str] | None = None,
    ) -> dict[str, Any] | None:
        if not title.strip() or not command.strip():
            raise ValueError('Título y comando son obligatorios.')
        for item in self.commands:
            if item['id'] == cmd_id:
                item['title'] = title.strip()
                item['command'] = command.strip()
                item['description'] = description.strip()
                item['tab'] = tab
                item['tags'] = [t.strip().lower() for t in (tags or []) if t.strip()]
                self.save()
                return item
        return None

    def delete_command(self, cmd_id: str) -> bool:
        before = len(self.commands)
        self.data['commands'] = [c for c in self.commands if c['id'] != cmd_id]
        if len(self.commands) != before:
            self.save()
            return True
        return False

    def record_usage(self, cmd_id: str) -> dict[str, Any] | None:
        for item in self.commands:
            if item['id'] == cmd_id:
                item['use_count'] = int(item.get('use_count') or 0) + 1
                item['last_used_at'] = _now_iso()
                self.save()
                return item
        return None

    def filter_commands(self, tab_filter: str = 'all', query: str = '') -> list[dict[str, Any]]:
        terms = [t for t in query.lower().strip().split() if t]
        tab_names = {t['id']: t['name'].lower() for t in self.tabs}

        if tab_filter == 'recent':
            pool = [c for c in self.commands if c.get('last_used_at')]
            pool.sort(key=lambda c: (c.get('last_used_at') or '', int(c.get('use_count') or 0)), reverse=True)
        elif tab_filter == 'all':
            pool = list(self.commands)
            pool.sort(key=lambda c: (int(c.get('use_count') or 0), c.get('created_at') or ''), reverse=True)
        else:
            pool = [c for c in self.commands if c.get('tab') == tab_filter]
            pool.sort(key=lambda c: (int(c.get('use_count') or 0), c.get('created_at') or ''), reverse=True)

        if not terms:
            return pool

        results: list[dict[str, Any]] = []
        for cmd in pool:
            haystack = ' '.join(
                [
                    cmd.get('title', ''),
                    cmd.get('command', ''),
                    cmd.get('description', ''),
                    tab_names.get(cmd.get('tab', ''), cmd.get('tab', '')),
                    ' '.join(cmd.get('tags') or []),
                ]
            ).lower()
            if all(term in haystack for term in terms):
                results.append(cmd)
        return results
