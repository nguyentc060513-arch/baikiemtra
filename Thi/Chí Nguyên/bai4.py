def hamxulingay(ngay,thang,nam) :
    if ngay < 1 or ngay > 31 or thang > 13 or thang < 1 or (ngay > 28 and thang == 2 and nam % 4 != 0) :
        print("No")
    else:
        print("Yes")
def cacthang() :
    global thang_31
    global thang_30
    thang_31 = [1,3,5,7,8,10,12]
    thang_30 = [4,6,9,11]
def nhapngaythang() :
    ngay_thang_nam = input("Hãy nhập ngày tháng năm sinh của bạn (dd/mm/yyyy): ")
    cacthang()
    ngay, thang, nam = map(int, ngay_thang_nam.split("/"))
    hamxulingay(ngay,thang,nam)
nhapngaythang()