import tkinter as tk
import random

dices = {
'D20': [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20],
'D12': [1,2,3,4,5,6,7,8,9,10,11,12],
'D10': [1,2,3,4,5,6,7,8,9,10],
'D8': [1,2,3,4,5,6,7,8],
'D6': [1,2,3,4,5,6],
'D4': [1,2,3,4]
}


def q():
    Dic.config(text=" | ".join(list(dices.keys())))

def Triple():
    calculate_result = 0
    pocket = []
    b = tex.get("1.0", "end-1c")
    if b == '':
        b = 'D4'
    elif b in dices:
        b = tex.get("1.0", "end-1c")
    else:
        result.config(text='Такого кубика нет')
        return
    r = dices[b]
    t = tex1.get("1.0", "end-1c")
    if t == '':
        t = 1
    else:
        t = int(tex1.get("1.0", "end-1c"))
    i = 0
    while i < t:   
        dice = random.choice(r)
        calculate_result += dice
        pocket.append(dice)
        i += 1
    cr.config(text='Сумма:' +str(calculate_result))
    result.config(text=pocket)



dis = tk.Tk()
dis.geometry('300x300')
dis.title('DND Кубики')
result = tk.Label(wraplength=150,height=10)
cr = tk.Label(width=10,height=1,text='Сумма: 0')
Dic = tk.Label(width=40,height=1)
Dice_Triple = tk.Button(text='Бросить кубик',command=Triple)
tex = tk.Text(width=10,height=1)
tex1 = tk.Text(width=10,height=1)
tips_1 = tk.Label(text='Введите кубик')
tips_2 = tk.Label(text='Сколько раз кинуть')
cr.place(x=180,y=260)
result.place(x=50,y=10)
Dic.place(x=20,y=180)
Dice_Triple.place(x=180,y=230)
tex.place(x=0,y=180)
tex1.place(x=0,y=230)
tips_1.place(x=0,y=150)
tips_2.place(x=0,y=200)

q()
dis.mainloop()
