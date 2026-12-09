
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
# Parking configuration
TOTAL_SLOTS = 10
PARKING_RATE = 50  # Rs per hour
parking_slots = {}
vehicle_history = []
class SmartParkingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Parking Management System")
        self.root.geometry("750x650")
        self.root.configure(bg="#17202A")
        title = tk.Label(
            root,
            text="SMART PARKING MANAGEMENT SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#17202A",
            fg="#00E5FF"
        )
        title.pack(pady=20)
        self.status = tk.Label(
            root,
            text="Available Slots: 10 | Occupied Slots: 0",
            font=("Arial", 14, "bold"),
            bg="#17202A",
            fg="white"
        )
        self.status.pack(pady=10)
        # Vehicle input
        tk.Label(
            root,
            text="Enter Vehicle Number:",
            font=("Arial", 12),
            bg="#17202A",
            fg="white"
        ).pack()
        self.vehicle_entry = tk.Entry(
            root,
            font=("Arial", 14),
            justify="center"
        )
        self.vehicle_entry.pack(pady=10)
        # Buttons
        tk.Button(
            root,
            text="PARK VEHICLE",
            font=("Arial", 12, "bold"),
            bg="#27AE60",
            fg="white",
            width=20,
            command=self.park_vehicle
        ).pack(pady=8)
        tk.Button(
            root,
            text="REMOVE VEHICLE",
            font=("Arial", 12, "bold"),
            bg="#E74C3C",
            fg="white",
            width=20,
            command=self.remove_vehicle
        ).pack(pady=8)
        tk.Button(
            root,
            text="REFRESH PARKING STATUS",
            font=("Arial", 11, "bold"),
            bg="#2980B9",
            fg="white",
            width=25,
            command=self.update_status
        ).pack(pady=8)
        # Parking slots display
        tk.Label(
            root,
            text="PARKING SLOT STATUS",
            font=("Arial", 15, "bold"),
            bg="#17202A",
            fg="#F1C40F"
        ).pack(pady=15)
        self.slot_frame = tk.Frame(root, bg="#17202A")
        self.slot_frame.pack()
        self.slot_labels = []
        for i in range(TOTAL_SLOTS):
            label = tk.Label(
                self.slot_frame,
                text=f"Slot {i+1}\nAVAILABLE",
                width=13,
                height=3,
                bg="#27AE60",
                fg="white",
                font=("Arial", 10, "bold"),
                relief="raised",
                borderwidth=3
            )
            label.grid(
                row=i // 5,
                column=i % 5,
                padx=8,
                pady=8
            )
            self.slot_labels.append(label)
        self.update_status()
    def park_vehicle(self):
        vehicle = self.vehicle_entry.get().strip().upper()
        if not vehicle:
            messagebox.showwarning(
                "Warning",
                "Please enter vehicle number!"
            )
            return
        if vehicle in parking_slots:
            messagebox.showerror(
                "Error",
                "This vehicle is already parked!"
            )
            return
        if len(parking_slots) >= TOTAL_SLOTS:
            messagebox.showerror(
                "Parking Full",
                "Sorry! No parking slots available."
            )
            return
        # Find first available slot
        for slot in range(1, TOTAL_SLOTS + 1):
            if slot not in [
                data["slot"] for data in parking_slots.values()
            ]:
                parking_slots[vehicle] = {
                    "slot": slot,
                    "entry_time": datetime.now()
                }
                messagebox.showinfo(
                    "Success",
                    f"Vehicle parked successfully!\n"
                    f"Vehicle: {vehicle}\n"
                    f"Slot: {slot}"
                )
                self.vehicle_entry.delete(0, tk.END)
                self.update_status()
                return
    def remove_vehicle(self):
        vehicle = self.vehicle_entry.get().strip().upper()
        if vehicle not in parking_slots:
            messagebox.showerror(
                "Error",
                "Vehicle not found in parking!"
            )
            return
        data = parking_slots[vehicle]
        exit_time = datetime.now()
        entry_time = data["entry_time"]
        duration = (exit_time - entry_time).total_seconds() / 3600
        hours = max(1, int(duration) + (1 if duration % 1 else 0))
        fee = hours * PARKING_RATE
        vehicle_history.append({
            "vehicle": vehicle,
            "slot": data["slot"],
            "hours": hours,
            "fee": fee
        })
        del parking_slots[vehicle]
        messagebox.showinfo(
            "Parking Bill",
            f"Vehicle: {vehicle}\n"
            f"Parking Duration: {hours} hour(s)\n"
            f"Total Fee: Rs. {fee}"
        )
        self.vehicle_entry.delete(0, tk.END)
        self.update_status()
    def update_status(self):
        occupied = len(parking_slots)
        available = TOTAL_SLOTS - occupied
        self.status.config(
            text=f"Available Slots: {available} | "
                 f"Occupied Slots: {occupied}"
        )
        for label in self.slot_labels:
            label.config(
                text=label.cget("text").split("\n")[0] + "\nAVAILABLE",
                bg="#27AE60"
            )
        for vehicle, data in parking_slots.items():
            slot_index = data["slot"] - 1
            self.slot_labels[slot_index].config(
                text=f"Slot {data['slot']}\n{vehicle}",
                bg="#E74C3C"
            )
# Run application
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartParkingSystem(root)
    root.mainloop()
