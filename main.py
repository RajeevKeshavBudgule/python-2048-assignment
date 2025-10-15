import sys
import tkinter as tk
from gui import GameGUI

def main():
    size = 4
    if len(sys.argv) > 1:
        try:
            size = int(sys.argv[1])
            if size < 2 or size > 8:
                print('Board size should be between 2 and 8. Using default 4.')
                size = 4
        except:
            pass

    root = tk.Tk()
    app = GameGUI(root, size=size)
    app.mainloop()

if __name__ == '__main__':
    main()
