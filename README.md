# CmdVault

Paleta gráfica neón para Linux / Wayland (**GTK 4 + Libadwaita**) diseñada para organizar, buscar y reutilizar comandos de terminal rápidamente desde cualquier aplicación mediante un atajo global (`Ctrl + Shift + X`).

## Características

- **Búsqueda instantánea**: filtra en tiempo real por título, comando, descripción, categoría o `#etiqueta`.
- **Panel lateral por vistas y categorías**: *Todos*, *Recientes* (historial ordenado por uso) y categorías/proyectos personalizables desde la interfaz.
- **Historial de uso**: contador de ejecuciones y marca de último uso por comando.
- **Estética neón personalizable (`Ctrl + ,`)**:
  - Modo oscuro cyberpunk y modo claro.
  - Paleta rápida de colores neón (*Cyber Pink*, *Electric Cyan*, *Neon Violet*, *Matrix Green*, *Solar Amber*) y selector libre de color.
  - Ajuste de opacidad de ventana y tamaño de texto.
- **Copia rápida**: botón **`⚡ Selección`** en cada tarjeta o `Enter` para copiar al portapapeles Wayland (`wl-copy`) y ocultar la ventana.

## Atajos de teclado

| Atajo | Acción |
| :--- | :--- |
| `Ctrl + Shift + X` | Abrir / ocultar CmdVault globalmente (KDE Plasma 6) |
| `Enter` | Copiar comando seleccionado y ocultar |
| `↑` / `↓` | Navegar entre comandos |
| `Ctrl + F` | Enfocar buscador |
| `Ctrl + N` | Nuevo comando |
| `Ctrl + T` | Nueva categoría |
| `Ctrl + D` | Alternar modo claro / oscuro |
| `Ctrl + ,` | Abrir personalización neón |
| `Esc` | Ocultar ventana |

## Requisitos

- Python 3 + PyGObject (`Gtk 4.0`, `Adw 1`)
- `wl-copy` (`wl-clipboard`) en Wayland

## Uso y pruebas

```bash
# Ejecutar aplicación
python3 app.py

# Ejecutar pruebas unitarias
python3 -m unittest discover -s tests -v
```
