#!/bin/bash -e

on_chroot << EOF
cat << 'ZRAM' > /etc/systemd/system/zram-swap.service
[Unit]
Description=Configure ZRAM Swap for Dragon OS
After=local-fs.target

[Service]
Type=oneshot
ExecStart=/bin/sh -c 'modprobe zram && echo lz4 > /sys/block/zram0/comp_algorithm && echo 512M > /sys/block/zram0/disksize && mkswap /dev/zram0 && swapon -p 100 /dev/zram0'
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
ZRAM
systemctl enable zram-swap.service
EOF

on_chroot << EOF
apt-get update
apt-get install -y --no-install-recommends \
  xserver-xorg x11-xserver-utils xinit openbox obconf tint2 pcmanfm \
  lightdm lightdm-gtk-greeter netsurf-gtk lxterminal \
  network-manager network-manager-gnome bluez blueman \
  python3-tk python3-pil librsvg2-common feh
EOF

mkdir -p "${ROOTFS_DIR}/usr/share/dragon-os/icons"
mkdir -p "${ROOTFS_DIR}/usr/share/dragon-os/wallpaper"
cp -r files/assets/icons/* "${ROOTFS_DIR}/usr/share/dragon-os/icons/"
cp -r files/assets/wallpaper/* "${ROOTFS_DIR}/usr/share/dragon-os/wallpaper/"
cp files/dragon_apps.py "${ROOTFS_DIR}/usr/local/bin/dragon_apps.py"
chmod +x "${ROOTFS_DIR}/usr/local/bin/dragon_apps.py"

cat << 'CHROME' > "${ROOTFS_DIR}/usr/local/bin/dragon-chrome"
#!/bin/bash
exec netsurf-gtk "$@"
CHROME
chmod +x "${ROOTFS_DIR}/usr/local/bin/dragon-chrome"

mkdir -p "${ROOTFS_DIR}/usr/share/applications"

cat << 'EOF' > "${ROOTFS_DIR}/usr/share/applications/dragon-chrome.desktop"
[Desktop Entry]
Name=Chrome
Comment=Dragon OS Custom Lightweight Browser
Exec=/usr/local/bin/dragon-chrome
Icon=/usr/share/dragon-os/icons/chrome.png
Terminal=false
Type=Application
Categories=Network;WebBrowser;
EOF

cat << 'EOF' > "${ROOTFS_DIR}/usr/share/applications/dragon-store.desktop"
[Desktop Entry]
Name=Dragon Store
Comment=Install Compatible ARMv6 Apps
Exec=python3 /usr/local/bin/dragon_apps.py store
Icon=/usr/share/dragon-os/icons/dragon-store.png
Terminal=false
Type=Application
Categories=System;PackageManager;
EOF

cat << 'EOF' > "${ROOTFS_DIR}/usr/share/applications/fire-ai.desktop"
[Desktop Entry]
Name=Fire AI
Comment=Built-in Keyless Dragon OS AI Assistant
Exec=python3 /usr/local/bin/dragon_apps.py fire-ai
Icon=/usr/share/dragon-os/icons/fire-ai.png
Terminal=false
Type=Application
Categories=Utility;
EOF

cat << 'EOF' > "${ROOTFS_DIR}/usr/share/applications/dragon-wallpaper.desktop"
[Desktop Entry]
Name=Wallpapers
Comment=Change Dragon OS Background
Exec=python3 /usr/local/bin/dragon_apps.py wallpaper
Icon=/usr/share/dragon-os/icons/wallpaper-app.png
Terminal=false
Type=Application
Categories=Settings;DesktopSettings;
EOF

USER_HOME="${ROOTFS_DIR}/home/dragon"
mkdir -p "${USER_HOME}/.config/openbox"
mkdir -p "${USER_HOME}/.config/tint2"
mkdir -p "${USER_HOME}/Desktop"

cp "${ROOTFS_DIR}/usr/share/applications/dragon-chrome.desktop" "${USER_HOME}/Desktop/"
cp "${ROOTFS_DIR}/usr/share/applications/dragon-store.desktop" "${USER_HOME}/Desktop/"
cp "${ROOTFS_DIR}/usr/share/applications/fire-ai.desktop" "${USER_HOME}/Desktop/"
cp "${ROOTFS_DIR}/usr/share/applications/dragon-wallpaper.desktop" "${USER_HOME}/Desktop/"

cat << 'EOF' > "${USER_HOME}/.config/openbox/autostart"
feh --bg-scale /usr/share/dragon-os/wallpaper/dragon-fire.png &
tint2 &
nm-applet &
blueman-applet &
EOF

cat << 'EOF' > "${USER_HOME}/.config/tint2/tint2rc"
panel_items = LTSBC
panel_size = 100% 34
panel_position = bottom center horizontal
panel_background_id = 1
rounded = 0
border_width = 1
background_color = #140A0C 95
border_color = #E63917 100

launcher_icon_size = 24
launcher_item_app = /usr/share/applications/dragon-chrome.desktop
launcher_item_app = /usr/share/applications/dragon-store.desktop
launcher_item_app = /usr/share/applications/fire-ai.desktop
launcher_item_app = /usr/share/applications/dragon-wallpaper.desktop
launcher_item_app = /usr/share/applications/lxterminal.desktop

taskbar_mode = single_desktop
taskbar_name = 1
taskbar_name_font = Sans Bold 9
taskbar_name_font_color = #FF8C1A 100

clock_format = %H:%M
clock_font = Sans Bold 10
clock_font_color = #F8ECE8 100
EOF
mkdir -p "${ROOTFS_DIR}/etc/lightdm/lightdm.conf.d"
cat << "EOF" > "${ROOTFS_DIR}/etc/lightdm/lightdm.conf.d/10-require-login.conf"
[Seat:*]
autologin-user=
greeter-hide-users=false
EOF

cat << "EOF" > "${ROOTFS_DIR}/usr/share/applications/dragon-passwd.desktop"
[Desktop Entry]
Name=Change Password
Comment=Change your Dragon OS login password
Exec=lxterminal -e "bash -c 'echo \"=== Change Dragon OS Password ===\"; passwd; echo \"Done! Press Enter to close.\"; read'"
Icon=dialog-password
Terminal=false
Type=Application
Categories=Settings;System;
EOF
cp "${ROOTFS_DIR}/usr/share/applications/dragon-passwd.desktop" "${USER_HOME}/Desktop/"
echo "dragon ALL=(ALL) NOPASSWD: /usr/bin/apt-get" > "${ROOTFS_DIR}/etc/sudoers.d/dragon-store"
chmod 0440 "${ROOTFS_DIR}/etc/sudoers.d/dragon-store"
on_chroot << EOF
chown -R dragon:dragon /home/dragon
chmod +x /home/dragon/Desktop/*.desktop
EOF
