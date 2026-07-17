def func():
    i = input("Do you want to shut down your device?")
    if i == "Yes" or i == "yes":
        print("shutting down...")
    elif i == "No" or i == "no":
        print("The device is still on")
    else:
        print("Invalid input")
func()