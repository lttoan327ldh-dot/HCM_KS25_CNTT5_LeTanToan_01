def input_int(prompt, min_val,max_val):
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Vui lòng nhập số từ {min_val} đến {max_val}")
        except ValueError:
            print("Vui lòng nhập số nguyên")
def input_float_non_negative(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            else:
                print("Vui lòng nhập số >= 0")
        except ValueError:
            print("Vui lòng nhập số hợp lệ ")


class Player():
    def __init__(self,id ,name ,speed_score ,technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.techique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0
        self.performance_type = ""

    def calculate_average(self):
        if self.average_score = 0:
            self.average_score = self.speed_score * 0.3 + self.techique_score * 0.4 + self.goal_score * 0.3
        else:


    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        elif 5.0 <= self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif 6.5 <= self.average_score < 8.0:
            self.performance_type = "Tốt"
        elif self.average_score >= 8.0:
            self.performance_type = "Ngôi sao"
        


class PlayerManager:
    def __init__(self):
        self.players = []
    def show_all(self):
        if len(self.players) == 0:
            print("Danh sách cầu thủ đang trống")
            return
        else:
            print("_" * 115)
            print(f"{"Mã cầu thủ":<12} | {"Họ tên":<20} | {"Tốc độ":<12} | {"Kỹ thuật":<12} | {"Ghi bàn":<14} | {"Điểm phong độ":<25} | {"Phân loại":<20} |")
            print("_" * 115)

    def add_player(self):
        while True:
            id = input("Nhập mã số cầu thủ: ").strip()
            if id == "":
                print("Mã cầu thủ không được để trống")
                continue
            is_duplicate = False
            for i in players:
                if i.id == id:
                    is_duplicate = True
                    break
                if is_duplicate:
                    print("Mã cầu thủ đã tồn tại")
                    continue 
            break
        while True:
            name = input("Nhập họ tên cầu thủ: ").strip()
            if name == "":
                print("Tên cầu thủ không được để trống")
                continue
            else:
                break
        while True:
            speed_score = input("Nhập điểm tốc độ cầu thủ: ").strip()
            if speed_score == "":
                print("Điểm tốc độ cầu thủ không được để trống")
                continue
            else:
                break
        while True:
            techique_score = input("Nhập điểm kỹ thuật cầu thủ: ").strip()
            if techique_score == "":
                print("Điểm kỹ thuật cầu thủ không được để trống")
                continue
            else:
                break
        while True:
            goal_score = input("Nhập điểm ghi bàn cầu thủ: ").strip()
            if goal_score == "":
                print("Điểm ghi bàn cầu thủ không được để trống")
                continue
            else:
                break

        new_player.calculate_average()
        newplayer.classify_performance()
        self.players.append(new_player)
        print("Thêm cầu thủ thành công")

    def update_player(self):
        id = input("Nhập mã cầu thủ cần thay đổi ")
        found_player = None
        for player in self.players:
            if player.id == id:
                found_player = player
                break
        if found_player is None:
            print("Không tìm thấy cầu thủ cần cập nhật")
            return
        
        while True:
            name = input("Nhập họ tên cầu thủ: ").strip()
            if name == "":
                print("Tên cầu thủ không được để trống")
                continue
            else:
                break
        while True:
            speed_score = input("Nhập điểm tốc độ cầu thủ: ").strip()
            if speed_score == "":
                print("Điểm tốc độ cầu thủ không được để trống")
                continue
            else:
                break
        while True:
            techique_score = input("Nhập điểm kỹ thuật cầu thủ: ").strip()
            if techique_score == "":
                print("Điểm kỹ thuật cầu thủ không được để trống")
                continue
            else:
                break
        while True:
            goal_score = input("Nhập điểm ghi bàn cầu thủ: ").strip()
            if goal_score == "":
                print("Điểm ghi bàn cầu thủ không được để trống")
                continue
            else:
                break
            
        print("Cập nhật cầu thủ thành công")

    def delete_player(self):
        id = input("Nhập mã cầu thủ cần xóa").strip()
        found_player = None

        for player in self.players:
            if player.id == id:
                found_player = players
                break
        if found_player is None:
            print("Không tìm thấy cầu thủ cần xóa")
            return
        while True: 
            confirm = input("Bạn có chắc muốn xóa cầu thủ này không? (Y/N)").strip()
            if confirm in ["Y","y"]:
                self.player.remove(found_player)
                print("Xóa cầu thủ thành công")
                break
            elif confirm in ["N","n"]:
                print("Hủy thao tác xóa cầu thủ")
                break
            else:
                print("Lựa chọn không hợp lệ")

def show_menu():
    print("======================= MENU =======================")
    print("1. Hiển thị danh sách cầu thủ")    
    print("2. Thêm cầu thủ mới")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Thoát")
    print("====================================================")

if __name__ == "__main__":
    
def main()
    while True:

        show_menu()
        choice = input("Nhập vào lựa chọn ").strip()
        match choice:
            case "1":
                show_all()
            case "2":
                add_player()
            case "3":
                update_player()
            case "4":
                delete_player()
            case "5":
                pass
            case "6"
                print("Cảm ơn bạn đã sử dụng hệ thống")
                break
            case _:
                print("Lựa chọn không hợp lệ.")
    
    

    