from cryptography.fernet import Fernet

class PasswordManager:
    def __init__(self):
        self.password_dict={}
        self.key=None
        self.password_file=None

class PasswordManager:
    def __init__(self):
        self.password_dict={}
        self.key=None
        self.password_file=None

    def create_key(self,path):
        self.key = Fernet.generate_key()
        with open(path,"wb") as f:
            f.write(self.key)

    def load_key(self,path):
        with open(path,"rb") as f:
            self.key = f.read()

    def create_password_file(self,path,initial_values=None):
        self.password_file = path
        with open(path,"w") as f:
            pass
        if initial_values is not None:
            for site,password in initial_values.items():
                self.add_password(site,password)

    def load_password_file(self,path):
        self.password_file = path
        with open (path,"r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                site,encrypted = line.split(":")
                password = Fernet(self.key).decrypt(encrypted.encode()).decode()
                self.password_dict[site] = password

    def add_password(self,site,password):
        self.password_dict[site] = password

        if self.password_file is not None:
            encrypted = Fernet(self.key).encrypt(password.encode())

            with open(self.password_file,"a") as f:
                f.write(site + ":" + encrypted.decode()+"\n")

    def get_password(self,site):
        return self.password_dict.get(site,"No password Found")

def main():
    passwords ={
        "google":"23nir",
        "facebook":"19hopefull"
    }
    pm = PasswordManager()
    pm.create_key("mykey.key")
    pm.load_key("mykey.key")
    pm.create_password_file("passwords.txt",passwords)
    pm.load_password_file("passwords.txt")


    while(True):

        print("\nEnter Choice: ")
        print("1.Add Password: ")
        print("2.Get Password: ")
        print("3.Exit")
        choice = int(input("Enter Choice -: "))

        if choice==1:
            site = input("Enter Site: ")
            password = input("Enter Password: ")
            pm.add_password(site,password)
            print("Password Added Successfully!")
            
        elif choice==2:
            site = input("Enter Site: ")
            print("Password:", pm.get_password(site))

        elif choice==3:
            print("Program Exit")
            break

        else:
            print("Invalid Choice")

            


    def create_key(self,path):
        self.key = Fernet.generate_key()
        with open(path,"wb") as f:
            f.write(self.key)

    def load_key(self,path):
        with open(path,"rb") as f:
            self.key = f.read()

    def create_password_file(self,path,initial_values=None):
        self.password_file = path
        with open(path,"w") as f:
            pass
        if initial_values is not None:
            for site,password in initial_values.items():
                self.add_password(site,password)

    def load_password_file(self,path):
        self.password_file = path
        with open (path,"r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                site,encrypted = line.split(":")
                password = Fernet(self.key).decrypt(encrypted.encode()).decode()
                self.password_dict[site] = password

    def add_password(self,site,password):
        self.password_dict[site] = password

        if self.password_file is not None:
            encrypted = Fernet(self.key).encrypt(password.encode())

            with open(self.password_file,"a") as f:
                f.write(site + ":" + encrypted.decode()+"\n")

    def get_password(self,site):
        return self.password_dict.get(site,"No password Found")

def main():
    passwords ={
        "google":"23nir",
        "facebook":"19hopefull"
    }
    pm = PasswordManager()
    pm.create_key("mykey.key")
    pm.load_key("mykey.key")
    pm.create_password_file("passwords.txt",passwords)
    pm.load_password_file("passwords.txt")


    while(True):

        print("Enter Choice: ")
        print("1.Add Password: ")
        print("2.Get Password: ")
        print("3.Exit")
        choice = int(input("Enter Choice -: "))

        if choice==1:
            site = input("Enter Site: ")
            password = input("Enter Password: ")
            pm.add_password(site,password)
            print("Password Added Successfully!")
            
        elif choice==2:
            site = input("Enter Site: ")
            print("Password:", pm.get_password(site))

        elif choice==3:
            print("Program Exit")
            break

        else:
            print("Invalid Choice")

if __name__=="__main__":
    main()

            
