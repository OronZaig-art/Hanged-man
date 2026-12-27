import random
import string
secret_password_length=input(int("enter the length u want the password to be"))
def SECRET_password(n)->str:
    the_password=random.choices(string.ascii_lowercase,k=n)
    return the_password
def Fill_with_input_letter(guessed_letter, secret_password, what_u_got_for_now):
    for i in range(secret_password_length):
        if guessed_letter == secret_password[i]:
            what_u_got_for_now[i] = guessed_letter
def run_game( secret_password, what_u_got_for_now):
    count=0
    max_number_of_tries = int(input("enter how many guesses u got before losing"))
    while what_u_got_for_now != secret_password and (max_number_of_tries > 0):
        guessed_letter = input("guess letter")
        if guessed_letter in secret_password:
            Fill_with_input_letter(guessed_letter, secret_password, what_u_got_for_now)
            print("u found a correct letter")
        else:
            print(f"{guessed_letter} does""nt appear in the password ")
        count +=1
        max_number_of_tries-=1
    print(f"it took u {count} letters to found the password, the password was {secret_password}")
def main():
    secret_password=SECRET_password(secret_password_length)
    what_u_got_for_now = ["_"]*secret_password_length
    run_game( secret_password, what_u_got_for_now)
if __name__ == '__main__':
    main()


