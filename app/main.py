import tkinter as tk
from tkinter import messagebox
from optimizer import assign_operators
from utils import save_to_excel


def on_submit():
    try:
        n = int(entry_machines.get())
        k = int(entry_operators.get())
        max_block = int(entry_max_block.get())
        cycle_times = list(map(int, entry_times.get().split(',')))

        if len(cycle_times) != n:
            raise ValueError("Cycle times must match number of machines.")

        assignment, max_time = assign_operators(cycle_times, k, max_block)

        save_to_excel(n, cycle_times, assignment, max_time)

        messagebox.showinfo("Success", "Optimization complete! Check output folder.")

    except Exception as e:
        messagebox.showerror("Error", str(e))


root = tk.Tk()
root.title("Manpower Optimization")

tk.Label(root, text="Number of Machines").pack()
entry_machines = tk.Entry(root)
entry_machines.pack()

tk.Label(root, text="Number of Operators").pack()
entry_operators = tk.Entry(root)
entry_operators.pack()

tk.Label(root, text="Max Machines per Operator").pack()
entry_max_block = tk.Entry(root)
entry_max_block.pack()

tk.Label(root, text="Cycle Times (comma-separated)").pack()
entry_times = tk.Entry(root)
entry_times.pack()

tk.Button(root, text="Optimize", command=on_submit).pack()

root.mainloop()
