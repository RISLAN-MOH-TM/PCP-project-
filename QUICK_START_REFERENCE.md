# Quick Start Reference Card

## 🚀 Daily Startup (3 Steps)

### 1. Start Kali Server (On Kali Linux)
```bash
cd /path/to/project
python3 kali_server.py --ip 0.0.0.0 --port 5000
```
**Wait for:** `Status: Healthy` message

---

### 2. Start Claude Desktop (On Windows)
- Just open Claude Desktop
- MCP server starts automatically
- Wait ~5 seconds for initialization

---

### 3. Verify Connection (In Claude Desktop)
```
Check Kali server status
```
**Expected:** `🟢 Server: ONLINE & Healthy`

---

## 🧪 Quick Tests

### Test CVE Database
```
Search CVE database for "apache 2.4.49"
```

### Test PayloadsAllTheThings
```
List available vulnerability types
```

### Test Scanning
```
Run nmap scan on scanme.nmap.org
```

---

## 🎯 Run Full Pentest

### Copy-Paste Template:
```
⚠️ AUTHORIZATION CHECK:
Target: http://[YOUR-TARGET]
Authorization: [Reference to authorization document]
Date: [Today's date]

Scan http://[YOUR-TARGET] and generate a comprehensive 
penetration test report with CVE intelligence and 
exploitation techniques.
```

---

## 🔧 Common Commands

### Kali Server
```bash
# Start server
python3 kali_server.py --ip 0.0.0.0 --port 5000

# Check if running
ps aux | grep kali_server

# Stop server
Ctrl+C
```

### CVE Database
```powershell
# Search
python rag.py --search "apache rce"

# Lookup specific CVE
python rag.py --lookup CVE-2021-44228

# Check stats
python rag.py --stats
```

### PayloadsAllTheThings
```powershell
# Test library
python payload_loader.py

# Check wordlists
python update_wordlists.py
```

---

## 🆘 Quick Troubleshooting

### Can't connect to Kali?
```bash
# On Kali:
sudo ufw allow 5000/tcp
python3 kali_server.py --ip 0.0.0.0 --port 5000

# On Windows:
ping [KALI-IP]
curl http://[KALI-IP]:5000/health
```

### CVE database not working?
```powershell
python rag.py --build-vectors
python rag.py --stats
```

### MCP not loading?
1. Close Claude Desktop completely
2. Check config: `%APPDATA%\Claude\claude_desktop_config.json`
3. Restart Claude Desktop

---

## 📊 System Status Check

### In Claude Desktop:
```
Run complete system health check
```

**Should show:**
- ✅ Kali Server: Healthy
- ✅ CVE Database: 320k+ CVEs
- ✅ PayloadsAllTheThings: 64+ types
- ✅ Overall: ALL SYSTEMS OPERATIONAL

---

## 🎯 Safe Testing Targets

### Public Test Sites (Always Authorized):
- `http://testphp.vulnweb.com`
- `http://scanme.nmap.org`
- `http://testhtml5.vulnweb.com`

### Your Own Lab:
- DVWA (Damn Vulnerable Web App)
- WebGoat
- Metasploitable
- HackTheBox machines
- TryHackMe rooms

---

## ⚠️ Before Every Scan

- [ ] Written authorization obtained
- [ ] Scope clearly defined
- [ ] Testing window agreed
- [ ] Emergency contact available
- [ ] Backup confirmed

---

## 📁 Important Files

### On Kali:
- `kali_server.py` - Main server

### On Windows:
- `mcp_server.py` - MCP server
- `rag.py` - CVE database
- `payload_loader.py` - Payloads
- `.env` - Configuration
- `UPDATED_PENTEST_PROMPT.txt` - Full prompt

### Reports:
- `results/raw/*.json` - Scan outputs
- `results/reports/*.html` - Generated reports

---

## 🔗 Quick Links

- Full Guide: `COMPLETE_STARTUP_GUIDE.md`
- README: `README.md`
- Ethical Use: `ETHICAL_USE_AND_SAFETY.md`
- Payloads Guide: `HOW_PAYLOADS_INTEGRATION_WORKS.md`

---

**Keep this card handy for daily use! 📌**
