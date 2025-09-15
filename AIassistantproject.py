from tkinter import *
from PIL import Image,ImageTk
import speechtotext
import action

root=Tk()
root.title("AI Assistant")
root.geometry("620x675")
root.resizable(False,False)
root.config(bg="#6F8FAF")

#ask fun

def ask():
    user_val=speechtotext.speech_to_text()
    bot_val=action.Action(user_val)
    text.insert(END,'User--->'+user_val+"\n")
    if bot_val != None:
        text.insert(END,"BOT <---"+str(bot_val)+"\n")
    if bot_val =="ok sir":
        root.destroy()



def send():
    send= entry.get()
    bot=action.Action(send)
    text.insert(END, 'User--->' + send + "\n")
    if bot != None:
        text.insert(END,"BOT <---"+str(bot)+"\n")
    if bot =="ok sir":
        root.destroy()


def del_text():
    text.delete('1.0',"end")

#frame

frame=LabelFrame(root,padx=100,pady=7,borderwidth=3,relief="raised")
frame.config(bg="#6F8FAF")
frame.grid(row=0,column=1,padx=55,pady=10)

#texe Label

text_label=Label(frame,text="AI Assistant",font=("comic Sans ms",14,"bold"),bg="#356696")
text_label.grid(row=0,column=0,padx=20,pady=10)


#image

image=ImageTk.PhotoImage(Image.open("assisnew.png"))
image_label= Label(frame, image=image)
image_label.grid(row=1,column=0,pady=5)

# ADDING A TEXT widget

text=Text(root,font=('courier 10 bold'),bg="#356696")
text.grid(row=2,column=0)
text.place(x=125,y=425,width=375,height=100 )

entry=Entry(root,justify=CENTER)
entry.place(x=135,y=550,width=350,height=30)

#button 1

Button1=Button(root,text="ASK",bg="#356696",pady=16,padx=40,borderwidth=3,relief=SOLID,command=ask)
Button1.place(x=70,y=600)

#button 2
Button2=Button(root,text="Send ",bg="#356696",pady=16,padx=40,borderwidth=3,relief=SOLID,command=send)
Button2.place(x=400,y=600)

#button 3
Button3=Button(root,text="Delete",bg="#356696",pady=16,padx=40,borderwidth=3,relief=SOLID,command=del_text)
Button3.place(x=225,y=600)



root.mainloop()

