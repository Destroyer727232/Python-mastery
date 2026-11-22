try:
    slices = int(input("How many slices of pizza?"))   
except ValueError:
    print("Please enter whole numbers")
else:
    try:
        friends = int(input("How many friends"))       
    except ValueError:
        print("Please enter whole numbers")
    else:
        if friends == 0:
            print("Nobody to share with")
        else:
            print(f"Each friend gets {slices//friends} slices")








    