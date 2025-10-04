# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### Issue 1: "Address already in use" Error

**Error Message:**
```
[S]: Socket error: [WinError 10048] Only one usage of each socket address...
```

**Solution:**
```powershell
# Option A: Wait 60 seconds and try again

# Option B: Find and kill the process
netstat -ano | findstr :50007
# Find the PID (last number)
taskkill /PID <number> /F

# Option C: Use a different port
# Edit server.py and client.py, change PORT = 50007 to PORT = 50008
```

---

### Issue 2: Client Can't Connect to Server

**Error Message:**
```
[C]: Connection error: [WinError 10061] No connection could be made...
```

**Solutions:**

1. **Make sure server is running FIRST**
   ```powershell
   # Terminal 1: Start server first
   python server.py
   # Wait for "Server is listening..." message
   
   # Terminal 2: Then start client
   python client.py
   ```

2. **Check firewall**
   - Windows Firewall might be blocking Python
   - Allow Python through firewall when prompted
   - Or temporarily disable firewall for testing

3. **Verify port number matches**
   - Both files must use same PORT number
   - Check line in server.py: `PORT = 50007`
   - Check line in client.py: `PORT = 50007`

---

### Issue 3: Can't Find Loopback Adapter in Wireshark

**Problem:** Don't see loopback adapter in Wireshark

**Solution:**

1. **Reinstall Wireshark with Npcap:**
   - Download: https://www.wireshark.org/download.html
   - During installation, CHECK the box: "Install Npcap"
   - Restart computer if needed

2. **Look for these names:**
   - "Npcap Loopback Adapter"
   - "Adapter for loopback traffic capture"
   - May be listed as "\Device\NPF_Loopback"

3. **Alternative: Capture on network adapter**
   - Use your WiFi or Ethernet adapter instead
   - Both client and server on same machine will still work
   - Traffic will show as 127.0.0.1 → 127.0.0.1

---

### Issue 4: No Packets Captured in Wireshark

**Problem:** Wireshark running but shows 0 packets

**Solutions:**

1. **Check capture filter syntax:**
   ```
   Correct:   tcp.port == 50007
   Wrong:     tcp port 50007  (this is display filter syntax)
   ```

2. **Make sure filter is applied:**
   - Clear any existing filters
   - Type filter in the capture filter box (near interface selection)
   - NOT in the display filter box

3. **Verify Wireshark is running as Administrator:**
   - Right-click Wireshark → Run as administrator

4. **Check you're on correct interface:**
   - Loopback for same-machine capture
   - WiFi/Ethernet for network capture

---

### Issue 5: Output File Doesn't Match Expected

**Problem:** out-proj.txt content is different

**Debug:**

1. **Test the logic first:**
   ```powershell
   python test_logic.py
   ```
   Should show all tests PASS.

2. **Check input file:**
   ```powershell
   cat in-proj.txt
   ```
   Should have exactly 4 lines.

3. **Verify no extra newlines:**
   - Input file should NOT have blank lines
   - Each line should end with newline

4. **Manual test:**
   ```python
   # Test in Python
   msg = "HELLO"
   print(msg.swapcase()[::-1])
   # Should output: olleh
   ```

---

### Issue 6: Can't Connect from Another Computer (Part 2)

**Problem:** Network capture doesn't work

**Solutions:**

1. **Verify both computers on same network:**
   ```powershell
   # On server PC, find IP
   ipconfig
   
   # On client PC, test connection
   ping <server_ip>
   ```

2. **Check Windows Firewall:**
   - Allow Python through firewall
   - Or add rule for port 50007:
     ```
     Control Panel → Windows Firewall → Advanced Settings
     → Inbound Rules → New Rule → Port → TCP 50007
     ```

3. **Verify IP address in client.py:**
   ```python
   # client.py should have:
   HOST = '192.168.1.100'  # Your server's actual IP
   # NOT:
   HOST = 'localhost'
   ```

4. **Test with telnet:**
   ```powershell
   # On client computer, test if port is reachable
   telnet <server_ip> 50007
   # If connection refused, firewall is blocking
   ```

---

### Issue 7: Wireshark Shows Encrypted/Garbled Data

**Problem:** Can't see "Welcome to CS 352!" in plaintext

**This is normal IF:**
- You're using HTTPS or SSH tunnel
- Traffic is encrypted

**This is NOT normal for this project because:**
- We're using plain TCP sockets
- No encryption/TLS

**Solution:**
1. Make sure you're looking at TCP, not TLS packets
2. Filter: `tcp.port == 50007`
3. Right-click packet → Follow → TCP Stream
4. Should see plaintext messages

---

### Issue 8: Python Not Found

**Error Message:**
```
'python' is not recognized as an internal or external command
```

**Solutions:**

1. **Try python3 instead:**
   ```powershell
   python3 server.py
   ```

2. **Find Python path:**
   ```powershell
   where python
   # Or
   where python3
   ```

3. **Add Python to PATH:**
   - Windows Search → "Environment Variables"
   - Add Python installation folder to PATH
   - Restart PowerShell

4. **Reinstall Python:**
   - Download from python.org
   - CHECK "Add Python to PATH" during installation

---

### Issue 9: Permission Denied on out-proj.txt

**Problem:** Can't write to output file

**Solutions:**

1. **Close any programs using the file:**
   - Close Excel, Notepad, VSCode if viewing the file
   - Try again

2. **Run as Administrator:**
   ```powershell
   # Right-click PowerShell → Run as administrator
   python server.py
   ```

3. **Check file permissions:**
   - Right-click out-proj.txt → Properties → Security
   - Make sure you have Write permission

---

### Issue 10: Server Won't Stop

**Problem:** Server keeps running, can't close

**Solutions:**

1. **In server window, press Ctrl+C**

2. **Find and kill the process:**
   ```powershell
   # Find Python processes
   Get-Process python
   
   # Kill specific process
   Stop-Process -Id <PID>
   
   # Or kill all Python processes (careful!)
   Stop-Process -Name python
   ```

3. **Close the terminal window**

---

## Quick Reference Commands

### PowerShell Commands
```powershell
# Navigate to project
cd "d:\Code\Project-1-TCP-Socket-Programming-and-Packet-Capture\assignment1\assignment1"

# Run test
.\run_test.ps1

# Run server
python server.py

# Run client (new window)
python client.py

# Check output
cat out-proj.txt

# Find your IP
ipconfig

# Check port usage
netstat -ano | findstr :50007

# Kill process by PID
taskkill /PID <number> /F
```

### Wireshark Filters

**Capture Filters (before capturing):**
```
tcp.port == 50007
tcp port 50007 and host 192.168.1.100
```

**Display Filters (after capturing):**
```
tcp.port == 50007
tcp contains "Welcome to CS 352!"
tcp.port == 50007 && tcp.len > 0
ip.addr == 192.168.1.100
```

### File Locations
```
Server:           server.py
Client:           client.py
Input:            in-proj.txt
Output:           out-proj.txt (generated)
Test script:      test_logic.py
Auto-run:         run_test.ps1
Report template:  REPORT_TEMPLATE.md
Your TODO:        YOUR_TODO_LIST.md
This file:        TROUBLESHOOTING.md
```

---

## Still Having Issues?

1. **Check the README.md** for detailed setup instructions
2. **Run test_logic.py** to verify the code logic is correct
3. **Check YOUR_TODO_LIST.md** for step-by-step guide
4. **Ask me for help!** Provide:
   - Exact error message
   - What step you're on
   - Screenshot if possible

---

**Last Updated:** October 3, 2025
