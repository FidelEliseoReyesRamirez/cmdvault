#!/usr/bin/env python3
"""CmdVault: Paleta gráfica neón de comandos para Wayland/KDE Plasma 6."""

from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Adw, Gdk, Gio, GLib, Gtk  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from store import CommandStore, DEFAULT_ACCENT_PRESETS  # noqa: E402


def hex_to_rgba_str(hex_color: str, alpha: float) -> str:
    clean = hex_color.strip().lstrip('#')
    if len(clean) != 6:
        clean = 'ff2a6d'
    r = int(clean[0:2], 16)
    g = int(clean[2:4], 16)
    b = int(clean[4:6], 16)
    return f'rgba({r}, {g}, {b}, {alpha:.2f})'


def format_last_used(iso_ts: str | None) -> str:
    if not iso_ts:
        return 'Sin usar'
    try:
        dt = datetime.fromisoformat(iso_ts)
        diff = datetime.now(timezone.utc) - dt.astimezone(timezone.utc)
        secs = int(diff.total_seconds())
        if secs < 60:
            return 'Hace un momento'
        if secs < 3600:
            return f'Hace {secs // 60} min'
        if secs < 86400:
            return f'Hace {secs // 3600} h'
        return f'Hace {secs // 86400} d'
    except ValueError:
        return 'Usado'


def build_css(theme: str, accent: str, font_size: str) -> str:
    is_dark = theme == 'dark'
    bg_win = '#090b12' if is_dark else '#f3f5fb'
    bg_surface = '#111524' if is_dark else '#ffffff'
    bg_card = '#151a2d' if is_dark else '#ffffff'
    bg_code = '#0b0e18' if is_dark else '#eef2f9'
    fg_main = '#f2f5ff' if is_dark else '#141826'
    fg_muted = '#9aa5c4' if is_dark else '#5a647d'
    border_subtle = 'rgba(255, 255, 255, 0.08)' if is_dark else 'rgba(15, 23, 42, 0.10)'

    glow_soft = hex_to_rgba_str(accent, 0.22 if is_dark else 0.16)
    glow_med = hex_to_rgba_str(accent, 0.40 if is_dark else 0.26)
    glow_strong = hex_to_rgba_str(accent, 0.65 if is_dark else 0.45)
    accent_tint = hex_to_rgba_str(accent, 0.14 if is_dark else 0.10)

    cmd_px = {'compact': 12, 'normal': 13, 'large': 15}.get(font_size, 13)
    title_px = {'compact': 14, 'normal': 15, 'large': 17}.get(font_size, 15)

    return f"""
window.cmdvault-window {{
    background-color: {bg_win};
    color: {fg_main};
    border: 1px solid {glow_med};
    border-radius: 16px;
    box-shadow: 0 0 28px {glow_soft};
}}

headerbar.cmdvault-header {{
    background-color: {bg_surface};
    border-bottom: 1px solid {border_subtle};
    padding: 6px 10px;
}}

.brand-pill {{
    background-color: {accent_tint};
    color: {accent};
    border: 1px solid {glow_med};
    border-radius: 999px;
    padding: 4px 12px;
    font-weight: 800;
    font-size: 12px;
    letter-spacing: 0.6px;
    box-shadow: 0 0 12px {glow_soft};
}}

entry.neon-search, searchentry.neon-search {{
    background-color: {bg_code};
    color: {fg_main};
    border: 1.5px solid {border_subtle};
    border-radius: 12px;
    padding: 7px 12px;
    font-size: 14px;
    transition: all 160ms ease;
}}

searchentry.neon-search:focus-within {{
    border-color: {accent};
    box-shadow: 0 0 14px {glow_med};
}}

button.neon-primary {{
    background-color: {accent};
    color: #0b0d14;
    font-weight: 700;
    border-radius: 10px;
    padding: 6px 14px;
    border: none;
    box-shadow: 0 0 14px {glow_med};
}}

button.neon-primary:hover {{
    box-shadow: 0 0 20px {glow_strong};
}}

button.select-big-btn {{
    padding: 8px 18px;
    font-size: 13px;
    border-radius: 10px;
    min-height: 36px;
}}

.sidebar-panel {{
    background-color: {bg_surface};
    border-right: 1px solid {border_subtle};
    padding: 10px 8px;
}}

.sidebar-section-title {{
    font-size: 10.5px;
    font-weight: 800;
    letter-spacing: 0.9px;
    color: {fg_muted};
    padding: 6px 10px 4px 10px;
}}

button.nav-item {{
    background-color: transparent;
    color: {fg_muted};
    border: 1px solid transparent;
    border-left: 3px solid transparent;
    border-radius: 10px;
    padding: 7px 10px;
    font-weight: 600;
    font-size: 13px;
    transition: all 140ms ease;
}}

button.nav-item:hover {{
    background-color: {bg_code};
    color: {fg_main};
}}

button.nav-item.active {{
    background-color: {accent_tint};
    color: {fg_main};
    border-color: {glow_soft};
    border-left: 3px solid {accent};
    box-shadow: 0 0 12px {glow_soft};
    font-weight: 700;
}}

.nav-count {{
    background-color: {bg_code};
    color: {fg_muted};
    border-radius: 999px;
    padding: 1px 7px;
    font-size: 10.5px;
    font-weight: 700;
}}

button.nav-item.active .nav-count {{
    background-color: {accent};
    color: #090b12;
}}

list.cmd-list {{
    background: transparent;
}}

list.cmd-list > row {{
    background: transparent;
    padding: 4px 0;
    border-radius: 14px;
}}

list.cmd-list > row:selected {{
    background: transparent;
}}

.cmd-card {{
    background-color: {bg_card};
    border: 1px solid {border_subtle};
    border-radius: 14px;
    padding: 12px 15px;
    transition: all 140ms ease;
}}

list.cmd-list > row:hover .cmd-card {{
    border-color: {glow_med};
}}

list.cmd-list > row:selected .cmd-card {{
    border: 1.5px solid {accent};
    box-shadow: 0 0 16px {glow_soft};
}}

.cmd-title {{
    font-size: {title_px}px;
    font-weight: 700;
    color: {fg_main};
}}

.cmd-desc {{
    font-size: 12.5px;
    color: {fg_muted};
}}

.cmd-code-box {{
    background-color: {bg_code};
    border-left: 3px solid {accent};
    border-radius: 8px;
    padding: 7px 11px;
}}

.cmd-code {{
    font-family: monospace;
    font-size: {cmd_px}px;
    font-weight: 600;
    color: {accent};
}}

.meta-badge {{
    background-color: {accent_tint};
    color: {accent};
    border-radius: 999px;
    padding: 2px 9px;
    font-size: 11px;
    font-weight: 700;
}}

.usage-label {{
    font-size: 11px;
    color: {fg_muted};
}}

.tag-chip {{
    background-color: {bg_code};
    color: {fg_muted};
    border: 1px solid {border_subtle};
    border-radius: 6px;
    padding: 1px 7px;
    font-size: 10.5px;
}}

.footer-hints {{
    background-color: {bg_surface};
    border-top: 1px solid {border_subtle};
    padding: 6px 14px;
    font-size: 11.5px;
    color: {fg_muted};
}}

button.swatch-btn {{
    border-radius: 999px;
    min-width: 28px;
    min-height: 28px;
    padding: 0;
    border: 2px solid {border_subtle};
}}
"""


def copy_to_clipboard(text: str, widget: Gtk.Widget) -> None:
    """Copia usando wl-copy (Wayland) y respaldo en el portapapeles de GTK."""
    if shutil.which('wl-copy'):
        try:
            subprocess.Popen(
                ['wl-copy'],
                stdin=subprocess.PIPE,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            ).communicate(input=text.encode('utf-8'), timeout=1)
        except Exception:
            pass
    clipboard = widget.get_clipboard()
    clipboard.set(text)


class CmdVaultWindow(Adw.ApplicationWindow):
    """Ventana principal de CmdVault."""

    def __init__(self, app: Adw.Application, store: CommandStore) -> None:
        super().__init__(application=app, title='CmdVault')
        self.store = store
        self.active_tab = 'all'
        self.filtered_commands: list[dict[str, Any]] = []

        self.add_css_class('cmdvault-window')
        self.set_default_size(920, 620)
        self.set_size_request(540, 420)
        self.set_hide_on_close(True)

        self.css_provider = Gtk.CssProvider()
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            self.css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

        self.toast_overlay = Adw.ToastOverlay()
        self.set_content(self.toast_overlay)

        root_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.toast_overlay.set_child(root_box)

        # HeaderBar
        header = Adw.HeaderBar()
        header.add_css_class('cmdvault-header')
        root_box.append(header)

        brand = Gtk.Label(label='⚡ CMDVAULT')
        brand.add_css_class('brand-pill')
        header.pack_start(brand)

        self.search_entry = Gtk.SearchEntry()
        self.search_entry.set_placeholder_text('Buscar comando, descripción, #tag... (Ctrl+F)')
        self.search_entry.set_hexpand(True)
        self.search_entry.add_css_class('neon-search')
        self.search_entry.connect('search-changed', lambda *_: self.refresh_list())
        header.set_title_widget(self.search_entry)

        btn_new = Gtk.Button(label='+ Nuevo')
        btn_new.add_css_class('neon-primary')
        btn_new.set_tooltip_text('Crear comando nuevo (Ctrl+N)')
        btn_new.connect('clicked', lambda *_: self.open_command_dialog())
        header.pack_end(btn_new)

        self.theme_btn = Gtk.Button()
        self.theme_btn.set_tooltip_text('Alternar modo claro / oscuro (Ctrl+D)')
        self.theme_btn.connect('clicked', lambda *_: self.toggle_theme())
        header.pack_end(self.theme_btn)

        btn_prefs = Gtk.Button(icon_name='emblem-system-symbolic')
        btn_prefs.set_tooltip_text('Personalizar colores y estilo (Ctrl+,)')
        btn_prefs.connect('clicked', lambda *_: self.open_settings_dialog())
        header.pack_end(btn_prefs)

        # Cuerpo principal: Sidebar izquierda + Lista derecha
        body_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        body_box.set_vexpand(True)
        body_box.set_hexpand(True)
        root_box.append(body_box)

        sidebar_wrap = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        sidebar_wrap.add_css_class('sidebar-panel')
        sidebar_wrap.set_size_request(220, -1)
        body_box.append(sidebar_wrap)

        sidebar_scroll = Gtk.ScrolledWindow()
        sidebar_scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        sidebar_scroll.set_vexpand(True)
        sidebar_wrap.append(sidebar_scroll)

        self.tabs_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        sidebar_scroll.set_child(self.tabs_box)

        btn_add_tab = Gtk.Button(label='+ Nueva categoría')
        btn_add_tab.add_css_class('nav-item')
        btn_add_tab.set_tooltip_text('Crear nueva categoría (Ctrl+T)')
        btn_add_tab.connect('clicked', lambda *_: self.open_tab_dialog())
        sidebar_wrap.append(btn_add_tab)

        # Lista principal
        main_scroll = Gtk.ScrolledWindow()
        main_scroll.set_vexpand(True)
        main_scroll.set_hexpand(True)
        main_scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        body_box.append(main_scroll)

        clamp = Adw.Clamp()
        clamp.set_maximum_size(940)
        clamp.set_margin_start(16)
        clamp.set_margin_end(16)
        clamp.set_margin_top(10)
        clamp.set_margin_bottom(10)
        main_scroll.set_child(clamp)

        self.list_box = Gtk.ListBox()
        self.list_box.add_css_class('cmd-list')
        self.list_box.set_selection_mode(Gtk.SelectionMode.SINGLE)
        self.list_box.connect('row-activated', self._on_row_activated)
        clamp.set_child(self.list_box)

        # Footer con atajos
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        footer.add_css_class('footer-hints')
        hints = Gtk.Label(
            label='Enter: Copiar y usar  •  ↑/↓: Navegar  •  Ctrl+N: Nuevo  •  Ctrl+T: Nueva Tab  •  Ctrl+D: Claro/Oscuro  •  Esc: Cerrar'
        )
        hints.set_ellipsize(3)  # Pango.EllipsizeMode.END
        hints.set_hexpand(True)
        hints.set_xalign(0.0)
        footer.append(hints)
        self.count_label = Gtk.Label(label='')
        footer.append(self.count_label)
        root_box.append(footer)

        # Controlador de teclado global dentro de la ventana
        key_ctrl = Gtk.EventControllerKey()
        key_ctrl.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
        key_ctrl.connect('key-pressed', self._on_key_pressed)
        self.add_controller(key_ctrl)

        self.apply_theme_and_css()
        self.refresh_tabs()
        self.refresh_list()

    def apply_theme_and_css(self) -> None:
        settings = self.store.settings
        theme = settings.get('theme', 'dark')
        accent = settings.get('accent_color', '#ff2a6d')
        font_size = settings.get('font_size', 'normal')
        opacity = float(settings.get('opacity', 0.96))

        style_mgr = Adw.StyleManager.get_default()
        style_mgr.set_color_scheme(
            Adw.ColorScheme.FORCE_DARK if theme == 'dark' else Adw.ColorScheme.FORCE_LIGHT
        )
        self.theme_btn.set_icon_name(
            'weather-clear-symbolic' if theme == 'dark' else 'weather-clear-night-symbolic'
        )
        self.set_opacity(max(0.75, min(1.0, opacity)))
        self.css_provider.load_from_data(build_css(theme, accent, font_size).encode('utf-8'))

    def toggle_theme(self) -> None:
        current = self.store.settings.get('theme', 'dark')
        self.store.update_settings(theme='light' if current == 'dark' else 'dark')
        self.apply_theme_and_css()

    def focus_search(self) -> None:
        self.search_entry.grab_focus()
        self.search_entry.select_region(0, -1)

    def show_toast(self, message: str) -> None:
        toast = Adw.Toast.new(message)
        toast.set_timeout(2)
        self.toast_overlay.add_toast(toast)

    def refresh_tabs(self) -> None:
        while child := self.tabs_box.get_first_child():
            self.tabs_box.remove(child)

        lbl_views = Gtk.Label(label='VISTAS', xalign=0.0)
        lbl_views.add_css_class('sidebar-section-title')
        self.tabs_box.append(lbl_views)

        all_count = len(self.store.commands)
        recent_count = len([c for c in self.store.commands if c.get('last_used_at')])
        for tab_id, icon, name, count in [
            ('all', '✨', 'Todos', all_count),
            ('recent', '🕘', 'Recientes', recent_count),
        ]:
            self._add_tab_button(tab_id, icon, name, count, editable=False)

        lbl_cats = Gtk.Label(label='PROYECTOS Y CATEGORÍAS', xalign=0.0)
        lbl_cats.add_css_class('sidebar-section-title')
        lbl_cats.set_margin_top(8)
        self.tabs_box.append(lbl_cats)

        for tab in self.store.tabs:
            cnt = sum(1 for c in self.store.commands if c.get('tab') == tab['id'])
            self._add_tab_button(
                tab['id'],
                tab.get('icon', '📁'),
                tab['name'],
                cnt,
                editable=True,
                tab_data=tab,
            )

    def _add_tab_button(
        self,
        tab_id: str,
        icon: str,
        name: str,
        count: int,
        *,
        editable: bool,
        tab_data: dict[str, str] | None = None,
    ) -> None:
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)

        btn = Gtk.Button()
        btn.add_css_class('nav-item')
        btn.set_hexpand(True)
        if self.active_tab == tab_id:
            btn.add_css_class('active')

        inner = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        inner.append(Gtk.Label(label=icon))
        lbl = Gtk.Label(label=name, xalign=0.0, hexpand=True)
        lbl.set_ellipsize(3)
        inner.append(lbl)
        badge = Gtk.Label(label=str(count))
        badge.add_css_class('nav-count')
        inner.append(badge)
        btn.set_child(inner)
        btn.connect('clicked', lambda *_: self.select_tab(tab_id))
        row.append(btn)

        if editable and tab_data is not None and self.active_tab == tab_id:
            edit_btn = Gtk.Button(icon_name='document-edit-symbolic')
            edit_btn.add_css_class('flat')
            edit_btn.set_tooltip_text('Editar o eliminar categoría')
            edit_btn.connect('clicked', lambda *_, t=tab_data: self.open_tab_dialog(t))
            row.append(edit_btn)

        self.tabs_box.append(row)

    def select_tab(self, tab_id: str) -> None:
        self.active_tab = tab_id
        self.refresh_tabs()
        self.refresh_list()

    def refresh_list(self) -> None:
        while child := self.list_box.get_first_child():
            self.list_box.remove(child)

        query = self.search_entry.get_text()
        self.filtered_commands = self.store.filter_commands(self.active_tab, query)
        tab_map = {t['id']: t for t in self.store.tabs}

        if not self.filtered_commands:
            empty = Adw.StatusPage()
            empty.set_icon_name('system-search-symbolic')
            empty.set_title('Sin comandos coincidentes')
            empty.set_description('Prueba otra búsqueda o crea uno nuevo con Ctrl+N.')
            row = Gtk.ListBoxRow()
            row.set_selectable(False)
            row.set_activatable(False)
            row.set_child(empty)
            self.list_box.append(row)
            self.count_label.set_text('0 comandos')
            return

        for cmd in self.filtered_commands:
            row = Gtk.ListBoxRow()
            card = self._build_command_card(cmd, tab_map)
            row.set_child(card)
            self.list_box.append(row)

        first_row = self.list_box.get_row_at_index(0)
        if first_row:
            self.list_box.select_row(first_row)

        total = len(self.filtered_commands)
        self.count_label.set_text(f'{total} comando' + ('s' if total != 1 else ''))

    def _build_command_card(self, cmd: dict[str, Any], tab_map: dict[str, dict[str, str]]) -> Gtk.Widget:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=7)
        card.add_css_class('cmd-card')

        # Fila superior: título + badges + acciones
        top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        card.append(top)

        title = Gtk.Label(label=cmd['title'])
        title.add_css_class('cmd-title')
        title.set_xalign(0.0)
        title.set_hexpand(True)
        title.set_wrap(True)
        top.append(title)

        tab_info = tab_map.get(cmd.get('tab', ''), {'icon': '📁', 'name': cmd.get('tab', 'General')})
        badge = Gtk.Label(label=f"{tab_info.get('icon', '📁')} {tab_info.get('name', '')}")
        badge.add_css_class('meta-badge')
        top.append(badge)

        uses = int(cmd.get('use_count') or 0)
        usage_txt = f'×{uses} · {format_last_used(cmd.get("last_used_at"))}' if uses > 0 else 'Nuevo'
        usage = Gtk.Label(label=usage_txt)
        usage.add_css_class('usage-label')
        top.append(usage)

        btn_copy = Gtk.Button(icon_name='edit-copy-symbolic')
        btn_copy.add_css_class('flat')
        btn_copy.set_tooltip_text('Copiar comando (Enter)')
        btn_copy.connect('clicked', lambda *_, c=cmd: self.use_command(c))
        top.append(btn_copy)

        btn_edit = Gtk.Button(icon_name='document-edit-symbolic')
        btn_edit.add_css_class('flat')
        btn_edit.set_tooltip_text('Editar comando')
        btn_edit.connect('clicked', lambda *_, c=cmd: self.open_command_dialog(c))
        top.append(btn_edit)

        btn_del = Gtk.Button(icon_name='user-trash-symbolic')
        btn_del.add_css_class('flat')
        btn_del.set_tooltip_text('Eliminar comando')
        btn_del.connect('clicked', lambda *_, c=cmd: self._delete_command(c))
        top.append(btn_del)

        # Bloque de comando monoespaciado + botón grande de Selección al lado
        cmd_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        card.append(cmd_row)

        code_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        code_box.add_css_class('cmd-code-box')
        code_box.set_hexpand(True)
        code_lbl = Gtk.Label(label=cmd['command'])
        code_lbl.add_css_class('cmd-code')
        code_lbl.set_xalign(0.0)
        code_lbl.set_wrap(True)
        code_lbl.set_selectable(True)
        code_box.append(code_lbl)
        cmd_row.append(code_box)

        btn_select = Gtk.Button(label='⚡ Selección')
        btn_select.add_css_class('neon-primary')
        btn_select.add_css_class('select-big-btn')
        btn_select.set_valign(Gtk.Align.CENTER)
        btn_select.set_tooltip_text('Seleccionar y copiar comando (Enter)')
        btn_select.connect('clicked', lambda *_, c=cmd: self.use_command(c))
        cmd_row.append(btn_select)

        # Descripción y tags
        if cmd.get('description'):
            desc = Gtk.Label(label=cmd['description'])
            desc.add_css_class('cmd-desc')
            desc.set_xalign(0.0)
            desc.set_wrap(True)
            card.append(desc)

        tags = cmd.get('tags') or []
        if tags:
            tags_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=5)
            for tag in tags[:6]:
                chip = Gtk.Label(label=f'#{tag}')
                chip.add_css_class('tag-chip')
                tags_box.append(chip)
            card.append(tags_box)

        return card

    def use_command(self, cmd: dict[str, Any]) -> None:
        copy_to_clipboard(cmd['command'], self)
        self.store.record_usage(cmd['id'])
        self.refresh_list()
        if self.store.settings.get('close_on_copy', True):
            self.set_visible(False)
        else:
            self.show_toast(f'Copiado: {cmd["title"]}')

    def _delete_command(self, cmd: dict[str, Any]) -> None:
        self.store.delete_command(cmd['id'])
        self.refresh_list()
        self.show_toast('Comando eliminado')

    def _on_row_activated(self, _lb: Gtk.ListBox, row: Gtk.ListBoxRow) -> None:
        idx = row.get_index()
        if 0 <= idx < len(self.filtered_commands):
            self.use_command(self.filtered_commands[idx])

    def _move_selection(self, delta: int) -> None:
        if not self.filtered_commands:
            return
        selected = self.list_box.get_selected_row()
        curr = selected.get_index() if selected else 0
        nxt = max(0, min(len(self.filtered_commands) - 1, curr + delta))
        row = self.list_box.get_row_at_index(nxt)
        if row:
            self.list_box.select_row(row)
            row.grab_focus()

    def _on_key_pressed(self, _ctrl: Gtk.EventControllerKey, keyval: int, _keycode: int, state: Gdk.ModifierType) -> bool:
        ctrl = bool(state & Gdk.ModifierType.CONTROL_MASK)
        if keyval == Gdk.KEY_Escape:
            self.set_visible(False)
            return True
        if ctrl and keyval in (Gdk.KEY_f, Gdk.KEY_F):
            self.focus_search()
            return True
        if ctrl and keyval in (Gdk.KEY_n, Gdk.KEY_N):
            self.open_command_dialog()
            return True
        if ctrl and keyval in (Gdk.KEY_t, Gdk.KEY_T):
            self.open_tab_dialog()
            return True
        if ctrl and keyval in (Gdk.KEY_d, Gdk.KEY_D):
            self.toggle_theme()
            return True
        if ctrl and keyval == Gdk.KEY_comma:
            self.open_settings_dialog()
            return True
        if keyval == Gdk.KEY_Down:
            self._move_selection(1)
            return True
        if keyval == Gdk.KEY_Up:
            self._move_selection(-1)
            return True
        if keyval in (Gdk.KEY_Return, Gdk.KEY_KP_Enter) and self.search_entry.has_focus():
            selected = self.list_box.get_selected_row()
            if selected:
                idx = selected.get_index()
                if 0 <= idx < len(self.filtered_commands):
                    self.use_command(self.filtered_commands[idx])
                    return True
        return False

    def open_command_dialog(self, cmd: dict[str, Any] | None = None) -> None:
        win = Adw.Window(transient_for=self, modal=True, title='Editar comando' if cmd else 'Nuevo comando')
        win.set_default_size(520, 440)
        win.add_css_class('cmdvault-window')

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        win.set_content(outer)
        header = Adw.HeaderBar()
        outer.append(header)

        form = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        form.set_margin_start(18)
        form.set_margin_end(18)
        form.set_margin_top(14)
        form.set_margin_bottom(18)
        outer.append(form)

        e_title = Gtk.Entry(placeholder_text='Ej: Ver logs en vivo de Docker')
        e_cmd = Gtk.Entry(placeholder_text='Ej: docker logs -f --tail 100 <contenedor>')
        e_desc = Gtk.Entry(placeholder_text='Para qué sirve este comando...')
        e_tags = Gtk.Entry(placeholder_text='Etiquetas separadas por coma: docker, logs')

        tab_names = [f"{t.get('icon', '📁')} {t['name']}" for t in self.store.tabs]
        tab_ids = [t['id'] for t in self.store.tabs]
        tab_dd = Gtk.DropDown.new_from_strings(tab_names)

        if cmd:
            e_title.set_text(cmd.get('title', ''))
            e_cmd.set_text(cmd.get('command', ''))
            e_desc.set_text(cmd.get('description', ''))
            e_tags.set_text(', '.join(cmd.get('tags') or []))
            if cmd.get('tab') in tab_ids:
                tab_dd.set_selected(tab_ids.index(cmd['tab']))
        elif self.active_tab in tab_ids:
            tab_dd.set_selected(tab_ids.index(self.active_tab))

        for lbl_txt, widget in [
            ('Título', e_title),
            ('Comando', e_cmd),
            ('Descripción', e_desc),
            ('Pestaña', tab_dd),
            ('Etiquetas', e_tags),
        ]:
            lbl = Gtk.Label(label=lbl_txt)
            lbl.set_xalign(0.0)
            lbl.add_css_class('heading')
            form.append(lbl)
            form.append(widget)

        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        actions.set_halign(Gtk.Align.END)
        actions.set_margin_top(8)
        form.append(actions)

        btn_cancel = Gtk.Button(label='Cancelar')
        btn_cancel.connect('clicked', lambda *_: win.close())
        actions.append(btn_cancel)

        btn_save = Gtk.Button(label='Guardar')
        btn_save.add_css_class('neon-primary')

        def on_save(*_: Any) -> None:
            title_val = e_title.get_text().strip()
            cmd_val = e_cmd.get_text().strip()
            if not title_val or not cmd_val:
                self.show_toast('Título y comando son obligatorios')
                return
            sel_idx = tab_dd.get_selected()
            tab_val = tab_ids[sel_idx] if 0 <= sel_idx < len(tab_ids) else tab_ids[0]
            tags_val = [t.strip() for t in e_tags.get_text().split(',') if t.strip()]
            if cmd:
                self.store.update_command(
                    cmd['id'],
                    title=title_val,
                    command=cmd_val,
                    description=e_desc.get_text(),
                    tab=tab_val,
                    tags=tags_val,
                )
            else:
                self.store.add_command(
                    title=title_val,
                    command=cmd_val,
                    description=e_desc.get_text(),
                    tab=tab_val,
                    tags=tags_val,
                )
            self.refresh_list()
            win.close()

        btn_save.connect('clicked', on_save)
        actions.append(btn_save)
        win.present()

    def open_tab_dialog(self, tab: dict[str, str] | None = None) -> None:
        win = Adw.Window(transient_for=self, modal=True, title='Editar pestaña' if tab else 'Nueva pestaña')
        win.set_default_size(380, 230)
        win.add_css_class('cmdvault-window')

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        win.set_content(outer)
        outer.append(Adw.HeaderBar())

        form = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        form.set_margin_start(18)
        form.set_margin_end(18)
        form.set_margin_top(14)
        form.set_margin_bottom(18)
        outer.append(form)

        e_icon = Gtk.Entry(placeholder_text='Emoji / icono (ej: 🚀)')
        e_name = Gtk.Entry(placeholder_text='Nombre de la pestaña (ej: Kubernetes)')
        e_icon.set_text(tab.get('icon', '📁') if tab else '🚀')
        e_name.set_text(tab.get('name', '') if tab else '')

        form.append(Gtk.Label(label='Icono', xalign=0.0))
        form.append(e_icon)
        form.append(Gtk.Label(label='Nombre', xalign=0.0))
        form.append(e_name)

        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        actions.set_halign(Gtk.Align.END)
        form.append(actions)

        if tab and len(self.store.tabs) > 1:
            btn_del = Gtk.Button(label='Eliminar')
            btn_del.add_css_class('destructive-action')

            def on_delete(*_: Any) -> None:
                self.store.delete_tab(tab['id'])
                self.active_tab = 'all'
                self.refresh_tabs()
                self.refresh_list()
                win.close()

            btn_del.connect('clicked', on_delete)
            actions.append(btn_del)

        btn_save = Gtk.Button(label='Guardar')
        btn_save.add_css_class('neon-primary')

        def on_save(*_: Any) -> None:
            name_val = e_name.get_text().strip()
            if not name_val:
                return
            if tab:
                self.store.rename_tab(tab['id'], name_val, e_icon.get_text())
            else:
                created = self.store.add_tab(name_val, e_icon.get_text())
                self.active_tab = created['id']
            self.refresh_tabs()
            self.refresh_list()
            win.close()

        btn_save.connect('clicked', on_save)
        actions.append(btn_save)
        win.present()

    def open_settings_dialog(self) -> None:
        win = Adw.Window(transient_for=self, modal=True, title='Personalización Neón')
        win.set_default_size(440, 390)
        win.add_css_class('cmdvault-window')

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        win.set_content(outer)
        outer.append(Adw.HeaderBar())

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        box.set_margin_start(18)
        box.set_margin_end(18)
        box.set_margin_top(14)
        box.set_margin_bottom(18)
        outer.append(box)

        # Modo claro / oscuro
        theme_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        theme_row.append(Gtk.Label(label='Modo oscuro neón', xalign=0.0, hexpand=True))
        sw_theme = Gtk.Switch(active=(self.store.settings.get('theme') == 'dark'))
        sw_theme.connect(
            'state-set',
            lambda _sw, state: (self.store.update_settings(theme='dark' if state else 'light'), self.apply_theme_and_css(), False)[2],
        )
        theme_row.append(sw_theme)
        box.append(theme_row)

        # Color neón
        box.append(Gtk.Label(label='Color de acento neón', xalign=0.0))
        swatches = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        for name, hex_val in DEFAULT_ACCENT_PRESETS:
            b = Gtk.Button()
            b.add_css_class('swatch-btn')
            b.set_tooltip_text(name)
            p = Gtk.CssProvider()
            p.load_from_data(f'button {{ background-color: {hex_val}; }}'.encode('utf-8'))
            b.get_style_context().add_provider(p, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
            b.connect('clicked', lambda *_, c=hex_val: self._set_accent(c))
            swatches.append(b)

        color_dlg = Gtk.ColorDialog()
        color_btn = Gtk.ColorDialogButton(dialog=color_dlg)
        rgba = Gdk.RGBA()
        rgba.parse(self.store.settings.get('accent_color', '#ff2a6d'))
        color_btn.set_rgba(rgba)

        def on_color_picked(btn: Gtk.ColorDialogButton, _pspec: Any) -> None:
            c = btn.get_rgba()
            hex_c = f'#{int(c.red * 255):02x}{int(c.green * 255):02x}{int(c.blue * 255):02x}'
            self._set_accent(hex_c)

        color_btn.connect('notify::rgba', on_color_picked)
        swatches.append(color_btn)
        box.append(swatches)

        # Opacidad
        box.append(Gtk.Label(label='Opacidad de la ventana', xalign=0.0))
        scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0.80, 1.0, 0.02)
        scale.set_value(float(self.store.settings.get('opacity', 0.96)))
        scale.connect(
            'value-changed',
            lambda s: (self.store.update_settings(opacity=round(s.get_value(), 2)), self.apply_theme_and_css()),
        )
        box.append(scale)

        # Tamaño de fuente
        font_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        font_row.append(Gtk.Label(label='Tamaño de texto', xalign=0.0, hexpand=True))
        sizes = ['compact', 'normal', 'large']
        font_dd = Gtk.DropDown.new_from_strings(['Compacto', 'Normal', 'Grande'])
        curr_font = self.store.settings.get('font_size', 'normal')
        if curr_font in sizes:
            font_dd.set_selected(sizes.index(curr_font))
        font_dd.connect(
            'notify::selected',
            lambda dd, _p: (self.store.update_settings(font_size=sizes[dd.get_selected()]), self.apply_theme_and_css()),
        )
        font_row.append(font_dd)
        box.append(font_row)

        # Cerrar al copiar
        close_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        close_row.append(Gtk.Label(label='Ocultar ventana al copiar (Enter)', xalign=0.0, hexpand=True))
        sw_close = Gtk.Switch(active=bool(self.store.settings.get('close_on_copy', True)))
        sw_close.connect(
            'state-set',
            lambda _sw, state: (self.store.update_settings(close_on_copy=bool(state)), False)[1],
        )
        close_row.append(sw_close)
        box.append(close_row)

        win.present()

    def _set_accent(self, hex_color: str) -> None:
        self.store.update_settings(accent_color=hex_color)
        self.apply_theme_and_css()


class CmdVaultApp(Adw.Application):
    """Aplicación de instancia única para apertura instantánea con Ctrl+Shift+X."""

    def __init__(self) -> None:
        super().__init__(
            application_id='dev.grokster.CmdVault',
            flags=Gio.ApplicationFlags.FLAGS_NONE,
        )
        self.store = CommandStore()
        self.win: CmdVaultWindow | None = None

    def do_activate(self) -> None:
        if self.win is None:
            self.hold()
            self.win = CmdVaultWindow(self, self.store)
            self.win.present()
            GLib.idle_add(self.win.focus_search)
            return

        if self.win.is_visible() and self.win.is_active():
            self.win.set_visible(False)
        else:
            self.win.present()
            GLib.idle_add(self.win.focus_search)


def main() -> int:
    app = CmdVaultApp()
    return app.run(sys.argv)


if __name__ == '__main__':
    raise SystemExit(main())
