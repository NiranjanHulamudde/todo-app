#!/bin/bash

# Flush existing rules
sudo iptables -F
sudo iptables -X

# Default policies
sudo iptables -P INPUT DROP
sudo iptables -P FORWARD DROP
sudo iptables -P OUTPUT ACCEPT

# Allow loopback
sudo iptables -A INPUT -i lo -j ACCEPT

# Allow established connections
sudo iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# Allow SSH (port 22)
sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT

# Allow Flask app (port 5000)
sudo iptables -A INPUT -p tcp --dport 5000 -j ACCEPT

# Allow PostgreSQL (port 5432) - only from localhost
sudo iptables -A INPUT -p tcp -s 127.0.0.1 --dport 5432 -j ACCEPT

# Allow ping
sudo iptables -A INPUT -p icmp --icmp-type echo-request -j ACCEPT

# Log dropped packets (optional)
sudo iptables -A INPUT -j LOG --log-prefix "DROPPED: "

echo "Firewall rules applied!"
sudo iptables -L -n
