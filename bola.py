import tkinter as tk

root = tk.Tk()
root.title("Animasi Bola")
root.geometry("600x400")

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack()

bola = canvas.create_oval(50, 170, 100, 220, fill="blue")

dx = 3

def gerak():
    global dx
    
    canvas.move(bola, dx, 0)
    
    pos = canvas.coords(bola)
    
    if pos[2] >= 600 or pos[0] <= 0:
        dx= -dx
        
    root.after(10, gerak)
    
gerak()

root.mainloop()