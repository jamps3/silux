#!/usr/bin/env python3
"""Create desktop shortcuts for Silux after installation."""

import subprocess
import sys
import os

# Get the package directory
package_dir = os.path.dirname(os.path.abspath(__file__))
base_path = os.path.dirname(package_dir)

# Get the venv path
venv_path = os.path.join(base_path, '.venv')

# Get the executable path
cli_path = os.path.join(venv_path, 'bin', 'python3')
gui_path = os.path.join(venv_path, 'bin', 'python3 -m silux.ui.app --size 1200x800 --anonymous')

# Get the Silux icon
silux_icon = os.path.join(base_path, 'silux/ui/assets/silux.svg')

# Create desktop entry for GUI
gui_entry = f'''[Desktop Entry]
Version=1.0
Type=Application
Name=Silux GUI
Comment=Hardware profiler for Linux
Exec={gui_path}
Icon={silux_icon}
Terminal=false
Categories=Utility;
'''

# Create the desktop entry file
desktop_dir = os.path.join('/home/jamps', '.local', 'share', 'applications')
desktop_file = os.path.join(desktop_dir, 'silux-gui.desktop')

with open(desktop_file, 'w') as f:
    f.write(gui_entry)

print(f"Created desktop shortcut: {desktop_file}")
print(f"Shortcut will launch: {gui_path}")
print(f"Using icon: {silux_icon}")
