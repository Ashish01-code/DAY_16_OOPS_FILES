#!/usr/bin/env python
# coding: utf-8

# In[9]:


#CONTACT_BOOK_INFO_WITH_OOPS_AND_FILES
class ContactBook:
    def __init__(self,filename):
        self.filename=filename
        self.contact={}
    def add(self):
        name=input("ENTER NAME: ")
        phone=input("ENTER PHONE NUMBER: ")
        self.contact[name]=phone
        self.save(name,phone)
    def save(self,name,phone):
        with open(self.filename,"a") as f:
            f.write(f"{name},{phone}\n")
        print("CONTACT SAVED SUCCESSFULLY")
    def view(self):
        print("\n----CONTACT LIST-----")
        try:
            with open(self.filename,"r") as f:
                for line in f:
                    name,phone=line.strip().split(",")
                    print(f"NAME: {name}| Phone: {phone}")
        except FileNotFoundError:
            print("NO CONTACTS FOUND")
    def search(self):
        Sname=input("ENTER NAME TO SEARCH")
        found=False
        try:
            with open(self.filename,"r") as f:
                for line in f:
                    name,phone=line.strip().split(",")
                    if name==Sname:
                        print(f"FOUND  NAME : {name},Phone: {phone}")
                        found=True
                        break
        except FileNotFoundError:
            print("FILES NOT FOUND")
        if not found:
            print("CONTACT NOT FOUND")
c1=ContactBook(r"E:\TEST\TEXT.txt")
while True:
    print("\n--- CONTACT BOOK MENU ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Please enter a number.")
        continue
    if choice == 1:
        c1.add()
    elif choice == 2:
        c1.view()
    elif choice == 3:
        c1.search()
    elif choice == 4:
        print("Exiting Contact Book...")
        break
    else:
        print("Invalid choice.")    


# In[ ]:





# In[ ]:




