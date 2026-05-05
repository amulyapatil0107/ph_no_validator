# PHONE NUMBER VALIDATOR
phone_number = input("PLEASE ENTER 10 DIGIT Ph NUMBER:)
# keep asking until both conditions are satisfied
while len(phone_number) != 10 or not phone_number.isdigit():
    print("invalid phone number. Please enter a 10-digit phone number:")
    phone_number = input("enter your phone number:")
print("valid phone number")


                      
