#Библиотеки
import pandas as pd
import matplotlib.pyplot as plt
from logs import log_Decorator
#Сам класс
class PlayS:
    #Добавляем наш логгер
    @log_Decorator
    #Конструктор
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = pd.read_csv(file_path)
    #Метод
    def country(self):   
        #Количество повторений
        country_counts = self.df['country'].value_counts()
        
        # Объединяем маленькие страны (меньше 5%)
        min_percent = 5
        #Общее количество игроков
        all_counts = sum(country_counts)
        #Список для маленьких стран
        min_c = []
        #Словарь для остальных
        all_c = {}
        
        for country, quantity in country_counts.items():
            #Вычисляем процент игроков
            proc = (quantity / all_counts) * 100
            #Если процент больше или равен минимальному
            if proc >= min_percent:
                #Добавляем в основные
                all_c[country] = quantity
            else:
                #Добавляем в маленькие
                min_c.append(country)
        
        #Если есть маленькие
        if min_c:
            #Суммируем кол-во игроков в этих маленьких странах
            dr = sum(country_counts[min_c])
            #Добавляем всю эту категорию в основные
            all_c['Другие'] = dr
        #Преобразовываем словарь для удобства
        a = pd.Series(all_c)
        
        # Рисуем диаграмму
        plt.figure(figsize=(12, 8))
        #Цвета для каждого сектора
        colors = plt.cm.Paired.colors[:len(a)]
        
        #Всякие данные для круга
        wedges, texts, autotexts = plt.pie(a, autopct='%1.1f%%', startangle=90, colors=colors,pctdistance=0.85)
        
        #Название
        plt.title('Количество игроков PS', fontsize=14, fontweight='bold')
        #Делаем чтобы был крулым(ровным)
        plt.axis('equal')
        
        # Создаем подписи для легенды
        if min_c:
            #Список для подписей
            labels = []
            #Перебираем все
            for countrys in a.index:
                #Если в другие
                if countrys == 'Другие':
                    #Добавляем в скобки
                    labels.append(f"Другие ({', '.join(min_c)})")
                else:
                    #Добавляем просто
                    labels.append(countrys)
        else:
            #Если маленьких нет берем как есть
            labels = a.index
        #Добавляем эту легенду справа графика
        plt.legend(wedges, labels, title="Страны", loc="center left", bbox_to_anchor=(1, 0.5))
        
        # Отступы
        plt.subplots_adjust(left=0.1, right=0.75)  
        #Вывод
        plt.show()