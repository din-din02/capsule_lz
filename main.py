# Импорт класса
from PS import PlayS  


def main():
    file_path = "playstation_players.csv"
    stats = PlayS(file_path)
    stats.country()


if __name__ == "__main__":
    main()