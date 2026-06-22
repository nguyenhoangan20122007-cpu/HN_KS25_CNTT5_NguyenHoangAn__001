from tabulate import tabulate

class Player:
    def __init__(self, player_id, name, speed_score, technique_score, goal_score):
        self.id = player_id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0
        self.performance_type = ""
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        self.average_score = round(
            self.speed_score * 0.3 +
            self.technique_score * 0.4 +
            self.goal_score * 0.3, 2
        )

    def classify_performance(self):
        if self.average_score < 5:
            self.performance_type = "Dự bị yếu"
        elif self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif self.average_score < 8:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    def __init__(self):
        self.players = []

    def input_score(self, message):
        while True:
            try:
                score = float(input(message))
                if 0 <= score <= 10:
                    return score
                print("Điểm mới phải từ 0 đến 10!")
            except ValueError:
                print("Vui lòng nhập đúng định dạng số!")

    def find_player(self, player_id):
        for player in self.players:
            if player.id == player_id:
                return player
        return None

    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ hiện đang rỗng!")
            return

        data = []

        for p in self.players:
            data.append([p.id, p.name, p.speed_score, p.technique_score,p.goal_score, p.average_score, p.performance_type])
        print(tabulate(data,headers=["Mã cầu thủ","Họ tên","Tốc độ","Kỹ thuật","Ghi bàn","Phong độ","Phân loại"],tablefmt="grid"))

    def add_player(self):
        player_id = input("Mã cầu thủ: ").strip()
        if not player_id:
            print("Mã cầu thủ không được rỗng!")
            return
        
        if self.find_player(player_id):
            print("Mã cầu thủ đã tồn tại!")
            return
        
        name = input("Họ tên cầu thủ: ").strip()

        if not name:
            print("Họ tên cầu thủ không được rỗng!")
            return
        
        speed = self.input_score("Điểm tốc độ: ")
        technique = self.input_score("Điểm kỹ thuật: ")
        goal = self.input_score("Điểm ghi bàn: ")
        self.players.append(Player(player_id, name, speed, technique, goal))
        print("Thêm cầu thủ thành công!")

    def update_player(self):
        player_id = input("Nhập mã cầu thủ: ").strip()
        player = self.find_player(player_id)

        if player is None:
            print("Không tìm thấy cầu thủ cần cập nhật!")
            return
        
        player.speed_score = self.input_score("Điểm tốc độ mới: ")
        player.technique_score = self.input_score("Điểm kỹ thuật mới: ")
        player.goal_score = self.input_score("Điểm ghi bàn mới: ")
        player.calculate_average()
        player.classify_performance()
        print("Cập nhật cầu thủ thành công!")

    def delete_player(self):
        player_id = input("Nhập mã cầu thủ: ").strip()
        player = self.find_player(player_id)

        if player is None:
            print("Không tìm thấy cầu thủ cần xóa!")
            return
        
        choice = input("Bạn có chắc chắn muốn xóa cầu thủ này không? (Y/N): ").strip().upper()

        if choice == "Y":
            self.players.remove(player)
            print("Xóa cầu thủ thành công!")
        elif choice == "N":
            print("Đã hủy thao tác xóa!")
        else:
            print("Nhập chưa đúng!")
    def search_player(self):
        keyword = input("Nhập tên cầu thủ: ").strip().lower()
        data = []

        for p in self.players:
            if keyword in p.name.lower():
                data.append([p.id, p.name, p.average_score, p.performance_type])

        if not data:
            print("Không tìm thấy cầu thủ!")
            return

        print(tabulate(data,headers=["Mã cầu thủ","Họ tên","Phong độ","Phân loại"],tablefmt="grid"))
    def statistics(self):
        if not self.players:
            print("Danh sach cau thu dang rong!")
            return

        du_bi = 0
        trung_binh = 0
        tot = 0
        ngoi_sao = 0

        for p in self.players:
            if p.performance_type == "Du bi yeu":
                du_bi += 1
            elif p.performance_type == "Trung binh":
                trung_binh += 1
            elif p.performance_type == "Tot":
                tot += 1
            else:
                ngoi_sao += 1

        print("\n===== THONG KE PHONG DO =====")
        print("Dự bị yếu:", du_bi)
        print("Trung bình:", trung_binh)
        print("Tốt:", tot)
        print("Ngôi sao:", ngoi_sao)


def menu():
    print("\n============= MENU ==============")
    print("1. Hiển thị dang sách cầu thủ")
    print("2. Thêm cầu thủ mới")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Thống kê phong độ")
    print("7. Thoát")
    print("===================================")

def main():
    manager = PlayerManager()

    while True:
        menu()
        choice = input("Nhap lua chon cua ban: ")
        
        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_player()
        elif choice == "3":
            manager.update_player()
        elif choice == "4":
            manager.delete_player()
        elif choice == "5":
            manager.search_player()
        elif choice == "6":
            manager.statistics()
        elif choice == "7":
            print("Cam on ban da su dung he thong quan ly cau thu bong da!")
            break
        else:
            print("Lua chon khong hop le!")
if __name__ == "__main__":
    main()
