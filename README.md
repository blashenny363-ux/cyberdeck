pkg update -y && pkg upgrade -y && pkg install -y x11-repo && pkg install -y termux-x11-nightly proot-distro pulseaudio wget && proot-distro install ubuntu && proot-distro login ubuntu --shared-tmp -- bash -c "export DEBIAN_FRONTEND=noninteractive && apt update && apt upgrade -y && apt install -y sudo nano wget dbus-x11 xfce4 xfce4-goodies xfce4-whiskermenu-plugin fonts-noto papirus-icon-theme arc-theme firefox-esr && echo -e 'Package: snapd\nPin: release a=*\nPin-Priority: -10' > /etc/apt/preferences.d/nosnap.pref && useradd -m -s /bin/bash -G sudo debuser && echo 'debuser:debian' | chpasswd && mkdir -p /home/debuser/.config/autostart && echo '#!/bin/bash' > /home/debuser/.apply-theme.sh && echo 'sleep 6' >> /home/debuser/.apply-theme.sh && echo \"xfconf-query -c xsettings -p /Net/ThemeName -n -t string -s 'Arc-Dark'\" >> /home/debuser/.apply-theme.sh && echo \"xfconf-query -c xsettings -p /Net/IconThemeName -n -t string -s 'Papirus-Dark'\" >> /home/debuser/.apply-theme.sh && echo \"xfconf-query -c xfwm4 -p /general/theme -n -t string -s 'Arc-Dark'\" >> /home/debuser/.apply-theme.sh && echo 'rm -f \$HOME/.config/autostart/apply-theme.desktop' >> /home/debuser/.apply-theme.sh && chmod +x /home/debuser/.apply-theme.sh && echo -e '[Desktop Entry]\nType=Application\nName=Apply theme\nExec=/home/debuser/.apply-theme.sh' > /home/debuser/.config/autostart/apply-theme.desktop && chown -R debuser:debuser /home/debuser" && cat > ~/start-ubuntu.sh <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
pkill -f termux.x11 2>/dev/null
pkill pulseaudio 2>/dev/null
pulseaudio --start --exit-idle-time=-1 --load="module-native-protocol-tcp auth-ip-acl=127.0.0.1 auth-anonymous=1"
termux-x11 :0 >/dev/null 2>&1 &
sleep 3
am start --user 0 -n com.termux.x11/com.termux.x11.MainActivity >/dev/null 2>&1
proot-distro login ubuntu --user debuser --shared-tmp -- env DISPLAY=:0 PULSE_SERVER=127.0.0.1 dbus-launch --exit-with-session startxfce4
EOF
chmod +x ~/start-ubuntu.sh && echo 'pgrep -f termux.x11 >/dev/null || (bash ~/start-ubuntu.sh >/dev/null 2>&1 &)' >> ~/.bashrc && echo "ГОТОВО. Запуск: ~/start-ubuntu.sh"
