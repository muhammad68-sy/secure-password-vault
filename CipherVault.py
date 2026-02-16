import os, json, random, string

VAULT_FILE = "vault.dat"

def vigenere_encrypt(text, key):
    encrypted = ""
    key = key.lower()
    i = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[i % len(key)]) - ord('a')
            base = ord('A') if ch.isupper() else ord('a')
            encrypted += chr((ord(ch) - base + shift) % 26 + base)
            i += 1
        else:
            encrypted += ch
    return encrypted

def vigenere_decrypt(cipher, key):
    decrypted = ""
    key = key.lower()
    i = 0
    for ch in cipher:
        if ch.isalpha():
            shift = ord(key[i % len(key)]) - ord('a')
            base = ord('A') if ch.isupper() else ord('a')
            decrypted += chr((ord(ch) - base - shift) % 26 + base)
            i += 1
        else:
            decrypted += ch
    return decrypted

def generate_password(n=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(n))

class SycureCMD:
    def __init__(self):
        self.vault = {}
        self.master_key = None

        if os.path.exists(VAULT_FILE):
            print("=== Open existing vault ===")
            self.master_key = input("Enter master password to open vault: ")
            self.load_vault()
            print("Vault opened successfully.\n")
        else:
            print("=== Create new vault ===")
            p1 = input("Create a master password (this will NOT be saved): ")
            p2 = input("Confirm master password: ")
            if p1 != p2 or not p1:
                print("Passwords don't match or empty. Exiting.")
                exit()
            self.master_key = p1
            self.vault = {}
            self.save_vault()
            print("New vault created and encrypted with your master password.\n")

        self.main_menu()

    def load_vault(self):
        data = open(VAULT_FILE, "r", encoding="utf-8").read()
        if not data:
            self.vault = {}
            return
        decrypted_text = vigenere_decrypt(data, self.master_key)
        self.vault = json.loads(decrypted_text)

    def save_vault(self):
        text = json.dumps(self.vault)
        encrypted_text = vigenere_encrypt(text, self.master_key)
        with open(VAULT_FILE, "w", encoding="utf-8") as f:
            f.write(encrypted_text)

    def add_entry(self):
        site = input("Website / App name: ").strip()
        if not site:
            print("Cancelled.")
            return
        user = input("Username / Email: ").strip()
        pwd = input("Password (leave blank to generate): ").strip()
        if not pwd:
            pwd = generate_password()
            print(f"Generated password: {pwd}")
        self.vault[site] = {"username": user, "password": pwd}
        self.save_vault()
        print(f"Entry for {site} added.\n")

    def delete_entry(self):
        site = input("Enter site to delete: ").strip()
        if site not in self.vault:
            print("No such entry.")
            return
        confirm = input(f"Delete {site}? (y/n): ").lower()
        if confirm == "y":
            self.vault.pop(site)
            self.save_vault()
            print(f"{site} deleted.\n")

    def view_vault(self):
        if not self.vault:
            print("Vault is empty.\n")
            return
        print("\n=== STORED ENTRIES ===")
        for site, data in sorted(self.vault.items()):
            print(f"- {site}")
            print(f"  Username: {data['username']}")
            print(f"  Password: {data['password']}\n")

    def generate_pwd(self):
        n_input = input("Length (6–50): ").strip()
        if not n_input.isdigit():
            n = 12
        else:
            n = int(n_input)
            n = max(6, min(50, n))
        pwd = generate_password(n)
        print(f"Generated password: {pwd}\n")

    def main_menu(self):
        while True:
            print("=== Sycure Password Vault ===")
            print("1. View Vault")
            print("2. Add Entry")
            print("3. Delete Entry")
            print("4. Generate Password")
            print("5. Exit")
            choice = input("Choose option: ").strip()

            if choice == "1":
                self.view_vault()
            elif choice == "2":
                self.add_entry()
            elif choice == "3":
                self.delete_entry()
            elif choice == "4":
                self.generate_pwd()
            elif choice == "5":
                self.save_vault()
                print("Vault saved (encrypted). Goodbye!")
                break
            else:
                print("Invalid choice.\n")

if __name__ == "__main__":
    SycureCMD()
