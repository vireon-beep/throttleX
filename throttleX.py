import os
import sys
import struct
import platform
import subprocess

print("=== ThrottleX by Vireon ===")
print(".YOUR NEW POWER.")

# 1. Check Sudo
if os.geteuid() != 0:
    print("ERROR: sudo required")
    print("type: sudo python3 throttleX.py")
    sys.exit(1)

# 2. Check CPU
cpu_info = platform.processor()
print(f"CPU: {cpu_info}")

try:
    cpuinfo = open("/proc/cpuinfo").read()
except:
    cpuinfo = ""

if "Intel" in cpu_info or "Intel" in cpuinfo:
    print("Intel detected - OK!")
elif "AMD" in cpu_info or "AMD" in cpuinfo:
    print("AMD detected - OK!")
else:
    print("CPU not defined, continue with Intel mode")

# 3. Load MSR
os.system("modprobe msr")

# 4. UNLOCK CPU
print("\nUnlocking CPU...")

# 0x4005d -> 0x4005c : remove Bit 0 (BD PROCHOT)
commands = [
    ["wrmsr", "-a", "0x1FC", "0x4005c"],
    ["wrmsr", "-a", "0x199", "0x1800"],
    ["wrmsr", "-a", "0x1AD", "0x12121212"],
]

for cmd in commands:
    try:
        subprocess.run(cmd, check=True)
        print(f"OK: {' '.join(cmd)}")
    except Exception as e:
        print(f"Erreur: {cmd} - {e}")

print("\nDONE! type: cat /proc/cpuinfo | grep MHz")
