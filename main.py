import os
import time
import socket
import subprocess
import random
from colorama import init, Fore, Style

init(autoreset=True)

current_color = Fore.RED

ascii_art = r"""
       .---.
      /     \
      \.@-@./
      /`\_/`\
     //  _  \\
    | \     )|_
   /`\_`>  <_/ \
   \__/'---'\__/
"""

# Палитры для "переливающихся" цветов
color_palettes = [
    [Fore.RED, Fore.YELLOW],
    [Fore.CYAN, Fore.MAGENTA],
    [Fore.GREEN, Fore.CYAN],
    [Fore.MAGENTA, Fore.BLUE],
    [Fore.YELLOW, Fore.RED],
    [Fore.BLUE, Fore.MAGENTA],
]

current_palette = None  # если None — используется current_color


def get_animated_color():
    """Возвращает цвет: либо фиксированный, либо переливающийся из палитры."""
    if current_palette is None:
        return current_color
    idx = int(time.time() * 4) % len(current_palette)
    return current_palette[idx]


def get_cpu_load():
    with open('/proc/loadavg', 'r') as f:
        load = f.read().split()[0]
    return load


def get_memory():
    with open('/proc/meminfo', 'r') as f:
        lines = f.readlines()
    total = int(lines[0].split()[1]) // 1024
    free = int(lines[1].split()[1]) // 1024
    used = total - free

    percent = (used / total) * 100
    blocks = int((percent / 100) * 20)
    bar = "=" * blocks + "-" * (20 - blocks)

    return used, total, bar, percent


def show_monitor():
    try:
        while True:
            os.system('clear')
            color = get_animated_color()

            cpu = get_cpu_load()
            mem_used, mem_total, mem_bar, mem_percent = get_memory()

            if mem_percent < 60:
                bar_color = Fore.GREEN
            elif mem_percent < 85:
                bar_color = Fore.YELLOW
            else:
                bar_color = Fore.RED

            print(color + "\n cyberdeck monitor\n")
            print(" cpu load: " + Fore.GREEN + cpu)
            print(f" ram: {mem_used} mb / {mem_total} mb")
            print("      [" + bar_color + mem_bar + Fore.RESET + f"] {int(mem_percent)}%\n")

            print(Fore.RED + " ctrl+c exit")
            time.sleep(1)

    except KeyboardInterrupt:
        pass


def check_network():
    os.system('clear')
    color = get_animated_color()
    print(color + "\n network check\n")
    print(" pinging 8.8.8.8...")
    os.system("ping -c 3 8.8.8.8")
    input(Fore.YELLOW + "\n press enter to return...")


def scan_local():
    os.system('clear')
    color = get_animated_color()
    print(color + "\n local network check\n")
    print(" pinging router (192.168.1.1)...")
    os.system("ping -c 2 192.168.1.1")
    input(Fore.YELLOW + "\n press enter to return...")


def show_tools():
    while True:
        os.system('clear')
        color = get_animated_color()
        print(color + "\n tools\n")

        files = os.listdir('.')
        scripts = [f for f in files if f.endswith('.py') and f != 'main.py']

        if not scripts:
            print(" no scripts found in cyberdeck folder")
            input(Fore.YELLOW + "\n press enter to return...")
            break

        for i, script in enumerate(scripts, 1):
            print(f" [{i}] {script}")

        print(f" [{len(scripts) + 1}] back\n")

        choice = input(color + " select: " + Fore.RESET)

        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(scripts):
                selected_script = scripts[choice_num - 1]
                os.system('clear')
                os.system(f"python3 {selected_script}")
                input(Fore.YELLOW + "\n press enter to return...")
            elif choice_num == len(scripts) + 1:
                break
        except ValueError:
            pass


def port_scan():
    os.system('clear')
    color = get_animated_color()
    print(color + "\n port scan\n")
    host = input(" enter host (ip or domain): ").strip()
    if not host:
        return
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print(Fore.RED + " cannot resolve host")
        input(Fore.YELLOW + "\n press enter to return...")
        return

    print(f"\n scanning {ip} (common ports)...\n")
    common_ports = {
        21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp", 53: "dns",
        80: "http", 110: "pop3", 143: "imap", 443: "https",
        445: "smb", 3306: "mysql", 3389: "rdp", 5432: "postgres",
        8080: "http-alt", 8443: "https-alt"
    }
    open_ports = []
    for port, name in common_ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((ip, port))
        s.close()
        if result == 0:
            print(Fore.GREEN + f" [open] {port} ({name})")
            open_ports.append(port)
    if not open_ports:
        print(Fore.RED + " no common ports open")
    input(Fore.YELLOW + "\n press enter to return...")


def website_vuln_check():
    os.system('clear')
    color = get_animated_color()
    print(color + "\n website vulnerability check\n")
    url = input(" enter url (e.g. http://example.com): ").strip()
    if not url:
        return
    if not url.startswith("http"):
        url = "http://" + url

    print(f"\n checking {url} ...\n")

    # 1. Проверка заголовков безопасности
    print(Fore.CYAN + "[ security headers ]")
    try:
        result = subprocess.run(
            ["curl", "-s", "-I", "-L", "--max-time", "10", url],
            capture_output=True, text=True, timeout=15
        )
        headers = result.stdout.lower()
        checks = {
            "strict-transport-security": "HSTS",
            "content-security-policy": "CSP",
            "x-frame-options": "X-Frame-Options",
            "x-content-type-options": "X-Content-Type-Options",
            "referrer-policy": "Referrer-Policy",
            "permissions-policy": "Permissions-Policy",
        }
        for h, label in checks.items():
            if h in headers:
                print(Fore.GREEN + f" [+] {label} present")
            else:
                print(Fore.RED + f" [-] {label} MISSING")
    except Exception as e:
        print(Fore.RED + f" error: {e}")

    # 2. Проверка HTTPS
    print(Fore.CYAN + "\n[ https support ]")
    try:
        https_url = url.replace("http://", "https://", 1)
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", "10", https_url],
            capture_output=True, text=True, timeout=15
        )
        code = r.stdout.strip()
        if code and code != "000":
            print(Fore.GREEN + f" [+] HTTPS available (code {code})")
        else:
            print(Fore.RED + " [-] HTTPS not available")
    except Exception as e:
        print(Fore.RED + f" error: {e}")

    # 3. Проверка server / x-powered-by (утечка информации)
    print(Fore.CYAN + "\n[ information disclosure ]")
    try:
        result = subprocess.run(
            ["curl", "-s", "-I", "-L", "--max-time", "10", url],
            capture_output=True, text=True, timeout=15
        )
        for line in result.stdout.splitlines():
            low = line.lower()
            if low.startswith("server:") or low.startswith("x-powered-by:"):
                print(Fore.YELLOW + f" [!] {line.strip()}")
    except Exception:
        pass

    # 4. Проверка robots.txt и .git
    print(Fore.CYAN + "\n[ exposed files ]")
    for path in ["/robots.txt", "/.git/config", "/.env", "/admin/"]:
        try:
            r = subprocess.run(
                ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                 "--max-time", "8", url.rstrip("/") + path],
                capture_output=True, text=True, timeout=10
            )
            code = r.stdout.strip()
            if code == "200":
                print(Fore.RED + f" [!] {path} accessible (200)")
            elif code == "403":
                print(Fore.YELLOW + f" [~] {path} forbidden (403)")
        except Exception:
            pass

    print(Fore.CYAN + "\n done. note: basic passive checks only.")
    input(Fore.YELLOW + "\n press enter to return...")


def dns_lookup():
    os.system('clear')
    color = get_animated_color()
    print(color + "\n dns lookup\n")
    host = input(" enter domain: ").strip()
    if not host:
        return
    try:
        ip = socket.gethostbyname(host)
        print(Fore.GREEN + f"\n {host} -> {ip}")
    except socket.gaierror:
        print(Fore.RED + f"\n cannot resolve {host}")
    try:
        result = subprocess.run(
            ["getent", "hosts", host],
            capture_output=True, text=True, timeout=5
        )
        if result.stdout:
            print(Fore.CYAN + "\n all addresses:")
            print(result.stdout.strip())
    except Exception:
        pass
    input(Fore.YELLOW + "\n press enter to return...")


def system_info():
    os.system('clear')
    color = get_animated_color()
    print(color + "\n system info\n")
    try:
        with open('/etc/os-release') as f:
            for line in f:
                if line.startswith("PRETTY_NAME="):
                    print(" os: " + line.split("=")[1].strip().strip('"'))
                    break
    except Exception:
        pass
    try:
        with open('/proc/uptime') as f:
            uptime = float(f.read().split()[0])
        h = int(uptime // 3600)
        m = int((uptime % 3600) // 60)
        print(f" uptime: {h}h {m}m")
    except Exception:
        pass
    try:
        with open('/proc/cpuinfo') as f:
            for line in f:
                if "model name" in line:
                    print(" cpu: " + line.split(":")[1].strip())
                    break
    except Exception:
        pass
    try:
        with open('/proc/meminfo') as f:
            lines = f.readlines()
        total = int(lines[0].split()[1]) // 1024
        print(f" ram: {total} mb total")
    except Exception:
        pass
    try:
        st = os.statvfs('/')
        free_gb = (st.f_bavail * st.f_frsize) / (1024 ** 3)
        total_gb = (st.f_blocks * st.f_frsize) / (1024 ** 3)
        print(f" disk: {free_gb:.1f} gb free / {total_gb:.1f} gb total")
    except Exception:
        pass
    print(f" hostname: {socket.gethostname()}")
    input(Fore.YELLOW + "\n press enter to return...")


def show_settings():
    global current_color, current_palette
    while True:
        os.system('clear')
        color = get_animated_color()
        print(color + "\n settings\n")
        print(" [1] green")
        print(" [2] cyan")
        print(" [3] red")
        print(" [4] rainbow (red <-> yellow)")
        print(" [5] rainbow (cyan <-> magenta)")
        print(" [6] rainbow (green <-> cyan)")
        print(" [7] rainbow (magenta <-> blue)")
        print(" [8] rainbow (yellow <-> red)")
        print(" [9] rainbow (blue <-> magenta)")
        print(" [10] back\n")

        choice = input(color + " select: " + Fore.RESET)

        mapping = {
            '1': ('solid', Fore.GREEN),
            '2': ('solid', Fore.CYAN),
            '3': ('solid', Fore.RED),
            '4': ('anim', 0),
            '5': ('anim', 1),
            '6': ('anim', 2),
            '7': ('anim', 3),
            '8': ('anim', 4),
            '9': ('anim', 5),
        }

        if choice in mapping:
            kind, val = mapping[choice]
            if kind == 'solid':
                current_color = val
                current_palette = None
            else:
                current_palette = color_palettes[val]
        elif choice == '10':
            break


def main():
    while True:
        os.system('clear')
        color = get_animated_color()
        print(color + ascii_art)
        print(" cyberdeck\n")
        print(" [1] monitor")
        print(" [2] network check")
        print(" [3] scan local")
        print(" [4] tools")
        print(" [5] port scan")
        print(" [6] website vulnerability check")
        print(" [7] dns lookup")
        print(" [8] system info")
        print(" [9] settings")
        print(" [10] exit\n")

        choice = input(color + " select: " + Fore.RESET)

        if choice == '1':
            show_monitor()
        elif choice == '2':
            check_network()
        elif choice == '3':
            scan_local()
        elif choice == '4':
            show_tools()
        elif choice == '5':
            port_scan()
        elif choice == '6':
            website_vuln_check()
        elif choice == '7':
            dns_lookup()
        elif choice == '8':
            system_info()
        elif choice == '9':
            show_settings()
        elif choice == '10':
            break


if __name__ == "__main__":
    main()