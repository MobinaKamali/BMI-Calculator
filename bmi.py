def user_information() :
    hight = float(input("enter your hight: "))
    weight =float(input("enter your weigjt: "))
    return hight ,weight 

def bmi_person(hight ,weight):
    bmi = weight // pow(hight ,2)
    print(bmi)
    return bmi 

def get_bmi_result(bmi):

    print(f"bmi : {bmi}\nresult:")

    if bmi < 18.5:

        print("Under Weight")
    elif 18.5 <= bmi < 25:

        print("Normal")
    elif 25 <= bmi < 30:

        print("Over Weight")

    elif 30 <= bmi < 35:

        print("Obese")
    else:
        print("Extremely Obese")

def main () :
    hight,weight =user_information()
    bmi =bmi_person(hight,weight)
    get_bmi_result(bmi)

if __name__ == "__main__" :
    main()
