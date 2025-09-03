def shutdown():
    print("Shuting system down...")

ans = input("Do you want to shut system down? Yes or No?")

if ans == "Yes":
    shutdown()
elif ans == "No":
    print("Abort shut down.")
else:
    print("Please enter a valid response.")
