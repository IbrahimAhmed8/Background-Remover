from tkinter import *
from tkinter import filedialog
from rembg import remove
import cv2

scr = Tk()
scr.geometry("300x200")
scr.resizable(0, 0)
scr.title("RemoverBackGround")

def choosephoto():
    global file
    file = filedialog.askopenfilename()  # يرجع المسار النصي

def removebg():
    input_path = file
    output_path = "download1.png"

    img = cv2.imread(input_path)
    output = remove(img)

    cv2.imwrite(output_path, output)
    cv2.imshow("Result", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

lp1 = Label(scr, text="Please choose a pic", font="100", fg="black")
lp1.pack(side=TOP)

bt1 = Button(scr, text="Choose picture", font="60", fg="red", bg="black", command=choosephoto)
bt1.pack()

bt2 = Button(scr, text="Remove BackGround", font="70", fg="blue", bg="yellow", command=removebg)
bt2.place(x=73, y=110)

scr.mainloop()
