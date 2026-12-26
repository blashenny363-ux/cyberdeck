pkill -f termux.x11 2>/dev/null
pkill pulseaudio 2>/dev/null
proot-distro remove debian
rm -f ~/start-debian.sh ~/.termux/boot/start.sh
sed -i '/start-debian.sh/d' ~/.bashrc
echo "Debian удалён"
