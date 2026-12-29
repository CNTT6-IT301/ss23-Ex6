def window_sums(counts, k):
    # Tổng của mọi cửa sổ k giờ liên tiếp.
    if k <= 0:  # B1: k <= 0 là đầu vào sai; chặn ngay ở đây để mọi hàm gọi tới (moving_average, average_line) đều được bảo vệ
        raise ValueError("k phải lớn hơn 0")
    if k > len(counts):  # không có cửa sổ nào (n - k + 1 <= 0); k = len(counts) vẫn có đúng một cửa sổ
        return []
    total = sum(counts[:k])  # B2: tổng k giờ đầu, chỉ tính một lần
    result = [total]
    for i in range(k, len(counts)):
        total += counts[i] - counts[i - k]  # B3: nhận giờ mới counts[i], mất giờ vừa ra khỏi cửa sổ counts[i - k]
        result.append(total)                # B4: ghi tổng mới
    return result


def moving_average(counts, k):
    # Trung bình trượt: mỗi tổng cửa sổ chia cho k.
    return [total / k for total in window_sums(counts, k)]


def average_line(counts, k):
    # Dòng số liệu cho biểu đồ, mỗi giá trị một chữ số thập phân.
    averages = moving_average(counts, k)
    if not averages:
        return f"TB {k} giờ: (không đủ dữ liệu)"
    return f"TB {k} giờ: " + " ".join(f"{value:.1f}" for value in averages)


if __name__ == "__main__":
    counts = [40, 55, 70, 120, 90, 60, 30, 85]
    for k in [3, 1, 8, 9]:
        print(average_line(counts, k))
    try:
        print(average_line(counts, 0))
    except ValueError as error:
        print("Lỗi:", error)
