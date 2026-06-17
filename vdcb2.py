
# Lỗi
# class Hero cần lớp con có use_ultimate nhưng assassin lại là steath_kill

from abc import ABC, abstractmethod


# ===== HERO ABSTRACT CLASS =====
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass


# ===== MAGE =====
class Mage(Hero):

    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


# ===== ASSASSIN =====
class Assassin(Hero):

    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


# ===== GAME FLOW =====
print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()]

print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

for hero in team_heroes:
    hero.use_ultimate()