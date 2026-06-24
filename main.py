
class Player:
    """Class mô tả thông tin một cầu thủ bóng đá."""

    def __init__(self, player_id, name, speed_score, technique_score, goal_score):
        self.id = player_id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0.0
        self.performance_type = ""
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        """Tính và cập nhật điểm phong độ trung bình."""
        self.average_score = round(
            self.speed_score * 0.30 +
            self.technique_score * 0.40 +
            self.goal_score * 0.30,
            2
        )

    def classify_performance(self):
        """Phân loại và cập nhật phong độ dựa trên điểm trung bình."""
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        elif self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif self.average_score < 8.0:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    """Class quản lý danh sách cầu thủ."""

    def __init__(self):
        self.players = []

    def show_all(self):
        if not self.players:
            print("\n  Danh sách cầu thủ đang rỗng!")
            return

        print("\n" + "=" * 80)
        print(f"  {'STT':<5} {'Mã CV':<10} {'Họ tên':<20} {'Tốc độ':<9} "
              f"{'Kỹ thuật':<10} {'Ghi bàn':<10} {'Điểm TB':<10} {'Phân loại'}")
        print("-" * 80)
        for i, p in enumerate(self.players, start=1):
            print(f"  {i:<5} {p.id:<10} {p.name:<20} {p.speed_score:<9} "
                  f"{p.technique_score:<10} {p.goal_score:<10} {p.average_score:<10} {p.performance_type}")
        print("=" * 80)


    def add_player(self):
        print("\n--- THÊM CẦU THỦ MỚI ---")

        while True:
            player_id = input("  Nhập mã cầu thủ: ").strip()
            if not player_id:
                print("Mã cầu thủ không được để trống!")
                continue
            if self._find_by_id(player_id) is not None:
                print("Mã cầu thủ đã tồn tại, vui lòng nhập mã khác!")
                continue
            break

        while True:
            name = input("Nhập họ tên cầu thủ: ").strip()
            if not name:
                print("Họ tên không được để trống!")
                continue
            break

        speed_score     = input_score("  Nhập điểm tốc độ (0-10): ")
        technique_score = input_score("  Nhập điểm kỹ thuật (0-10): ")
        goal_score      = input_score("  Nhập điểm ghi bàn (0-10): ")

        new_player = Player(player_id, name, speed_score, technique_score, goal_score)
        self.players.append(new_player)
        print(f"\nThêm cầu thủ thành công!")
        print(f"Điểm phong độ: {new_player.average_score}  |  Phân loại: {new_player.performance_type}")

    def update_player(self):
        print("\n--- CẬP NHẬT THÔNG TIN CẦU THỦ ---")
        player_id = input("  Nhập mã cầu thủ cần cập nhật: ").strip()
        player = self._find_by_id(player_id)

        if player is None:
            print("Không tìm thấy cầu thủ cần cập nhật!")
            return

        print(f"\n  Đang cập nhật: {player.name} (Mã: {player.id})")
        print(f"  Điểm hiện tại  →  Tốc độ: {player.speed_score}  |  Kỹ thuật: {player.technique_score}  |  Ghi bàn: {player.goal_score}")

        player.speed_score = input_score("  Nhập điểm tốc độ mới (0-10): ")
        player.technique_score = input_score("  Nhập điểm kỹ thuật mới (0-10): ")
        player.goal_score = input_score("  Nhập điểm ghi bàn mới (0-10): ")

        player.calculate_average()
        player.classify_performance()

        print(f"\nCập nhật cầu thủ thành công!")
        print(f"Điểm phong độ mới: {player.average_score}  |  Phân loại: {player.performance_type}")

    def delete_player(self):
        print("\n--- XÓA CẦU THỦ ---")
        player_id = input("  Nhập mã cầu thủ cần xóa: ").strip()
        player = self._find_by_id(player_id)

        if player is None:
            print("Không tìm thấy cầu thủ cần xóa!")
            return

        print(f"\n  Tìm thấy cầu thủ: {player.name} (Mã: {player.id})")
        confirm = input("  Bạn có chắc muốn xóa cầu thủ này không? (Y/N): ").strip()

        if confirm in ("Y", "y"):
            self.players.remove(player)
            print("Xóa cầu thủ thành công!")
        elif confirm in ("N", "n"):
            print("Đã hủy thao tác!")
        else:
            print("Nhập chưa đúng! Vui lòng nhập Y hoặc N.")

    def search_player(self):
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        keyword = input("  Nhập tên cầu thủ cần tìm: ").strip()

        results = [p for p in self.players if keyword.lower() in p.name.lower()]

        if not results:
            print("Không tìm thấy cầu thủ phù hợp!")
            return

        print(f"\n  Tìm thấy {len(results)} cầu thủ:")
        print("=" * 80)
        print(f"  {'STT':<5} {'Mã CV':<10} {'Họ tên':<20} {'Tốc độ':<9} "
              f"{'Kỹ thuật':<10} {'Ghi bàn':<10} {'Điểm PĐ':<10} {'Phân loại'}")
        print("-" * 80)
        for i, p in enumerate(results, start=1):
            print(f"  {i:<5} {p.id:<10} {p.name:<20} {p.speed_score:<9} "
                  f"{p.technique_score:<10} {p.goal_score:<10} {p.average_score:<10} {p.performance_type}")
        print("=" * 80)

    def _find_by_id(self, player_id):
        for player in self.players:
            if player.id.lower() == player_id.lower():
                return player
        return None



def input_score(prompt):
    """Nhập và kiểm tra điểm hợp lệ trong khoảng 0-10."""
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 10:
                return score
            else:
                print("Điểm phải nằm trong khoảng 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!")


def show_menu():
    """Hiển thị menu chính của chương trình."""
    print("\n================ MENU ================")
    print("  1. Hiển thị danh sách cầu thủ")
    print("  2. Thêm cầu thủ mới")
    print("  3. Cập nhật thông tin cầu thủ")
    print("  4. Xóa cầu thủ")
    print("  5. Tìm kiếm cầu thủ")
    print("  6. Thoát")
    print("=====================================")


def load_sample_data(manager):
    """Nạp 5 dữ liệu mẫu để kiểm thử chương trình."""
    sample_players = [
        ("CV001", "Nguyen Van An",9.0, 8.5, 9.5),  
        ("CV003", "Le Quoc Bao",5.5, 6.0, 5.0),  
        ("CV004", "Pham Thi Thu",3.0, 4.0, 2.5),  
        ("CV005", "Hoang Van Manh",8.0, 9.0, 8.5),  
    ]
    for pid, name, spd, tec, goal in sample_players:
        p = Player(pid, name, spd, tec, goal)
        manager.players.append(p)
    print("Đã nạp 5 dữ liệu mẫu vào hệ thống.")




def main():
    manager = PlayerManager()

    load_sample_data(manager)

    while True:
        show_menu()
        choice = input("  Nhập lựa chọn của bạn: ").strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_player()
            case "3":
                manager.update_player()
            case "4":
                manager.delete_player()
            case "5":
                manager.search_player()
            case "6":
                print("\n  Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 6.")



if __name__ == "__main__":
    main()