from cryptography.fernet import Fernet

file_path = "nagiplik.txt"
new_file_name = "gotowyplik"

def generate_key():
    #Generowanie klucza
    key = Fernet.generate_key()
    print("Wygenerowano nowy klucz")

    #Zapisanie klucza do pliku
    with open("key.txt", 'wb') as file:
        file.write(key)


#Szyfrowanie pliku algorytmem AES
def encrypt_file(filename, newfile):

    #Odczytanie klucza z pliku
    with open("key.txt") as file:
        key = file.read()

    #Utworzenie obiektu szyfrującego
    f = Fernet(key)

    #Odczytanie danych do zaszyfrowania
    with open(filename, 'rb') as file:
        text = file.read()

    #Szyfrowanie danych
    encrypted_text = f.encrypt(text)

    #Zapisanie zaszyfrowanych danych do nowego pliku
    with open(newfile+'.aes', 'wb') as file:
        file.write(encrypted_text)

    print(f"Plik zaszyfrowano do {newfile}.aes")

#Odszyfrowanie pliku algorytmem AES
def decrypt_file(filename, newfile):

    #Odczytanie klucza z pliku
    with open("key.txt") as file:
        key = file.read()

    #Utworzenie obiektu szyfrującego
    f = Fernet(key)

    #Odczytanie danych do odszyfrowania
    with open(newfile + '.aes', 'rb') as file:
        text = file.read()

    #Odszyfrowanie danych
    text_decrypted = f.decrypt(text)

    #Zapisanie odszyfrowanych danych do nowego pliku
    with open(newfile + '.txt', 'wb') as file:
        file.write(text_decrypted)

    print(f"Plik z odszyfrowanym tekstem {newfile}.txt")


generate_key()
encrypt_file(file_path, new_file_name)
decrypt_file(file_path, new_file_name)