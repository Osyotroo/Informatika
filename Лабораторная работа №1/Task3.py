list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]
#Определение количества игроков
kol_players = len(list_players)
# индекс середины
middle_index = len(list_players) // 2
#Разделение игроков по командам
first_team = list_players[:middle_index]
second_team = list_players[middle_index:]
#Вывод игроков в разных строках
print(first_team)
print(second_team)
