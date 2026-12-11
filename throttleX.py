import os, platform

print("Vireon ThrottleX - Check")

# 1. Check its was Intel or AMD
with open("/proc/cpuinfo") as f:
    cpuinfo = f.read()
    if "Intel" in cpuinfo:
        print("CPU: Intel")
    elif "AMD" in cpuinfo:
        print("CPU: AMD")
    else:
        print("CPU: its not Intel/AMD, we cant continue")

# 2. Check the premession MSR
if os.geteuid() != 0:
    print("you need to use sudo")
    print("type: sudo python3 throttleX.py")
else:
    print("done your cpu is ready")
