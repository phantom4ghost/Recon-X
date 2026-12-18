#!/usr/bin/env python3
import socket
import termcolor
import pyfiglet

VERSION = "1.0.0"

try:
    banner = termcolor.colored(pyfiglet.figlet_format("RECON-X"), "light_green")
    version = termcolor.colored(f"v{VERSION}", "light_cyan")
    menu = f"\n[1] Domain to IP Lookup\n[2] Reverse DNS Lookup\n[3] Port Checker\n[4] Exit\n"
    print(banner + version)
    print(termcolor.colored("Run './updater.py' to check for updates", "yellow"))
    
    def domain_lookup():
        try:
            domain = input("Enter your domain: ")
            ip = socket.gethostbyname(domain)
        except socket.gaierror:
            code = termcolor.colored(f"\nCould not resolve domain! Please check your internet or input valid domain.", "red")
            print(code)
        else:
            print(f"\n{ip}")
    def dns_lookup():
        print(f"\nDNS lookup function started")
    def port_checker():
        print(f"\nPort checker function started")
        
    while True:
        print(menu)
        num = input(f"Enter your choice: ")
        if num == "1":
            domain_lookup()
        elif num == "2":
            dns_lookup()
        elif num == "3":
            port_checker()
        elif num == "4":
            print(f"\nExiting RECON-X...")
            break
        else:
            print(f"Invalid Choice!")

except KeyboardInterrupt:
    print(f"\nExiting RECON-X...")
