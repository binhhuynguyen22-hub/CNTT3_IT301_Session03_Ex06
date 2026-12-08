"""Tìm giao dịch lớn nhất trong tháng cho màn hình "Quản lý chi tiêu" của ví MoMo."""


def largest(transactions):
    # List rỗng thì trả về None.
    if len(transactions) == 0:
        return None

    # Trường hợp cơ sở: list chỉ có một phần tử.
    if len(transactions) == 1:
        return transactions[0]

    # Tìm giá trị lớn nhất trong phần còn lại.
    result = largest(transactions[1:])

    # So sánh phần tử đầu với kết quả đệ quy.
    if transactions[0] > result:
        return transactions[0]

    return result

if __name__ == "__main__":
    june = [150000, 2500000, 49000, 1000000, 320000]
    print("Giao dịch lớn nhất tháng 6:", largest(june))
    print("Một giao dịch:", largest([75000]))
    print("Tháng chưa có giao dịch:", largest([]))
    growing = [10000 * k for k in range(1, 31)]
    print("30 giao dịch tăng dần:", largest(growing))
    print("Số giao dịch tháng 6 không đổi:", len(june))
