import socket
import threading
import time
import argparse
from datetime import datetime
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Banner
print(Fore.CYAN + "=" * 60)
print(Fore.CYAN + "        SYNTECXHUB TCP PORT SCANNER")
print(Fore.CYAN + "          Developed by Tejaswini")
print(Fore.CYAN + "=" * 60)

# Command-line arguments
parser = argparse.ArgumentParser(description="TCP Port Scanner")
parser.add_argument("-t", "--target", required=True, help="Target IP or Domain")
parser.add_argument("-s", "--start", type=int, required=True, help="Starting Port")
parser.add_argument("-e", "--end", type=int, required=True, help="Ending Port")

args = parser.parse_args()

target = args.target
start_port = args.start
end_port = args.end

# Resolve hostname
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print(Fore.RED + "Invalid Hostname!")
    exit()

print(Fore.YELLOW + f"\nTarget Domain : {target}")
print(Fore.YELLOW + f"Resolved IP   : {target_ip}")
print(Fore.YELLOW + f"Port Range    : {start_port}-{end_port}\n")

open_ports = []

# Scan Function
def scan_port(port):
    try:
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(1)

        result = scanner.connect_ex((target_ip, port))

        if result == 0:
            print(Fore.GREEN + f"[+] Port {port} OPEN")
            open_ports.append(port)

        scanner.close()

    except OSError:
        pass

start_time = time.time()

threads = []

for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

end_time = time.time()

print(Fore.CYAN + "\n" + "=" * 60)
print(Fore.CYAN + "SCAN SUMMARY")
print(Fore.CYAN + "=" * 60)

if open_ports:
    for port in sorted(open_ports):
        print(Fore.GREEN + f"Open Port : {port}")
else:
    print(Fore.RED + "No Open Ports Found.")

print(Fore.YELLOW + f"\nTotal Open Ports : {len(open_ports)}")
print(Fore.YELLOW + f"Time Taken       : {round(end_time-start_time,2)} seconds")

# Save Results
with open("results.txt", "w") as file:
    file.write("PORT SCANNER REPORT\n")
    file.write("=" * 40 + "\n")
    file.write(f"Target Domain : {target}\n")
    file.write(f"Target IP     : {target_ip}\n")
    file.write(f"Port Range    : {start_port}-{end_port}\n")
    file.write(f"Scan Date     : {datetime.now()}\n\n")

    if open_ports:
        file.write("Open Ports\n")
        file.write("-" * 20 + "\n")
        for port in sorted(open_ports):
            file.write(f"{port}\n")
    else:
        file.write("No Open Ports Found\n")

    file.write(f"\nTotal Open Ports : {len(open_ports)}\n")
    file.write(f"Time Taken : {round(end_time-start_time,2)} seconds\n")

print(Fore.MAGENTA + "\nResults saved to results.txt")