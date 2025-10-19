from tkinter import *
from tkinter import messagebox
import random
import os
import tempfile
import smtplib

######## Functionality ##########

def clear():
    bathsoapEntry.delete(0, END)
    facecreamEntry.delete(0, END)
    hairgelEntry.delete(0, END)
    hairsprayEntry.delete(0, END)
    bodylotionEntry.delete(0, END)
    facewashEntry.delete(0, END)
    
    daalEntry.delete(0, END)
    wheatEntry.delete(0, END)
    riceEntry.delete(0, END)
    foodoilEntry.delete(0, END)
    sugarEntry.delete(0, END)
    teaEntry.delete(0, END)
    
    pepsiEntry.delete(0, END)
    cocacolaEntry.delete(0, END)
    dewEntry.delete(0, END)
    spriteEntry.delete(0, END)
    mazaEntry.delete(0, END)
    frootiEntry.delete(0, END)
    
    
    
    bathsoapEntry.insert(0, 0)
    facecreamEntry.insert(0, 0)
    hairgelEntry.insert(0, 0)
    hairsprayEntry.insert(0, 0)
    bodylotionEntry.insert(0, 0)
    facewashEntry.insert(0, 0)
    
    daalEntry.insert(0, 0)
    wheatEntry.insert(0, 0)
    riceEntry.insert(0, 0)
    foodoilEntry.insert(0, 0)
    sugarEntry.insert(0, 0)
    teaEntry.insert(0, 0)
    
    pepsiEntry.insert(0, 0)
    cocacolaEntry.insert(0, 0)
    dewEntry.insert(0, 0)
    spriteEntry.insert(0, 0)
    mazaEntry.insert(0, 0)
    frootiEntry.insert(0, 0)
    
    cosmeticspriceEntry.delete(0, END)
    grocerypriceEntry.delete(0, END)
    drinkspriceEntry.delete(0, END)
    
    cosmeticstaxEntry.delete(0, END)
    grocerytaxEntry.delete(0, END)
    drinkstaxEntry.delete(0, END)
    
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    billnumberEntry.delete(0, END)
    
    textarea.delete(1.0, END)

def send_email():
    def send_gmail():
        try:  
            ob = smtplib.SMTP('smtp.gmail.com', 587)
            ob.starttls()
            ob.login(senderEntry.get(), passwordEntry.get())
            message = email_textarea.get(1.0, END)
            ob.sendmail(senderEntry.get(), recieverEntry.get(), message)
            ob.quit()
            messagebox.showinfo('Success', 'Bill is successfully sent', parent=root1)
            root1.destroy()
        except:
            messagebox.showerror('Error', 'Something went wrong, Please try again', parent=root1)
    if textarea.get(1.0, END) == '\n':
        messagebox.showerror("Error", "Bill is empty")
    else:
        root1 = Toplevel()
        root1.grab_set()
        root1.title('send_gmail')
        root1.config(bg='gray20')
        root1.resizable(0,0)
        
        
        senderFrame = LabelFrame(root1, text='SENDER', font=('arial',16,'bold'), bd = 6, bg='gray20', fg = "white")
        senderFrame.grid(row = 0, column = 0, padx=40, pady=20)
        
        ##### sender #######
        senderLabel = Label(senderFrame, text="Sender's Email", font=('arial',14,'bold'), fg='white',bg= 'gray20' )
        senderLabel.grid(row=0, column=0, padx=10, pady=8)
        
        senderEntry = Entry(senderFrame, font=('arial',14,'bold'), bd=2, width=23,relief=RIDGE)
        senderEntry.grid(row=0, column=1, padx=10, pady=8)
        
        ####### password ########
        passwordLabel = Label(senderFrame, text="Password", font=('arial',14,'bold'), fg='white',bg= 'gray20' )
        passwordLabel.grid(row=1, column=0, padx=10, pady=8)
        
        passwordEntry = Entry(senderFrame, font=('arial',14,'bold'), bd=2, width=23,relief=RIDGE, show='*')
        passwordEntry.grid(row=1, column=1, padx=10, pady=8)
        
        ######### Recipient ########
        recipientFrame = LabelFrame(root1, text='RECIPIENT', font=('arial',16,'bold'), bd = 6, bg='gray20', fg = "white")
        recipientFrame.grid(row = 1, column = 0, padx=40, pady=20)
        
        ######## receiver email ########
        receiverLabel = Label(recipientFrame, text="Email Address", font=('arial',14,'bold'), fg='white',bg= 'gray20' )
        receiverLabel.grid(row=0, column=0, padx=10, pady=8)
        
        recieverEntry = Entry(recipientFrame, font=('arial',14,'bold'), bd=2, width=23,relief=RIDGE)
        recieverEntry.grid(row=0, column=1, padx=10, pady=8)
        
        messageLabel = Label(recipientFrame, text="Message", font=('arial',14,'bold'), fg='white',bg= 'gray20' )
        messageLabel.grid(row=1, column=0, padx=10, pady=8)
        
        email_textarea = Text(recipientFrame, font=('arial',14,'bold'),bd=2, relief=SUNKEN, width = 42, height=11)
        email_textarea.grid(row=2,column=0, columnspan=2)
        email_textarea.delete(1.0, END)
        email_textarea.insert(END, textarea.get(1.0, END).replace('=','').replace('-','').replace('\t\t\t','\t\t'))
        
        sendButton = Button(root1, text='SEND', font=('arial',16,'bold'), width = 15, command=send_gmail)
        sendButton.grid(row=2, column=0, pady=20)
    
    
    
        root1.mainloop()
    

def print_bill():
    if textarea.get(1.0, END)== '\n':
        messagebox.showerror("Error", "Bill is empty")
    else:
        temp_file = tempfile.mktemp(".txt")  # ✅ renamed variable
        with open(temp_file, "w") as f:
            f.write(textarea.get(1.0, END))
        os.startfile(temp_file, "print")

def search_bill():
    for i in os.listdir('bills/'):
        if i.split('.')[0].strip() == billnumberEntry.get().strip():
            f = open(f'bills/{i}', 'r')
            textarea.delete(1.0, END)
            for data in f:
                textarea.insert(END, data)
            f.close()
            break
            
    else:
        messagebox.showerror("Error", "Invalid Bill Number")

if not os.path.exists('bills'):
    os.mkdir('bills')

def save_bill():
    global billnumber
    result = messagebox.askyesno("Confirm", "Do you want to save the bill?")
    if result:
        bill_content = textarea.get(1.0, END)
        file = open(f'bills/{billnumber}.txt', 'w')
        file.write(bill_content)
        file.close()
        messagebox.showinfo("Success", f"Bill Number {billnumber} is saved successfully")
        billnumber = random.randint(500, 1000)
        
billnumber = random.randint(500, 1000)

def bill_area():
    if nameEntry.get() == "" or phoneEntry.get() == "":
        messagebox.showerror("Error", "Customer details are required")
    elif cosmeticspriceEntry.get() == "" and grocerypriceEntry.get() == "" and drinkspriceEntry.get() == "":
        messagebox.showerror("Error", "No products are selected")
    elif cosmeticspriceEntry.get() == "0 Rs" and grocerypriceEntry.get() == "0 Rs" and drinkspriceEntry.get() == "0 Rs":
        messagebox.showerror("Error", "No products are selected")
    else:
        textarea.delete(1.0, END)
        
        textarea.insert(END, "\t\t** Welcome Customer **\n")
        textarea.insert(END, f"\nBill Number : {billnumber}\n")
        textarea.insert(END, f"\nCustomer Name : {nameEntry.get()}\n")
        textarea.insert(END, f"\nPhone Number : {phoneEntry.get()}\n")
        textarea.insert(END, "\n=======================================================")    
        textarea.insert(END, "Products\t\t\tQuantity\t\t\tPrice")
        textarea.insert(END, "\n=======================================================")
        
        
        ####### cosmetics entry #######
        if bathsoapEntry.get() != "0":
            textarea.insert(END, f"\nBath Soap\t\t\t{bathsoapEntry.get()}\t\t\t{soapprice} Rs")
        if facecreamEntry.get() != "0":
            textarea.insert(END, f"\nFace Cream\t\t\t{facecreamEntry.get()}\t\t\t{creamprice} Rs")
        if facewashEntry.get() != "0":
            textarea.insert(END, f"\nFace Wash\t\t\t{facewashEntry.get()}\t\t\t{washprice} Rs")
        if hairsprayEntry.get() != "0":
            textarea.insert(END, f"\nHair Spray\t\t\t{hairsprayEntry.get()}\t\t\t{sprayprice} Rs")
        if hairgelEntry.get() != "0":
            textarea.insert(END, f"\nHair Gel\t\t\t{hairgelEntry.get()}\t\t\t{gelprice} Rs")
        if bodylotionEntry.get() != "0":
            textarea.insert(END, f"\nBody Lotion\t\t\t{bodylotionEntry.get()}\t\t\t{lotionprice} Rs")
        
        ####### grocery entry #######
        if riceEntry.get() != "0":
            textarea.insert(END, f"\nRice\t\t\t{riceEntry.get()}\t\t\t{riceprice} Rs")
        if foodoilEntry.get() != "0":
            textarea.insert(END, f"\nOil\t\t\t{foodoilEntry.get()}\t\t\t{oilprice} Rs")
        if daalEntry.get() != "0":
            textarea.insert(END, f"\nDaal\t\t\t{daalEntry.get()}\t\t\t{daalprice} Rs")
        if wheatEntry.get() != "0":
            textarea.insert(END, f"\nWheat\t\t\t{wheatEntry.get()}\t\t\t{wheatprice} Rs")
        if sugarEntry.get() != "0":
            textarea.insert(END, f"\nSugar\t\t\t{sugarEntry.get()}\t\t\t{sugarprice} Rs")
        if teaEntry.get() != "0":
            textarea.insert(END, f"\nTea\t\t\t{teaEntry.get()}\t\t\t{teaprice} Rs")
        
        ######## cold drinks entry #########
        if mazaEntry.get() != "0":
            textarea.insert(END, f"\nMaza\t\t\t{mazaEntry.get()}\t\t\t{mazaprice} Rs")  
        if pepsiEntry.get() != "0":
            textarea.insert(END, f"\nPepsi\t\t\t{pepsiEntry.get()}\t\t\t{pepsiprice} Rs")
        if spriteEntry.get() != "0":
            textarea.insert(END, f"\nSprite\t\t\t{spriteEntry.get()}\t\t\t{spriteprice} Rs")   
        if dewEntry.get() != "0":
            textarea.insert(END, f"\nDew\t\t\t{dewEntry.get()}\t\t\t{dewprice} Rs")
        if frootiEntry.get() != "0":
            textarea.insert(END, f"\nFrooti\t\t\t{frootiEntry.get()}\t\t\t{frootiprice} Rs")
        if cocacolaEntry.get() != "0":
            textarea.insert(END, f"\nCoco Cola\t\t\t{cocacolaEntry.get()}\t\t\t{cocacolaprice} Rs")
        
        textarea.insert(END, "\n-------------------------------------------------------")
        
        if cosmeticstaxEntry.get() != "0.0 Rs":
            textarea.insert(END, f"\nCosmetics Tax\t\t\t\t{cosmeticstaxEntry.get()}")
        if grocerytaxEntry.get() != "0.0 Rs":
            textarea.insert(END, f"\nGrocery Tax\t\t\t\t{grocerytaxEntry.get()}")
        if drinkstaxEntry.get() != "0.0 Rs":
            textarea.insert(END, f"\nCold Drinks Tax\t\t\t\t{drinkstaxEntry.get()}")
        textarea.insert(END, f'\n\nTotal Bill \t\t\t\t {totalbill} Rs')
        
        textarea.insert(END, "\n--------------------------------------------------------")
        
        save_bill()
        
        





def total():
    global soapprice, creamprice, washprice, sprayprice, gelprice, lotionprice
    global riceprice, oilprice, daalprice, wheatprice, sugarprice, teaprice
    global mazaprice, pepsiprice, spriteprice, dewprice, frootiprice, cocacolaprice
    global totalbill
    # Cosmetics Price Calculation
    soapprice = int(bathsoapEntry.get()) * 20
    creamprice = int(facecreamEntry.get()) * 50
    washprice = int(facewashEntry.get()) * 100
    sprayprice = int(hairsprayEntry.get()) * 150
    gelprice = int(hairgelEntry.get()) * 80
    lotionprice = int(bodylotionEntry.get()) * 60
    
    totalcosmeticsprice = soapprice + creamprice + washprice + sprayprice + gelprice + lotionprice
    cosmeticspriceEntry.delete(0, END)
    cosmeticspriceEntry.insert(0, f'{totalcosmeticsprice} Rs')
    cosmeticstax = totalcosmeticsprice * 0.12
    cosmeticstaxEntry.delete(0, END)
    cosmeticstaxEntry.insert(0, f'{str(cosmeticstax)} Rs')
    
    # Grocery Price Calculation
    riceprice = int(riceEntry.get()) * 30
    oilprice = int(foodoilEntry.get()) * 120
    daalprice = int(daalEntry.get()) * 100 
    wheatprice = int(wheatEntry.get()) * 80
    sugarprice = int(sugarEntry.get()) * 50
    teaprice = int(teaEntry.get()) * 140
    
    totalgroceryprice = riceprice + oilprice + daalprice + wheatprice + sugarprice + teaprice
    grocerypriceEntry.delete(0, END)
    grocerypriceEntry.insert(0,f'{totalgroceryprice} Rs')
    grocerytax = totalgroceryprice * 0.05
    grocerytaxEntry.delete(0, END)
    grocerytaxEntry.insert(0, f'{str(grocerytax)} Rs')
    
    
    # Cold Drinks Price Calculation
    mazaprice = int(mazaEntry.get()) * 50
    pepsiprice = int(pepsiEntry.get()) * 20
    spriteprice = int(spriteEntry.get()) * 45
    dewprice = int(dewEntry.get()) * 30
    frootiprice = int(frootiEntry.get()) * 20
    cocacolaprice = int(cocacolaEntry.get()) * 90
    
    totaldrinksprice = mazaprice + pepsiprice + spriteprice + dewprice + frootiprice + cocacolaprice
    drinkspriceEntry.delete(0, END)
    drinkspriceEntry.insert(0, f'{totaldrinksprice} Rs')
    drinkstax = totaldrinksprice * 0.08
    drinkstaxEntry.delete(0, END)
    drinkstaxEntry.insert(0, f'{str(drinkstax)} Rs')
    
    totalbill = totalcosmeticsprice + totalgroceryprice + totaldrinksprice + cosmeticstax + grocerytax + drinkstax
    


######## GUI ##########

root = Tk()
root.geometry("1270x685")
root.title("Billing System")
root.iconbitmap(r"D:\Billing System\icon.ico")
headLabel = Label(root, text="Retail Billing System", font=("times new roman", 30, "bold"), bg="gray20", fg="gold", bd=12, relief=GROOVE)
headLabel.pack(fill="x")
root.resizable(0, 0)


customer_details_frame = LabelFrame(root, text="Customer Details", font=("times new roman", 15, "bold"), fg="gold", bg="gray20", bd=8, relief=GROOVE)
customer_details_frame.pack(fill="x")


######## Name ########
nameLabel = Label(customer_details_frame, text="Name", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
nameLabel.grid(row=0, column=0, padx=20)

nameEntry = Entry(customer_details_frame, width=18, font="arial 15", bd=7)
nameEntry.grid(row=0, column=1, padx=8)

######## Phone Number ########
phoneLabel = Label(customer_details_frame, text="Phone Number", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
phoneLabel.grid(row=0, column=2, padx=20, pady=2)

phoneEntry = Entry(customer_details_frame, width=18, font="arial 15", bd=7)
phoneEntry.grid(row=0, column=3, padx=8)


########## Bill Number ##########
billLabel = Label(customer_details_frame, text="Bill Number", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
billLabel.grid(row=0, column=4, padx=20, pady=2)

billnumberEntry = Entry(customer_details_frame, width=18, font="arial 15", bd=7)
billnumberEntry.grid(row=0, column=5, padx=8)

########## Search Button ##########
searchButton = Button(customer_details_frame, text="SEARCH", width=10, bd=7, font="arial 12 bold", command=search_bill)
searchButton.grid(row=0, column=6, padx=20, pady=8)


######## Product Frame ########
productsFrame = Frame(root)
productsFrame.pack()

cosmeticsFrame = LabelFrame(productsFrame, text="Cosmetics", font=("times new roman", 15, "bold"), fg="gold", bg="gray20", bd=8, relief=GROOVE)
cosmeticsFrame.grid(row=0, column=0)

########## Bath Soap ##########
bathsoapLabel = Label(cosmeticsFrame, text="Bath Soap", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
bathsoapLabel.grid(row=0, column=0, padx=10, pady=9, sticky="w")

bathsoapEntry = Entry(cosmeticsFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
bathsoapEntry.grid(row=0, column=1, padx=10, pady=9)
bathsoapEntry.insert(0, 0)

########### Face Cream ##########
facecreamLabel = Label(cosmeticsFrame, text="Face Cream", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
facecreamLabel.grid(row=1, column=0, padx=10, pady=9, sticky="w")

facecreamEntry = Entry(cosmeticsFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
facecreamEntry.grid(row=1, column=1, padx=10, pady=9)
facecreamEntry.insert(0, 0)

########### Face Wash ##########
facewashLabel = Label(cosmeticsFrame, text="Face Wash", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
facewashLabel.grid(row=2, column=0, padx=10, pady=9, sticky="w")

facewashEntry = Entry(cosmeticsFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
facewashEntry.grid(row=2, column=1, padx=10, pady=9)
facewashEntry.insert(0, 0)

########### Hair Spray ##########
hairsprayLabel = Label(cosmeticsFrame, text="Hair Spray", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
hairsprayLabel.grid(row=3, column=0, padx=10, pady=9, sticky="w")

hairsprayEntry = Entry(cosmeticsFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
hairsprayEntry.grid(row=3, column=1, padx=10, pady=9)
hairsprayEntry.insert(0, 0)

########### Hair Gel ##########
hairgelLabel = Label(cosmeticsFrame, text="Hair Gel", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
hairgelLabel.grid(row=4, column=0, padx=10, pady=9, sticky="w")

hairgelEntry = Entry(cosmeticsFrame, width=10, font=("times new roman", 15, "bold"), bd=5)  
hairgelEntry.grid(row=4, column=1, padx=10, pady=9)
hairgelEntry.insert(0, 0)

############ Body Lotion ##########
bodylotionLabel = Label(cosmeticsFrame, text="Body Lotion", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
bodylotionLabel.grid(row=5, column=0, padx=10, pady= 9, sticky="w")

bodylotionEntry = Entry(cosmeticsFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
bodylotionEntry.grid(row=5, column=1, padx=10, pady=9)
bodylotionEntry.insert(0, 0)

########## Grocery Frame ########
groceryFrame = LabelFrame(productsFrame, text="Grocery", font=("times new roman", 15, "bold"), fg="gold", bg="gray20", bd=8, relief=GROOVE)
groceryFrame.grid(row=0, column=1, padx=10, pady=5)

######### Rice ##########
riceLabel = Label(groceryFrame, text="Rice", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
riceLabel.grid(row=0, column=0, padx=10, pady=9, sticky="w")

riceEntry = Entry(groceryFrame, width=10, font=("times new roman", 15, "bold"), bd=5)   
riceEntry.grid(row=0, column=1, padx=10, pady=9)
riceEntry.insert(0, 0)

########## Food Oil ##########
foodoilLabel = Label(groceryFrame, text="Oil", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
foodoilLabel.grid(row=1, column=0, padx=10, pady=9, sticky="w")

foodoilEntry = Entry(groceryFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
foodoilEntry.grid(row=1, column=1, padx=10, pady=9)
foodoilEntry.insert(0, 0)

########### Daal ##########
daalLabel = Label(groceryFrame, text="Daal", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
daalLabel.grid(row=2, column=0, padx=10, pady=9, sticky="w")

daalEntry = Entry(groceryFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
daalEntry.grid(row=2, column=1, padx=10, pady=9)
daalEntry.insert(0, 0)

########### Wheat ##########
wheatLabel = Label(groceryFrame, text="Wheat", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
wheatLabel.grid(row=3, column=0, padx=10, pady=9, sticky="w")

wheatEntry = Entry(groceryFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
wheatEntry.grid(row=3, column=1, padx=10, pady=9)
wheatEntry.insert(0, 0)

########### Sugar ##########
sugarLabel = Label(groceryFrame, text="Sugar", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
sugarLabel.grid(row=4, column=0, padx=10, pady=9, sticky="w")

sugarEntry = Entry(groceryFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
sugarEntry.grid(row=4, column=1, padx=10, pady=9)
sugarEntry.insert(0, 0)

############ Tea ##########
teaLabel = Label(groceryFrame, text="Tea", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
teaLabel.grid(row=5, column=0, padx=10, pady=9, sticky="w")

teaEntry = Entry(groceryFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
teaEntry.grid(row=5, column=1, padx=10, pady=9)
teaEntry.insert(0, 0)

############ Cold Drinks ##########
drinksFrame = LabelFrame(productsFrame, text="Cold Drinks", font=("times new roman", 15, "bold"), fg="gold", bg="gray20", bd=8, relief=GROOVE)
drinksFrame.grid(row=0, column=2)

########### Maza ##########
mazaLabel = Label(drinksFrame, text="Maza", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
mazaLabel.grid(row=0, column=0, padx=10, pady=9, sticky="w")

mazaEntry = Entry(drinksFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
mazaEntry.grid(row=0, column=1, padx=10, pady=9)
mazaEntry.insert(0, 0)

############# Pepsi ##########
pepsiLabel = Label(drinksFrame, text="Pepsi", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
pepsiLabel.grid(row=1, column=0, padx=10, pady=9, sticky="w")

pepsiEntry = Entry(drinksFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
pepsiEntry.grid(row=1, column=1, padx=10, pady=9)
pepsiEntry.insert(0, 0)


############# Sprite ##########
spriteLabel = Label(drinksFrame, text="Sprite", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
spriteLabel.grid(row=5, column=0, padx=10, pady=9, sticky="w")

spriteEntry = Entry(drinksFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
spriteEntry.grid(row=5, column=1, padx=10, pady=9)
spriteEntry.insert(0, 0)

############# Dew ##########
dewLabel = Label(drinksFrame, text="Dew", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
dewLabel.grid(row=2, column=0, padx=10, pady=9, sticky="w")

dewEntry = Entry(drinksFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
dewEntry.grid(row=2, column=1, padx=10, pady=9)
dewEntry.insert(0, 0)

############# Frooti ##########
frootiLabel = Label(drinksFrame, text="Frooti", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
frootiLabel.grid(row=3, column=0, padx=10, pady=9, sticky="w")

frootiEntry = Entry(drinksFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
frootiEntry.grid(row=3, column=1, padx=10, pady=9)
frootiEntry.insert(0, 0)

############# Coco cola ##########
cocacolaLabel = Label(drinksFrame, text="Coco Cola", font=("times new roman", 15, "bold"), bg="gray20", fg="white")
cocacolaLabel.grid(row=4, column=0, padx=10, pady=9, sticky="w")

cocacolaEntry = Entry(drinksFrame, width=10, font=("times new roman", 15, "bold"), bd=5)
cocacolaEntry.grid(row=4, column=1, padx=10, pady=9)
cocacolaEntry.insert(0, 0)

############# Bill Area ##########
billAreaFrame = Frame(productsFrame, bd=8, relief=GROOVE)
billAreaFrame.grid(row=0, column=3, padx=10)

billareaLabel = Label(billAreaFrame, text="Bill Area", font=("times new roman", 15, "bold"), bd =7, relief=GROOVE)
billareaLabel.pack(fill="x")

scrollbar = Scrollbar(billAreaFrame, orient=VERTICAL)
scrollbar.pack(side=RIGHT, fill=Y)
textarea = Text(billAreaFrame, width=55, height=18, yscrollcommand=scrollbar.set)
textarea.pack()
scrollbar.config(command=textarea.yview)

############# Bill Menu ##########
billmenuFrame = LabelFrame(root, text="Bill Menu", font=("times new roman", 15, "bold"), fg="gold", bg="gray20", bd=8, relief=GROOVE)
billmenuFrame.pack()

############# Cosmetics Price ##########
cosmeticspriceLabel = Label(billmenuFrame, text="Cosmetics Price", font=("times new roman", 14, "bold"), bg="gray20", fg="white") 
cosmeticspriceLabel.grid(row=0, column=0, padx=10, pady=6, sticky="w")

cosmeticspriceEntry = Entry(billmenuFrame, width=10, font=("times new roman", 14, "bold"), bd=5)
cosmeticspriceEntry.grid(row=0, column=1, padx=10, pady=6)


############## Grocery Price ##########
grocerypriceLabel = Label(billmenuFrame, text="Grocery Price", font=("times new roman", 14, "bold"), bg="gray20", fg="white")
grocerypriceLabel.grid(row=1, column=0, padx=10, pady=6, sticky="w")

grocerypriceEntry = Entry(billmenuFrame, width=10, font=("times new roman", 14, "bold"), bd=5)
grocerypriceEntry.grid(row=1, column=1, padx=10, pady=6)

############## Drinks Price ##########
drinkspriceLabel = Label(billmenuFrame, text=" Cold Drink Price", font=("times new roman", 14, "bold"), bg="gray20", fg="white")
drinkspriceLabel.grid(row=2, column=0, padx=10, pady=6, sticky="w")

drinkspriceEntry = Entry(billmenuFrame, width=10, font=("times new roman", 14, "bold"), bd=5)
drinkspriceEntry.grid(row=2, column=1, padx=10, pady=6)

############## Cosmetics Tax ##########
cosmeticstaxLabel = Label(billmenuFrame, text="Cosmetics Tax", font=("times new roman", 14, "bold"), bg="gray20", fg="white")
cosmeticstaxLabel.grid(row=0, column=2, padx=10, pady=6, sticky="w")

cosmeticstaxEntry = Entry(billmenuFrame, width=10, font=("times new roman", 14, "bold"), bd=5)
cosmeticstaxEntry.grid(row=0, column=3, padx=10, pady=6)

############## Grocery Tax ##########
grocerytaxLabel = Label(billmenuFrame, text="Grocery Tax", font=("times new roman", 14, "bold"), bg="gray20", fg="white")
grocerytaxLabel.grid(row=1, column=2, padx=10, pady=6, sticky="w")

grocerytaxEntry = Entry(billmenuFrame, width=10, font=("times new roman", 14, "bold"), bd=5)
grocerytaxEntry.grid(row=1, column=3, padx=10, pady=6)

############## Drinks Tax ##########
drinkstaxLabel = Label(billmenuFrame, text="Cold Drink Tax", font=("times new roman", 14, "bold"), bg="gray20", fg="white")
drinkstaxLabel.grid(row=2, column=2, padx=10, pady=6, sticky="w")

drinkstaxEntry = Entry(billmenuFrame, width=10, font=("times new roman", 14, "bold"), bd=5)
drinkstaxEntry.grid(row=2, column=3, padx=10, pady=6)


############## Button Frame ##########
buttonFrame = Frame(billmenuFrame, bd=8, relief=GROOVE)
buttonFrame.grid(row=0, column=4, rowspan=3)

totalButton = Button(buttonFrame, text="Total", font="arial 16 bold", bg="gray20", fg="white", bd=5, width=8, pady=10, command=total)
totalButton.grid(row=0, column=0, pady=20, padx=5)

billButton = Button(buttonFrame, text="Bill", font="arial 16 bold", bg="gray20", fg="white", bd=5, width=8, pady=10, command = bill_area)
billButton.grid(row=0, column=1, pady=20, padx=5)

emailButton = Button(buttonFrame, text="Email", font="arial 16 bold", bg="gray20", fg="white", bd=5, width=8, pady=10, command=send_email)
emailButton.grid(row=0, column=2, pady=20, padx=5)

printButton = Button(buttonFrame, text="Print", font="arial 16 bold", bg="gray20", fg="white", bd=5, width=8, pady=10, command = print_bill)
printButton.grid(row=0, column=3, pady=20, padx=5)

clearButton = Button(buttonFrame, text="Clear", font="arial 16 bold", bg="gray20", fg="white", bd=5, width=8, pady=10, command=clear)
clearButton.grid(row=0, column=4, pady=20, padx=5)





root.mainloop()