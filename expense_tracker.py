import datetime

# Function to add a new expense
def add_expense():
	description = input("Enter description: ")

	try:
		amount = int(input("Enter amount: "))
	except ValueError:
		print("Invalid amount. Please enter a number.")
		return
	
	date = str(datetime.datetime.now().date())
	line = date + " | " + description + " | " + "RS: " + str(amount) + "\n"

	file = open("expenses.txt", "a")
	file.write(line)
	file.close()
	print("Saved Successfully!")

# Function to view all expenses
def view_expenses():
	print("---------- YOUR EXPENSES ----------\n")
	try:
		file = open("expenses.txt", "r")
		content = file.read()
		print(content)
		file.close()

	except FileNotFoundError:
		print("No expencess yet!")

# Main menu function
def main_menu():
	while True:
		print("Please select 1,2 or 3")
		print("1. Add Expense")
		print("2. View Expenses")
		print("3. Exit")
		
		try:
			choice = int(input("Enter your choice: "))

			if choice == 1 :
				add_expense()
			elif choice == 2 :
				view_expenses()
			elif choice == 3 :
				break
			else:
				print("Wrong Number")

		except ValueError:
			print("Invalid choice. Please enter a number.")
			

main_menu()





