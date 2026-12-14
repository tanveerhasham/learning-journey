import platform
import socket
import sys

print("System Inventory Lab")
print("--------------------")

print("Operating System:", platform.system())
print("OS Version:", platform.release())
print("Python Version:", sys.version.split()[0])
print("Hostname:", socket.gethostname())