# 🌐 Simple DNS System Simulator

A user-friendly Domain Name System (DNS) simulator built in Python that helps you understand how DNS works through hands-on interaction. This educational tool provides a complete DNS management experience with an intuitive menu-driven interface.

## 📋 Project Overview

This DNS simulator allows users to:
- **Manage DNS records** with domain names and IP addresses
- **Search and filter** records by domain names
- **Validate domains and IPs** to ensure data integrity
- **Create automatic backups** to prevent data loss
- **Learn DNS concepts** through practical implementation

Perfect for students learning networking concepts, Python programming, or anyone curious about how DNS systems work!

## ✨ Features

### Core Functionality
- 🔍 **IP Lookup** - Find IP addresses for registered domains
- ➕ **Add Records** - Register new domain-IP pairs with validation
- ✏️ **Modify Records** - Update existing IP addresses for domains
- 🗑️ **Remove Records** - Delete unwanted DNS entries
- 📋 **View All Records** - Display complete DNS database
- 🔎 **Smart Search** - Find domains using partial name matching
- 💾 **Automatic Backup** - Create secure backups of your DNS records

### Data Management
- **Persistent Storage** - Records saved in `records.txt` file
- **Auto-initialization** - Loads 10 default records if no file exists
- **Data Validation** - Ensures proper domain (.com, .org, .net, .edu) and IP formats
- **Duplicate Prevention** - Alerts when trying to add existing domains
- **Backup System** - Creates `backup.txt` for data safety

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your system
- No additional libraries required (uses only built-in Python modules)

### Installation & Setup

1. **Download the project**
   ```bash
   # Clone or download the DNS simulator
   git clone <repository-url>
   cd simple-dns-system
   ```

2. **Run the application**
   ```bash
   python dns_simulator.py
   ```

3. **Start using!**
   - The program will automatically create a `records.txt` file with sample data if none exists
   - Follow the menu prompts to manage your DNS records

## 💻 Usage Guide

### Main Menu Options

```
Welcome to our Simple DNS System!

What do you want to do?
1. Find an IP          - Look up IP address for a domain
2. Add a record        - Register new domain-IP pair
3. Change a record     - Update existing IP address
4. Remove a record     - Delete domain entry
5. Show all records    - Display all stored records
6. Search records      - Find domains by partial name
7. Make a backup       - Create backup copy of records
8. Exit               - Save and quit the program
```

### Example Usage

**Finding an IP Address:**
```
Pick an option (1-8): 1
Which domain? google.com
142.250.190.14
```

**Adding a New Record:**
```
Pick an option (1-8): 2
Enter the domain: mysite.com
Enter the IP: 192.168.1.100
Added 'mysite.com' with IP '192.168.1.100'!
```

**Searching Records:**
```
Pick an option (1-8): 6
What to search for? google

Here's what I found:
  google.com -> 142.250.190.14
```

## 📁 File Structure

```
simple-dns-system/
├── dns_simulator.py      # Main application file
├── records.txt          # DNS records database (auto-created)
├── backup.txt           # Backup file (created when needed)
└── README.md           # Project documentation
```

## 🔧 Technical Implementation

### Core Components

**Data Storage:**
- Uses simple CSV format in `records.txt`
- Format: `domain,ip_address`
- Automatic file creation with 10 default records

**Validation System:**
- **Domain Validation:** Checks for proper format and supported TLDs (.com, .org, .net, .edu)
- **IP Validation:** Ensures valid IPv4 format (0-255 for each octet)
- **Duplicate Prevention:** Prevents adding existing domains

**Key Functions:**
- `load_from_file()` - Loads DNS records from file or creates defaults
- `save_to_file()` - Persists records to storage
- `check_domain()` / `check_ip()` - Input validation
- `make_backup()` - Creates backup using shutil module

### Default Records
The system comes with 10 pre-configured records:
```
example.com → 93.184.216.34
google.com → 142.250.190.14
python.org → 151.101.0.223
github.com → 140.82.121.4
facebook.com → 157.240.241.35
test.net → 10.0.0.1
amazon.com → 205.251.242.103
wikipedia.org → 91.198.174.192
twitter.com → 104.244.42.65
stackoverflow.com → 151.101.1.69
```

## 🎯 Learning Objectives

This project demonstrates key programming concepts:

### Python Fundamentals
- **File I/O Operations** - Reading, writing, and managing text files
- **Data Structures** - Using dictionaries for efficient key-value storage
- **String Processing** - Parsing, validation, and manipulation
- **Control Flow** - Loops, conditionals, and menu systems
- **Exception Handling** - Managing FileNotFoundError gracefully
- **Input Validation** - Ensuring data integrity and user experience

### Networking Concepts
- **DNS Basics** - Understanding domain name to IP mapping
- **Record Management** - CRUD operations on DNS entries
- **Data Persistence** - Storing and retrieving network configuration

## 🚧 Current Limitations

- **Local Only** - Not a real DNS server, works locally
- **Limited TLDs** - Only supports .com, .org, .net, .edu domains
- **IPv4 Only** - No IPv6 support currently
- **No Restore** - Backup created but no automatic restore feature
- **Basic Interface** - Command-line only, no GUI

## 🔮 Future Enhancements

Potential improvements for advanced users:
- 🌐 **Network Integration** - Make it a real DNS server
- 🎨 **GUI Interface** - Add graphical user interface
- 📝 **More Record Types** - Support MX, CNAME, AAAA records
- 🔄 **Restore Feature** - Implement backup restore functionality
- 🌍 **Extended TLD Support** - Add more top-level domains
- 📊 **Usage Statistics** - Track query patterns and performance
- 🔒 **Security Features** - Add authentication and access control

## 🤝 Contributing

This educational project welcomes improvements:
1. Fork the repository
2. Create a feature branch
3. Add your enhancements
4. Test thoroughly
5. Submit a pull request

Ideas for contributions:
- Add more validation rules
- Improve error messages
- Add logging functionality
- Create automated tests
- Enhance documentation

## 📚 Educational Resources

To learn more about DNS and networking:
- [How DNS Works](https://howdns.works/) - Interactive DNS guide
- [RFC 1035](https://tools.ietf.org/html/rfc1035) - DNS Implementation Standard
- [Python File Handling](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Networking Fundamentals](https://www.cisco.com/c/en/us/solutions/small-business/resource-center/networking/networking-basics.html)

## 📄 License

This project is open-source and available under the MIT License. Free to use for educational purposes.

## 👨‍💻 Author

**Academic Project**  
Created for networking and Python programming education  
Demonstrates practical DNS concepts through hands-on coding

---

**🌐 Happy Learning & Networking! 🚀**

This simulator provides a perfect introduction to DNS concepts while building practical Python programming skills.
