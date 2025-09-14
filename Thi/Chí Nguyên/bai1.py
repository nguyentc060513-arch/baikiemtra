def hamkiemtratamgiac(canh_1,canh_2,canh_3) :
    if (canh_1 + canh_2 < canh_3) or (canh_1 + canh_3 < canh_2) or (canh_2 + canh_3 < canh_1) :
        print("đây không phải hình tam giác")
    else :
        if canh_1 == canh_3 == canh_2 :
            print("Tam giác đều")
        elif canh_1 == canh_2 or canh_2 == canh_3 or canh_3 == canh_1 :
            print("Tam giác cân ")
        elif (canh_1^2 + canh_2^2 == canh_3^2) or (canh_2^2 + canh_3^2 == canh_1^2) or (canh_1^2 + canh_3^2 == canh_2^2) :
            print("Tam giác vuông")
        else :
            print("Tam giác thường")
def nhapcaccanh() :
    canh_1 = int(input("Nhập độ dài cạnh tam giác : "))
    canh_2 = int(input("Nhập độ dài cạnh tam giác 2: "))
    canh_3 = int(input("Nhập độ dài cạnh tam giác 3: "))
    hamkiemtratamgiac(canh_1,canh_2,canh_3)
nhapcaccanh()