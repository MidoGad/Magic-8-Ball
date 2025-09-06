def get_user_guss():
    while True:
        try:
            guss=int(input("enter ur guss (1 , 100): "))
            if 1<=guss<=100:
                return guss
            else:
                print("please enter an num between 1 and 100 ")
        except ValueError:
            print("invaled input please try  again ")