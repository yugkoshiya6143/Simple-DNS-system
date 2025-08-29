import shutil

def load_from_file(file_name="records.txt"):
    dns_list = {}
    try:
        file = open(file_name, "r")
        for line in file:
            if line.strip():
                domain, ip = line.strip().split(",", 1)
                dns_list[domain] = ip
        file.close()
    except FileNotFoundError:
        dns_list = {
            "example.com": "93.184.216.34",
            "google.com": "142.250.190.14",
            "python.org": "151.101.0.223",
            "github.com": "140.82.121.4",
            "facebook.com": "157.240.241.35",
            "test.net": "10.0.0.1",
            "amazon.com": "205.251.242.103",
            "wikipedia.org": "91.198.174.192",
            "twitter.com": "104.244.42.65",
            "stackoverflow.com": "151.101.1.69"
        }
        file = open(file_name, "w")
        for domain, ip in dns_list.items():
            file.write(f"{domain},{ip}\n")
        file.close()
        print("Hey, I created a new file with some starter records!")
    return dns_list

def save_to_file(file_name="records.txt"):
    file = open(file_name, "w")
    for domain, ip in dns_records.items():
        file.write(f"{domain},{ip}\n")
    file.close()

def make_backup():
    try:
        shutil.copy("records.txt", "backup.txt")
        print("Backup made! Your records are safe in 'backup.txt'.")
    except FileNotFoundError:
        save_to_file()
        shutil.copy("records.txt", "backup.txt")
        print("No file was there, so I made one and backed it up!")

dns_records = load_from_file()

def check_ip(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit() or int(part) > 255 or int(part) < 0:
            return False
    return True

def check_domain(domain):
    if "." not in domain or " " in domain:
        return False
    endings = [".com", ".org", ".net", ".edu"]
    return domain.lower().endswith(tuple(endings))

def find_ip(domain):
    domain = domain.lower()
    if domain in dns_records:
        return dns_records[domain]
    return f"Sorry, '{domain}' isn't in our list!"

def add_new(domain, ip):
    domain = domain.lower()
    if domain in dns_records:
        print(f"'{domain}' pehle se hi add kiya hua hai!")
        return
    if not check_domain(domain):
        print("Oops! That domain doesn't look right.")
        return
    if not check_ip(ip):
        print("Hmm, that IP doesn't seem valid.")
        return
    dns_records[domain] = ip
    save_to_file()
    print(f"Added '{domain}' with IP '{ip}'!")

def change_ip(domain, ip):
    domain = domain.lower()
    if domain not in dns_records:
        print(f"I can't find '{domain}' to change!")
        return
    if not check_ip(ip):
        print("That new IP doesn't look right.")
        return
    dns_records[domain] = ip
    save_to_file()
    print(f"Updated '{domain}' to '{ip}'!")

def remove(domain):
    domain = domain.lower()
    if domain in dns_records:
        del dns_records[domain]
        save_to_file()
        print(f"Removed '{domain}'!")
    else:
        print(f"'{domain}' isn't in our list!")

def show_all():
    if dns_records:
        print("\nHere's what we have:")
        for domain, ip in dns_records.items():
            print(f"  {domain} -> {ip}")
    else:
        print("Nothing to show yet!")

def search(term):
    term = term.lower()
    found_any = False
    print("\nHere's what I found:")
    for domain, ip in dns_records.items():
        if term in domain:
            print(f"  {domain} -> {ip}")
            found_any = True
    if not found_any:
        print(f"No matches for '{term}'!")

print("Welcome to our Simple DNS System!")
while True:
    print("\nWhat do you want to do?")
    print("1. Find an IP")
    print("2. Add a record")
    print("3. Change a record")
    print("4. Remove a record")
    print("5. Show all records")
    print("6. Search records")
    print("7. Make a backup")
    print("8. Exit")
    choice = input("Pick an option (1-8): ").strip()

    if choice == "1":
        domain = input("Which domain? ").strip()
        print(find_ip(domain))
    elif choice == "2":
        domain = input("Enter the domain: ").strip()
        ip = input("Enter the IP: ").strip()
        add_new(domain, ip)
    elif choice == "3":
        domain = input("Which domain to change? ").strip()
        ip = input("New IP: ").strip()
        change_ip(domain, ip)
    elif choice == "4":
        domain = input("Which domain to remove? ").strip()
        remove(domain)
    elif choice == "5":
        show_all()
    elif choice == "6":
        term = input("What to search for? ").strip()
        search(term)
    elif choice == "7":
        make_backup()
    elif choice == "8":
        save_to_file()
        print("See you later!")
        break
    else:
        print("Oops, pick a number between 1 and 8!")