#!/bin/bash
# Nikto Diagnostic Script - Run this on Kali Linux

echo "=========================================="
echo "NIKTO DIAGNOSTIC SCRIPT"
echo "=========================================="
echo ""

# Check if nikto is installed
echo "1. Checking if nikto is installed..."
if command -v nikto &> /dev/null; then
    echo "   ✅ nikto is installed"
    NIKTO_PATH=$(which nikto)
    echo "   Path: $NIKTO_PATH"
else
    echo "   ❌ nikto is NOT installed"
    echo "   Fix: sudo apt install nikto -y"
    exit 1
fi

echo ""

# Check nikto version
echo "2. Checking nikto version..."
nikto -Version 2>&1 | head -5

echo ""

# Check current PATH
echo "3. Current PATH environment:"
echo "   $PATH"

echo ""

# Check if nikto is in PATH
echo "4. Checking if nikto directory is in PATH..."
NIKTO_DIR=$(dirname "$NIKTO_PATH")
if [[ ":$PATH:" == *":$NIKTO_DIR:"* ]]; then
    echo "   ✅ $NIKTO_DIR is in PATH"
else
    echo "   ⚠️  $NIKTO_DIR is NOT in PATH"
fi

echo ""

# Test nikto command
echo "5. Testing nikto command..."
if nikto -h 2>&1 | grep -q "Options:"; then
    echo "   ✅ nikto command works"
else
    echo "   ❌ nikto command failed"
fi

echo ""

# Check kali_server.py process
echo "6. Checking if kali_server.py is running..."
if pgrep -f kali_server.py > /dev/null; then
    echo "   ✅ kali_server.py is running"
    PID=$(pgrep -f kali_server.py)
    echo "   PID: $PID"
    echo ""
    echo "   ⚠️  You need to RESTART kali_server.py for PATH fix to work!"
    echo "   Run: pkill -f kali_server.py && python kali_server.py --ip 0.0.0.0 --port 5000"
else
    echo "   ❌ kali_server.py is NOT running"
    echo "   Start it: python kali_server.py --ip 0.0.0.0 --port 5000"
fi

echo ""

# Test subprocess with minimal PATH
echo "7. Testing subprocess with minimal PATH..."
python3 << 'EOF'
import subprocess
import os

# Test 1: Without explicit PATH (will fail)
print("   Test 1: subprocess without PATH...")
try:
    env_minimal = {'PATH': '/bin:/usr/bin'}
    result = subprocess.run('nikto -Version', shell=True, capture_output=True, env=env_minimal, timeout=2)
    if result.returncode == 0:
        print("   ✅ Works with minimal PATH")
    else:
        print(f"   ❌ Failed with minimal PATH (exit code {result.returncode})")
except Exception as e:
    print(f"   ❌ Error: {e}")

# Test 2: With full PATH (should work)
print("   Test 2: subprocess with full PATH...")
try:
    env_full = os.environ.copy()
    env_full['PATH'] = '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'
    result = subprocess.run('nikto -Version', shell=True, capture_output=True, env=env_full, timeout=2)
    if result.returncode == 0:
        print("   ✅ Works with full PATH")
    else:
        print(f"   ❌ Failed with full PATH (exit code {result.returncode})")
except Exception as e:
    print(f"   ❌ Error: {e}")
EOF

echo ""
echo "=========================================="
echo "DIAGNOSIS COMPLETE"
echo "=========================================="
echo ""
echo "NEXT STEPS:"
echo "1. If nikto is installed and works, restart kali_server.py"
echo "2. Run: pkill -f kali_server.py"
echo "3. Run: python kali_server.py --ip 0.0.0.0 --port 5000"
echo "4. Test again from Claude Desktop"
echo ""
