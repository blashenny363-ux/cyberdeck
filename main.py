import os
import time
import socket
import subprocess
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

            cpu = get_cpu_load()
            mem_used, mem_total, mem_bar, mem_percent = get_memory()

            print(current_color + "\n cyberdeck monitor\n")
            print(Fore.WHITE + " cpu load: " + cpu)
            print(Fore.WHITE + f" ram: {mem_used} mb / {mem_total} mb")
            print(Fore.WHITE + "      [" + mem_bar + f"] {int(mem_percent)}%\n")

            print(Fore.WHITE + " ctrl+c exit")
            time.sleep(1)

    except KeyboardInterrupt:
        pass


def check_network():
    os.system('clear')
    print(current_color + "\n network check\n")
    print(Fore.WHITE + " pinging 8.8.8.8...")
    os.system("ping -c 3 8.8.8.8")
    input(Fore.WHITE + "\n press enter")


def scan_local():
    os.system('clear')
    print(current_color + "\n local network check\n")
    print(Fore.WHITE + " pinging router (192.168.1.1)...")
    os.system("ping -c 2 192.168.1.1")
    input(Fore.WHITE + "\n press enter")


def show_tools():
    while True:
        os.system('clear')
        print(current_color + "\n tools\n")

        files = os.listdir('.')
        scripts = [f for f in files if f.endswith('.py') and f != 'main.py']

        if not scripts:
            print(Fore.WHITE + " no scripts found in cyberdeck folder")
            input(Fore.WHITE + "\n press enter")
            break

        for i, script in enumerate(scripts, 1):
            print(Fore.WHITE + f" [{i}] {script}")

        print(Fore.WHITE + f" [{len(scripts) + 1}] back\n")

        choice = input(current_color + " select: " + Fore.WHITE)

        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(scripts):
                selected_script = scripts[choice_num - 1]
                os.system('clear')
                os.system(f"python3 {selected_script}")
                input(Fore.WHITE + "\n press enter")
            elif choice_num == len(scripts) + 1:
                break
        except ValueError:
            pass


def port_scan():
    os.system('clear')
    print(current_color + "\n port scan\n")
    host = input(Fore.WHITE + " enter host (ip or domain): ")
    if not host:
        return
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print(Fore.WHITE + " cannot resolve host")
        input(Fore.WHITE + "\n press enter")
        return

    print(Fore.WHITE + f"\n scanning {ip} (common ports)...\n")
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
            print(Fore.WHITE + f" [open] {port} ({name})")
            open_ports.append(port)
    if not open_ports:
        print(Fore.WHITE + " no common ports open")
    input(Fore.WHITE + "\n press enter")


def website_vuln_check():
    os.system('clear')
    print(current_color + "\n website vulnerability check\n")
    url = input(Fore.WHITE + " enter url (e.g. http://example.com): ")
    if not url:
        return
    if not url.startswith("http"):
        url = "http://" + url

    print(Fore.WHITE + f"\n checking {url} ...\n")

    print(Fore.WHITE + "[ security headers ]")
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
                print(Fore.WHITE + f" [+] {label} present")
            else:
                print(Fore.WHITE + f" [-] {label} MISSING")
    except Exception as e:
        print(Fore.WHITE + f" error: {e}")

    print(Fore.WHITE + "\n[ https support ]")
    try:
        https_url = url.replace("http://", "https://", 1)
        r = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", "10", https_url],
            capture_output=True, text=True, timeout=15
        )
        code = r.stdout.strip()
        if code and code != "000":
            print(Fore.WHITE + f" [+] HTTPS available (code {code})")
        else:
            print(Fore.WHITE + " [-] HTTPS not available")
    except Exception as e:
        print(Fore.WHITE + f" error: {e}")

    print(Fore.WHITE + "\n[ information disclosure ]")
    try:
        result = subprocess.run(
            ["curl", "-s", "-I", "-L", "--max-time", "10", url],
            capture_output=True, text=True, timeout=15
        )
        for line in result.stdout.splitlines():
            low = line.lower()
            if low.startswith("server:") or low.startswith("x-powered-by:"):
                print(Fore.WHITE + f" [!] {line.strip()}")
    except Exception:
        pass

    print(Fore.WHITE + "\n[ exposed files ]")
    for path in ["/robots.txt", "/.git/config", "/.env", "/admin/"]:
        try:
            r = subprocess.run(
                ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}",
                 "--max-time", "8", url.rstrip("/") + path],
                capture_output=True, text=True, timeout=10
            )
            code = r.stdout.strip()
            if code == "200":
                print(Fore.WHITE + f" [!] {path} accessible (200)")
            elif code == "403":
                print(Fore.WHITE + f" [~] {path} forbidden (403)")
        except Exception:
            pass

    print(Fore.WHITE + "\n done. note: basic passive checks only.")
    input(Fore.WHITE + "\n press enter")


def dns_lookup():
    os.system('clear')
    print(current_color + "\n dns lookup\n")
    host = input(Fore.WHITE + " enter domain: ")
    if not host:
        return
    try:
        ip = socket.gethostbyname(host)
        print(Fore.WHITE + f"\n {host} -> {ip}")
    except socket.gaierror:
        print(Fore.WHITE + f"\n cannot resolve {host}")
    try:
        result = subprocess.run(
            ["getent", "hosts", host],
            capture_output=True, text=True, timeout=5
        )
        if result.stdout:
            print(Fore.WHITE + "\n all addresses:")
            print(Fore.WHITE + result.stdout.strip())
    except Exception:
        pass
    input(Fore.WHITE + "\n press enter")


def system_info():
    os.system('clear')
    print(current_color + "\n system info\n")
    try:
        with open('/etc/os-release') as f:
            for line in f:
                if line.startswith("PRETTY_NAME="):
                    print(Fore.WHITE + " os: " + line.split("=")[1].strip().strip('"'))
                    break
    except Exception:
        pass
    try:
        with open('/proc/uptime') as f:
            uptime = float(f.read().split()[0])
        h = int(uptime // 3600)
        m = int((uptime % 3600) // 60)
        print(Fore.WHITE + f" uptime: {h}h {m}m")
    except Exception:
        pass
    try:
        with open('/proc/cpuinfo') as f:
            for line in f:
                if "model name" in line:
                    print(Fore.WHITE + " cpu: " + line.split(":")[1].strip())
                    break
    except Exception:
        pass
    try:
        with open('/proc/meminfo') as f:
            lines = f.readlines()
        total = int(lines[0].split()[1]) // 1024
        print(Fore.WHITE + f" ram: {total} mb total")
    except Exception:
        pass
    try:
        st = os.statvfs('/')
        free_gb = (st.f_bavail * st.f_frsize) / (1024 ** 3)
        total_gb = (st.f_blocks * st.f_frsize) / (1024 ** 3)
        print(Fore.WHITE + f" disk: {free_gb:.1f} gb free / {total_gb:.1f} gb total")
    except Exception:
        pass
    print(Fore.WHITE + f" hostname: {socket.gethostname()}")
    input(Fore.WHITE + "\n press enter")


def show_settings():
    global current_color
    while True:
        os.system('clear')
        print(current_color + "\n settings\n")
        print(Fore.WHITE + " [1] green")
        print(Fore.WHITE + " [2] cyan")
        print(Fore.WHITE + " [3] red")
        print(Fore.WHITE + " [4] back\n")

        choice = input(current_color + " select: " + Fore.WHITE)

        if choice == '1':
            current_color = Fore.GREEN
        elif choice == '2':
            current_color = Fore.CYAN
        elif choice == '3':
            current_color = Fore.RED
        elif choice == '4':
            break


def main():
    while True:
        os.system('clear')
        print(current_color + ascii_art)
        print(" cyberdeck\n")
        print(Fore.WHITE + " [1] monitor")
        print(Fore.WHITE + " [2] network check")
        print(Fore.WHITE + " [3] scan local")
        print(Fore.WHITE + " [4] tools")
        print(Fore.WHITE + " [5] port scan")
        print(Fore.WHITE + " [6] website vulnerability check")
        print(Fore.WHITE + " [7] dns lookup")
        print(Fore.WHITE + " [8] system info")
        print(Fore.WHITE + " [9] settings")
        print(Fore.WHITE + " [10] exit\n")

        choice = input(current_color + " select: " + Fore.WHITE)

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