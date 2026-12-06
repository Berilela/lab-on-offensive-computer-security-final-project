import tkinter as tk

class dummyClassDNS(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#ff0000")
        self.running = False

        tk.Label(self, text="Test Frame DNS").pack(pady=12)

        tk.Label(self, text="Target Domain:").pack(pady=5)
        self.target_domain = tk.Entry(self)
        self.target_domain.pack()

        tk.Label(self, text="Redirect IP:").pack(pady=5)
        self.redirect_ip = tk.Entry(self)
        self.redirect_ip.pack()

        tk.Label(self, text="Interface:").pack(pady=5)
        self.interface = tk.Entry(self)
        self.interface.insert(0, "eth0")
        self.interface.pack()

        start_button = tk.Button(self, text="Start", command=self.start_dns)
        start_button.pack(pady=5)
        stop_button = tk.Button(self, text="Stop", command=self.stop_dns)
        stop_button.pack(pady=5)

        self.output = tk.Label(self, text="idle")
        self.output.pack(pady=12)

    def start_dns(self):
        domain = self.target_domain.get().strip()
        redirect = self.redirect_ip.get().strip()
        if not domain or not redirect:
            self.output.config(text="enter domain and IP")
            return
        self.running = True
        self.output.config(text="running")

    def stop_dns(self):
        self.running = False
        self.output.config(text="stopped")