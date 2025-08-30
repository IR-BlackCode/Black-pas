import os
from colorama import init, Fore, Style

init()

def banner():
    os.system("cls" if os.name == "nt" else "clear")
    print(Fore.GREEN + Style.BRIGHT)
    print("=" * 50)
    print(""""
          
██████╗ ██╗      █████╗  ██████╗██╗  ██╗    ██████╗  █████╗ ███████╗
██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝    ██╔══██╗██╔══██╗██╔════╝
██████╔╝██║     ███████║██║     █████╔╝     ██████╔╝███████║███████╗
██╔══██╗██║     ██╔══██║██║     ██╔═██╗     ██╔═══╝ ██╔══██║╚════██║
██████╔╝███████╗██║  ██║╚██████╗██║  ██╗    ██║     ██║  ██║███████║
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝    ╚═╝     ╚═╝  ╚═╝╚══════╝                                                                    
               
          Chanel telegram : @ir_blackcode              Written by : @beny-b0
""")
    print("=" * 50 + Style.RESET_ALL)

def get_inputs():
    data = []
    print(Fore.GREEN + "\nEnter personal info. Leave blank to skip.\n" + Style.RESET_ALL)
    data.append(input("First name: "))
    data.append(input("Last name: "))
    7
    data.append(input("Birth year: "))
    data.append(input("Birth month : "))
    data.append(input("Birth day: "))
    data.append(input("Phone number : "))
    data.append(input("Favorite word : "))
    data = [item for item in data if item.strip()]
    return data

def generate_passwords(data):
    passwords = set()
    for item in data:
        passwords.add(item)
        passwords.add(item + "123")
        passwords.add(item + "1234")
        passwords.add(item + "12345")
        passwords.add(item + "@123")
        passwords.add(item + "@321")
        for other in data:
            if item != other:
                passwords.add(item + other)
                passwords.add(item + "_" + other)
                passwords.add(item + "-" + other)
    return passwords

def save_to_file(passwords, filename="password_list.txt"):
    with open(filename, "w") as f:
        for pwd in passwords:
            f.write(pwd + "\n")
    print(Fore.GREEN + f"\nPassword list saved to: {filename}\n" + Style.RESET_ALL)

def main():
    banner()
    data = get_inputs()
    if not data:
        print(Fore.RED + "No data entered. Exiting..." + Style.RESET_ALL)
        return
    passwords = generate_passwords(data)
    save_to_file(passwords)

if __name__ == "__main__":
    main()