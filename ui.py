import tkinter as tk
from tkinter import ttk
from logic import validate_numeric_input, create_configuration_bytes, save_configuration
from constants import TLS12_OPTIONS, TLS13_OPTIONS


class StarConfigUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Star Config Utility V3")
        self.root.geometry("800x500")

        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        self.frame = frame

        self._setup_ui()

    def _setup_ui(self):
        ttk.Label(self.frame, text="Star Config Utility V3", font=("Helvetica", 20)).grid(
            row=0, columnspan=2, pady=10
        )

        # Current password
        ttk.Label(self.frame, text='Current Password (default is "public"):').grid(row=1, column=0, sticky="w")
        self.current_password = ttk.Entry(self.frame, width=50)
        self.current_password.insert(0, "public")
        self.current_password.grid(row=1, column=1, padx=10, pady=5)

        # New password
        ttk.Label(self.frame, text="New Password:").grid(row=2, column=0, sticky="w")
        self.new_password = ttk.Entry(self.frame, width=50)
        self.new_password.insert(0, "public")
        self.new_password.grid(row=2, column=1, padx=10, pady=5)

        # CloudPRNT URL
        ttk.Label(self.frame, text="CloudPRNT URL:").grid(row=3, column=0, sticky="w")
        self.cloudprnt_url = ttk.Entry(self.frame, width=50)
        self.cloudprnt_url.insert(0, "https://device.starprinter.online/cloudprnt/olek")
        self.cloudprnt_url.grid(row=3, column=1, padx=10, pady=5)

        # Polling time
        ttk.Label(self.frame, text="Polling time (seconds):").grid(row=4, column=0, sticky="w")
        self.polling_time = ttk.Entry(self.frame, width=50, validate="key")
        self.polling_time.insert(0, "1")
        self.polling_time["validatecommand"] = (self.polling_time.register(validate_numeric_input), "%P")
        self.polling_time.grid(row=4, column=1, padx=10, pady=5)

        # TLS 1.2
        ttk.Label(self.frame, text="TLS1.2 Cipher Suites Encryption Level:").grid(row=5, column=0, sticky="w")
        self.tls12_var = tk.StringVar(value=TLS12_OPTIONS[0])
        ttk.Combobox(
            self.frame, textvariable=self.tls12_var, values=TLS12_OPTIONS, state="readonly", width=48
        ).grid(row=5, column=1, padx=10, pady=5)

        # TLS 1.3
        ttk.Label(self.frame, text="TLS1.3:").grid(row=6, column=0, sticky="w")
        self.tls13_var = tk.StringVar(value=TLS13_OPTIONS[1])
        ttk.Combobox(
            self.frame, textvariable=self.tls13_var, values=TLS13_OPTIONS, state="readonly", width=48
        ).grid(row=6, column=1, padx=10, pady=5)

        # Save button
        ttk.Button(self.frame, text="Save To File", command=self._save_to_file, width=20).grid(
            row=7, columnspan=2, pady=10
        )

        self.result_label = ttk.Label(self.frame, text="", wraplength=400)
        self.result_label.grid(row=8, columnspan=2, pady=10)

    def _save_to_file(self):
        inputs = {
            "current_password": self.current_password.get(),
            "new_password": self.new_password.get(),
            "cloudprnt_url": self.cloudprnt_url.get(),
            "polling_time": self.polling_time.get(),
            "tls12_index": TLS12_OPTIONS.index(self.tls12_var.get()),
            "tls13_index": TLS13_OPTIONS.index(self.tls13_var.get()),
        }

        data_blocks = create_configuration_bytes(inputs)
        file_path = save_configuration(data_blocks)

        if file_path:
            self.result_label.config(text=f"Saved to: {file_path}")
        else:
            self.result_label.config(text="Save cancelled.")
