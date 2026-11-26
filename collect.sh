#!/bin/bash
echo "=====SYSTEM MONITOR====="

echo "HOSTNAME:"
hostname

echo "UPTIME:"
uptime -p

echo "MEMORY:"
free -h

echo "DISK:"
df -h /

echo "CPU:"
lscpu



echo
"=====END====="
