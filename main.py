import tkinter as tk
from ui import StarConfigUI


def main():
    root = tk.Tk()
    StarConfigUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()