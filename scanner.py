import socket
from datetime import datetime

# Eng ko'p ishlatiladigan portlar va ularning xizmatlari
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    8000: "Django / Dev Server",
    8080: "HTTP-Alt",
}


def scan_target(target: str, ports: dict[int, str], timeout: float = 0.5) -> None:
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"[!] Xatolik: '{target}' manzili topilmadi.")
        return

    print("-" * 50)
    print(f"Nishon: {target} ({ip})")
    print(f"Boshlanish vaqti: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    open_ports = []

    for port, service in ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()

        if result == 0:
            print(f"[+] Port {port:<5} ({service}) — OCHIQ")
            open_ports.append((port, service))

    print("-" * 50)
    if open_ports:
        print(f"Jami ochiq portlar: {len(open_ports)} ta")
    else:
        print("Ko‘rsatilgan portlar orasida ochiq port topilmadi.")
    print(f"Tugash vaqti: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    print("=== Mini Port Scanner ===")
    print("Eslatma: Faqat o'zingizga tegishli yoki ruxsat etilgan tarmoqda ishlating!\n")
    user_target = input("IP yoki domenni kiriting (masalan: 127.0.0.1): ").strip()

    if user_target:
        scan_target(user_target, COMMON_PORTS)
    else:
        print("[!] Manzil kiritilmadi.")