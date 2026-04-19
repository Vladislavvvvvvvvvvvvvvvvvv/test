iptables -A INPUT -p tcp --dport 22 -j ACCEPT
iptables -A INPUT -i lo -j ACCEPT


iptables -A INPUT -p tcp -s 192.168.0.199 --dport 8080 -j ACCEPT
iptables -A INPUT -p tcp --dport 8080 -j DROP
iptables -A INPUT -p tcp -s 127.0.0.1 --dport 5432 -j ACCEPT
iptables -A INPUT -p tcp --dport 5432 -j DROP


iptables -A INPUT -p tcp --dport 5000 -j ACCEPT
