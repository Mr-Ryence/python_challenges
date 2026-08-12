import math
Name=input("Enter you name  : ")
id=int(input("Enter your ID : "))
newid=id
unit=float(input("Enter the number of unit consumed : "))
count=0
m_charge=100
if(id<=0):
    print(f"Error: Please enter only positive number.")
else: 
    while(id>0):
        count=count+1
        id=id//10
    if(count==5):
        if(unit<0):
            print(f"Error: please enter only positive number.")
        elif(unit==0):
            price=0
            total=price+m_charge
            print(f"Consumer Name : {Name}")
            print(f"Consumer Id number : {newid}")
            print(f"Electricity bill = {price}")
            print(f"Meter charge = {m_charge}")
            print(f"Net Paybill = {total}")
        elif(unit>0 and unit<=100):
            price=(unit*1.50)
            e_duty=(5/100)*price
            gst=(18/100)*price
            total=price+e_duty+gst+m_charge
            print(f"Consumer Name : {Name}")
            print(f"Consumer Id number : {newid}")
            print(f"Electricity bill = {price}")
            print(f"Electricity duty charge = {e_duty:.2f}")
            print(f"GST = {gst:.2f}")
            print(f"Meter charge = {m_charge}")
            print(f"Net Paybill = {total}")
        elif(unit>100 and unit<=200):
            price=((unit-100)*2.50)+150
            e_duty=(5/100)*price
            gst=(18/100)*price
            total=price+e_duty+gst+m_charge
            print(f"Consumer Name : {Name}")
            print(f"Consumer Id number : {newid}")
            print(f"Electricity bill = {price}")
            print(f"Electricity duty charge = {e_duty:.2f}")
            print(f"GST = {gst:.2f}")
            print(f"Meter charge = {m_charge}")
            print(f"Net Paybill = {total}")
        elif(unit>200 and unit<=500):
            price=((unit-200)*4)+400
            e_duty=(5/100)*price
            gst=(18/100)*price
            total=price+e_duty+gst+m_charge
            print(f"Consumer Name : {Name}")
            print(f"Consumer Id number : {newid}")
            print(f"Electricity bill = {price}")
            print(f"Electricity duty charge = {e_duty:.2f}")
            print(f"GST = {gst:.2f}")
            print(f"Meter charge = {m_charge}")
            print(f"Net Paybill = {total}")
        elif(unit>500):
            price=((unit-500)*6)+1600
            e_duty=(5/100)*price
            gst=(18/100)*price
            total=price+e_duty+gst+m_charge
            print(f"Consumer Name : {Name}")
            print(f"Consumer Id number : {newid}")
            print(f"Electricity bill = {price}")
            print(f"Electricity duty charge = {e_duty:.2f}")
            print(f"GST = {gst:.2f}")
            print(f"Meter charge = {m_charge}")
            print(f"Net Paybill = {total}")
    else: 
        print(f"Error : please enter only five digit id number.")