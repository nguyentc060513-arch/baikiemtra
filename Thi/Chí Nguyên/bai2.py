def hamxulidanhsach(danh_sach) :
    numbers = list(map(int, danh_sach.split()))
    numbers.sort()
    return numbers
def nhapdanhsach() :
    danh_sach = input("Hãy nhập danh sách : ").strip()
    numbers = hamxulidanhsach(danh_sach)
    return numbers
def printcacso(numbers) :
    print("Số lớn nhất trong danh sách là:", numbers[-1])
    print("Số bé nhất trong danh sách là:", numbers[0])
number = nhapdanhsach()
printcacso(number)