# Simple Random Password Generator
import random
import string

def generate_password(length=12):
	# Define possible characters: letters, digits, and punctuation
	characters = string.ascii_letters + string.digits + string.punctuation
	# Randomly choose characters and join them into a password
	password = ''.join(random.choice(characters) for _ in range(length))
	return password

if __name__ == "__main__":
	try:
		length = int(input("Enter password length (default 12): ") or 12)
	except ValueError:
		print("Invalid input. Using default length 12.")
		length = 12
	pwd = generate_password(length)
	print(f"Generated password: {pwd}")
