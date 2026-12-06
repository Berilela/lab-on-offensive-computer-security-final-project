import tkinter as tk

class dummyClassARP(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#00ffff")
        self.running = False

        tk.Label(self, text="Test Frame ARP").pack(pady=12)

        tk.Label(self, text="Target IP:").pack(pady=5)
        self.target_ip = tk.Entry(self)
        self.target_ip.pack()

        tk.Label(self, text="Gateway IP:").pack(pady=5)
        self.gateway_ip = tk.Entry(self)
        self.gateway_ip.pack()

        start_button = tk.Button(self, text="Start", command=self.start_arp)
        start_button.pack(pady=5)
        stop_button = tk.Button(self, text="Stop", command=self.stop_arp)
        stop_button.pack(pady=5)

        self.output = tk.Label(self, text="idle")
        self.output.pack(pady=12)

    def start_arp(self):
        target = self.target_ip.get()
        gateway = self.gateway_ip.get()
        if not target or not gateway:
            self.output.config(text="enter both IPs")
            return
        self.running = True
        self.output.config(text="running")


    def stop_arp(self):
        self.running = False
        self.output.config(text="stopped")
