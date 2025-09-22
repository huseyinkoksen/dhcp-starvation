# Enhanced DHCP Starvation Tool

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Security](https://img.shields.io/badge/security-educational-red.svg)](https://github.com/yourusername/enhanced-dhcp-starvation)

A sophisticated DHCP starvation tool with advanced stealth features for educational and penetration testing purposes.

## ⚠️ DISCLAIMER

**This tool is for educational and authorized penetration testing purposes only. Using this tool against networks without explicit permission is illegal and unethical. The authors are not responsible for any misuse of this software.**

## 🔧 Features

### Core Functionality
- **DHCP Starvation**: Exhausts DHCP server IP pools
- **Stealth Operation**: Advanced evasion techniques
- **Real-time Monitoring**: Live attack statistics
- **Cross-platform**: Works on Linux, macOS, and Windows

### Stealth Features
- ✅ **Time-based Stealth**: Human-like timing patterns
- ✅ **MAC Address Diversity**: Realistic vendor OUI usage
- ✅ **Traffic Pattern Masking**: Mimics legitimate DHCP flows
- ✅ **Adaptive Rate Control**: Dynamic speed adjustment
- ✅ **Source IP Masking**: Private IP range spoofing
- ✅ **Interface Rotation**: Multi-interface support
- ✅ **Timing Obfuscation**: Poisson distribution patterns

## 📋 Requirements

### System Requirements
- Python 3.7 or higher
- Root/Administrator privileges (for raw packet sending)
- Network interface access

### Python Dependencies
```bash
pip install -r requirements.txt
```

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/enhanced-dhcp-starvation.git
   cd enhanced-dhcp-starvation
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   python3 enhanced_dhcp_starvation.py --help
   ```

## 💻 Usage

### Basic Usage
```bash
# Run with default settings
sudo python3 enhanced_dhcp_starvation.py

# Specify interface and parameters
sudo python3 enhanced_dhcp_starvation.py -i wlan0 -r 15 -d 120
```

### Command Line Options
```bash
python3 enhanced_dhcp_starvation.py [OPTIONS]

Options:
  -i, --interface INTERFACE    Network interface to use (default: eth0)
  -r, --rate RATE             Base packet rate per second (default: 10)
  -d, --duration DURATION     Attack duration in seconds (default: 60)
  --list-interfaces           List available interfaces and exit
  -h, --help                  Show help message
```

### Examples

**List available interfaces:**
```bash
python3 enhanced_dhcp_starvation.py --list-interfaces
```

**High-intensity attack:**
```bash
sudo python3 enhanced_dhcp_starvation.py -i eth0 -r 50 -d 300
```

**Stealth mode (low rate):**
```bash
sudo python3 enhanced_dhcp_starvation.py -i wlan0 -r 5 -d 600
```

## 🔍 How It Works

### Attack Mechanism
1. **DHCP Discover Flood**: Sends continuous DHCP Discover packets
2. **MAC Spoofing**: Uses randomized MAC addresses with realistic vendor OUIs
3. **IP Pool Exhaustion**: Forces DHCP server to allocate all available IPs
4. **Stealth Techniques**: Implements multiple evasion methods

### Stealth Implementation
- **Traffic Pattern Analysis**: Mimics legitimate DHCP client behavior
- **Rate Adaptation**: Adjusts packet rate based on network conditions
- **Source Diversity**: Rotates interfaces and spoofs source information
- **Timing Randomization**: Uses statistical distributions for realistic timing

## 📊 Output Example

```
[+] Enhanced DHCP Starvation initialized
[+] Interface: eth0
[+] Base rate: 10 packets/sec
[+] Duration: 60 seconds
[+] Available interfaces: ['eth0', 'wlan0']
[+] Starting enhanced DHCP starvation attack...
[*] Progress: 10.0s/60s | Packets: 85 | Rate: 8.5 pps | Remaining: 50.0s
[*] Interface rotated: eth0 -> wlan0
[*] Progress: 20.0s/60s | Packets: 165 | Rate: 12.3 pps | Remaining: 40.0s
[+] Attack completed!
[+] Total packets sent: 487
[+] Duration: 60.0 seconds
[+] Average rate: 8.1 packets/second
```

## 🛡️ Defense Mechanisms

### Detection Methods
- Monitor DHCP lease exhaustion
- Analyze MAC address patterns
- Check for rapid IP allocations
- Monitor network interface activity

### Mitigation Strategies
- Implement DHCP snooping
- Use port security on switches
- Enable DHCP rate limiting
- Monitor for suspicious DHCP traffic

## 🔧 Development

### Project Structure
```
enhanced-dhcp-starvation/
├── enhanced_dhcp_starvation.py  # Main script
├── requirements.txt             # Python dependencies
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
└── LICENSE                     # MIT License
```

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Scapy](https://scapy.net/) - Packet manipulation library
- Network security community for educational resources
- Penetration testing frameworks for inspiration

## 📚 Educational Resources

- [DHCP Protocol RFC 2131](https://tools.ietf.org/html/rfc2131)
- [Network Security Fundamentals](https://example.com)
- [Penetration Testing Methodology](https://example.com)

## ⚖️ Legal Notice

This software is provided for educational purposes only. Users are responsible for ensuring they have proper authorization before testing on any network. The authors disclaim any liability for misuse of this software.

---

**Remember: Only use this tool on networks you own or have explicit permission to test.**
