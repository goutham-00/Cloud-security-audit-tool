import socket
import ssl

print("=== Cloud Security Audit Tool v1.0 ===")

site = input("Audit cheyalsina website: ")

try:
    ip = socket.gethostbyname(site)
    print(f"[+] IP Found: {ip}")
except:
    print("[-] Website Not Found")
    exit()

try:
    ctx = ssl.create_default_context()
    with socket.create_connection((site, 443), timeout=5) as sock:
        with ctx.wrap_socket(sock, server_hostname=site) as ssock:
            print("[+] HTTPS: SECURE - SSL OK")
except:
    print("[-] HTTPS: NOT SECURE - Risk High")

print("\n[+] Checking Risky Ports...")
for port in [21, 22, 80, 443, 3306, 8080]:
    s = socket.socket()
    s.settimeout(1)
    if s.connect_ex((site, port)) == 0:
        print(f"    Port {port} : OPEN")
    s.close()

print("\n[+] Audit Done! Report Ready.")
