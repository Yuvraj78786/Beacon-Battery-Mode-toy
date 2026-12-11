import tkinter as tk
from tkinter import ttk

class BeaconToy:
    def __init__(self,root):
        self.root=root;root.title("Beacon Battery Mode Toy");root.geometry("700x560");root.minsize(600,480)
        ttk.Label(root,text="Beacon Battery Mode Toy",font=("Segoe UI",18,"bold")).pack(pady=(14,3))
        ttk.Label(root,text="Compare the illustrative battery use of standby and alert beacon modes.").pack()
        self.mode=tk.StringVar(value="Standby");self.level=100
        controls=ttk.Frame(root,padding=14);controls.pack()
        ttk.Radiobutton(controls,text="Standby mode",value="Standby",variable=self.mode,command=self.update).pack(side="left",padx=8)
        ttk.Radiobutton(controls,text="Alert mode",value="Alert",variable=self.mode,command=self.update).pack(side="left",padx=8)
        ttk.Button(controls,text="Reset battery",command=self.reset).pack(side="left",padx=12)
        self.canvas=tk.Canvas(root,bg="#eef3ef",highlightthickness=1,highlightbackground="#cbd5ce")
        self.canvas.pack(fill="both",expand=True,padx=16,pady=10)
        self.info=ttk.Label(root,text="",font=("Segoe UI",11,"bold"));self.info.pack(pady=(0,14))
        self.update()

    def update(self):
        self.canvas.delete("all");w=max(self.canvas.winfo_width(),400);h=max(self.canvas.winfo_height(),260)
        mode=self.mode.get()
        # Mode selection updates a simple illustrative drain rate, not a real battery model.
        rate=1 if mode=="Standby" else 8
        remaining=max(0,100-rate*3)
        self.level=remaining
        self.canvas.create_oval(w*.43,h*.10,w*.57,h*.34,fill="#f3ca5d" if mode=="Alert" else "#c6d5cb",outline="#6b7d70",width=3)
        self.canvas.create_rectangle(w*.48,h*.34,w*.52,h*.75,fill="#52695b",outline="#34483b",width=2)
        if mode=="Alert":
            for a in (-1,1):
                self.canvas.create_line(w*.50,h*.20,w*(.50+a*.20),h*.08,fill="#e0a23b",width=4)
                self.canvas.create_line(w*.50,h*.22,w*(.50+a*.28),h*.22,fill="#e0a23b",width=4)
        self.canvas.create_text(w*.5,h*.82,text=f"{mode.upper()} MODE",font=("Segoe UI",14,"bold"),fill="#34483b")
        x1,y1,x2,y2=w*.25,h*.90,w*.75,h*.96
        self.canvas.create_rectangle(x1,y1,x2,y2,outline="#52695b",width=2)
        self.canvas.create_rectangle(x1,y1,x1+(x2-x1)*remaining/100,y2,fill="#4c9a70" if remaining>30 else "#c85b4b",outline="")
        self.info.config(text=f"Illustrative remaining battery: {remaining}%  •  Estimated mode drain: {rate} units / interval")

    def reset(self):
        self.mode.set("Standby");self.update()

if __name__=="__main__":
    root=tk.Tk();BeaconToy(root);root.mainloop()
