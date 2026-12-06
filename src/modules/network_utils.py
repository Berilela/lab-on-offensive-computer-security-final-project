import tkinter as tk
import pandas as pd

class dummyClassNetUtil(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#00ff00")
        tk.Label(self, text="Test Frame NetUtil").pack()

    # IP adress of the attacker
    IP_src = IP_client

    # broadcasts one ARP packet for one IP adress, and returns the MAC address of that IP adress, If no returns None.
    def broadcastARP(IP):
        ans, unans = srp(Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=IP), timeout=2)
        if not ans: 
            return None
        else:
            for s,r in ans:
                return r.sprintf(r"%ARP.hwsrc%")
    
    # To get the gateway of the victim (IP), gets the gateway of the attacker.
    def getGatewayIP():
        gw_victim_IP = conf.route.route("0.0.0.0")
        return gw_victim_IP, broadcastARP(gw_victim_IP)

    # Calculates all the possible IP adresses in that network and returns a list.
    def calculateIP():


    # Calls calculateIP() to get the list of all possible IP's in the LAN,
    # Calls the broadcastARP() for to find the MAC address of that IP in the list,
    # Returns the matched MAC addresses to IP's as a dataframe.
    def matchIPandMAC():
        list_IP_network = calculateIP()
        df_list_MAC_IP = pd.DataFrame(list_IP_network, columns=['IP'])

        MAC_address_list = []
        for i in list_IP_network:
            MAC_address = broadcastARP(i)  
            MAC_address_list.append(MAC_address)

        df_list_MAC_IP['MAC'] = MAC_address_list 
        return df_list_MAC_IP