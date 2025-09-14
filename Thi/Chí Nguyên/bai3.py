def xuliten(ho_ten) :
    danh_sach_xu_li_ho_va_ten = ho_ten.replace(",", " ").split()
    print("Họ :", danh_sach_xu_li_ho_va_ten[0])
    print("Tên đệm :", " ".join(danh_sach_xu_li_ho_va_ten[1:-1]))
    print("Tên :", danh_sach_xu_li_ho_va_ten[-1])
def nhaphovaten() :
    ho_va_ten = input("Hãy nhập họ và tên của bạn: ").strip()
    return ho_va_ten
ho_va_ten = nhaphovaten()
xuliten(ho_va_ten)