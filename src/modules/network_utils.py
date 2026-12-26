import tkinter as tk
import ipaddress
import re
import socket
import pandas as pd
import psutil
from scapy.all import ARP, Ether, srp, conf, get_if_list, get_if_addr

class dummyClassNetUtil(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#00ff00")
        tk.Label(self, text="Test Frame NetUtil").pack()

    # Returns the local IPv4 address of the selected interface
    @staticmethod
    def getOwnIP(interface):
        try:
            return get_if_addr(interface)
        except OSError:
            return None

    # broadcasts one ARP packet for one IP adress, and returns the MAC address of that IP adress, If no returns None.
    @staticmethod
    def broadcastARP(IP, interface):
        ans, unans = srp(Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=IP), iface=interface, timeout=2, verbose=False)
        if not ans: 
            return None
        else:
            for s,r in ans:
                return r.sprintf(r"%ARP.hwsrc%")
    
    # To get the gateway of the victim (IP), gets the gateway of the attacker.
    @staticmethod
    def getGatewayIP():
        interface, _, gw_victim_IP = conf.route.route("0.0.0.0")
        return gw_victim_IP, dummyClassNetUtil.broadcastARP(gw_victim_IP, interface)

    # Retrieve the available network interfaces on the computer
    @staticmethod
    def getInterfaces():
        try:
            return [interface for interface in get_if_list() if interface != "lo"]
        except OSError:
            return []

    # Check whether an entered IP address is a valid IPv4 address
    @staticmethod
    def validateIP(IP):
        if not isinstance(IP, str):
            return False
        try:
            ipaddress.IPv4Address(IP)
            return True
        except ValueError:
            return False

    # Check whether the user entered a domain name in an acceptable format
    @staticmethod
    def validateDomain(domain):
        if not isinstance(domain, str) or not domain or len(domain) > 253:
            return False
        labels = domain.split(".")

        for label in labels:
            if not label or len(label) > 63:
                return False

            if label.startswith("-") or label.endswith("-"):
                return False

            if not re.fullmatch(r"[a-zA-Z0-9-]+", label):
                return False

        return True

    # Resolve a domain name into its IP address
    @staticmethod
    def resolveDomain(domain):
        if not dummyClassNetUtil.validateDomain(domain):
            return None
        try:
            return socket.gethostbyname(domain)
        except OSError:
            return None

    # Calculates all the possible IP adresses in that network and returns a list.
    @staticmethod
    def calculateIP(interface):
        if interface == "lo":
            return []

        try:
            all_interfaces = psutil.net_if_addrs()
        except OSError:
            return []

        if interface not in all_interfaces:
            return []

        for address in all_interfaces[interface]:
            if address.family == socket.AF_INET:
                ip = address.address
                netmask = address.netmask
                if not ip or not netmask or ip == "0.0.0.0":
                    continue
                try:
                    network = ipaddress.IPv4Network(f"{ip}/{netmask}", strict=False)
                except ValueError:
                    continue

                if network.num_addresses > 1024:
                    continue

                return [str(host) for host in network.hosts()]

        return []

    # Calls calculateIP() to get the list of all possible IP's in the LAN,
    # Calls the broadcastARP() for to find the MAC address of that IP in the list,
    # Returns the matched MAC addresses to IP's as a dataframe.
    @staticmethod
    def matchIPandMAC(interface):
        list_IP_network = dummyClassNetUtil.calculateIP(interface)
        df_list_MAC_IP = pd.DataFrame(list_IP_network, columns=['IP'])

        MAC_address_list = []
        for i in list_IP_network:
            MAC_address = dummyClassNetUtil.broadcastARP(i, interface)  
            MAC_address_list.append(MAC_address)

        df_list_MAC_IP['MAC'] = MAC_address_list 
        return df_list_MAC_IP    
