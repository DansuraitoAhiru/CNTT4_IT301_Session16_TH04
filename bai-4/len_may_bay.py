"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    text = text.strip().upper()
    if len(text) not in (2,3):
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = text[:-1]
    char = text[-1]   # lấy pt cuối cùng
    if not row.isdigit():
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row)
    if not 1 <= row <= 40 or not "A" <= char <= "F":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return (row, char)
# print(parse_seat("29c"))


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    name = name.strip().lower()
    if name == "hỗ trợ đặc biệt":
        return 0
    elif name == "skyboss":
        return 1
    elif name == "thường":
        return 2
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")
passengers = make_passengers()
# for passenger in passengers:
#     print(group_rank(passenger[1]))


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    group = group.strip()
    seat = seat.strip().upper()

    if len(ticket) != 6 or ticket[:2] != "VJ" or not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")
    
    rank = group_rank(group)
    group = GROUPS[rank]
    row, char = parse_seat(seat)
    for passenger in passengers:
        exist_row, exist_char = parse_seat(passenger[2])
        if exist_row == row and exist_char == char:
            raise ValueError(f"Ghế {seat} đã có người")
    passengers.append([ticket, group, seat])
    return ticket
# print(check_in(passengers, "  vj1009", "  thường  ", "12f"))


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger.copy() for passenger in passengers]
    n = len(result)
    for i in range(1, n):
        key = result[i]   # lấy ra hành khách cần chèn
        key_row, key_char = parse_seat(key[2])   # tách hàng và chữ của khách cần chèn
        key_rank = group_rank(key[1])
        j = i - 1

        while j >= 0:
            row, char = parse_seat(result[j][2])  # tách hàng và chữ của khách đang xét
            rank = group_rank(result[j][1])
            if (rank, -row, char) > (key_rank, -key_row, key_char): # xét 3 tiêu chí, nếu khách trc có thứ tự ưu tiên thấp khách cần chèn, số ghế ngồi lớn hơn nghĩa là đc lên trc
                result[j+1] = result[j] 
                j -= 1
            else:
                break  # nếu khách đã ngồi đúng thứ tự thì ko dịch nữa
        result[j+1] = key
    return result
# print(boarding_order(passengers))


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    k_text = k_text.strip()
    if not k_text.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    k = int(k_text)
    if not 1 <= k <= len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    
    result = boarding_order(passengers) # sắp xếp ds hiện tại
    invited = result[:k]  # lấy top k khách đầu tiên
    tickets = []   # ds lưu vé đc mời

    for passenger in invited:  # duyệt qua từng khách trong ds đc mời
        tickets.append(passenger[0])
    for ticket in tickets: # duyệt qua từng mã đc mời
        for passenger in passengers:
            if passenger[0] == ticket:
                passengers.remove(passenger)
                break  # Nếu không có break, vòng lặp vẫn tiếp tục duyệt danh sách dù đã tìm thấy người cần xóa
    return tickets
# print(board(passengers, "4"))