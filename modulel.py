import random
import time

def pro_team_splitter(names_list, num_teams):
    random.shuffle(names_list)
    
    # ვქმნით ცარიელ გუნდებს
    teams = []
    for i in range(num_teams):
        teams.append([])
    
    # ვანაწილებთ ბავშვებს სათითაოდ გუნდებში
    index = 0
    for name in names_list:
        teams[index].append(name)
        index = (index + 1) % num_teams # გადადის შემდეგ გუნდზე (0, 1, 2, 0, 1...)
    
    # შედეგის ჩვენება ეფექტებით
    print(" გუნდების ფორმირება...")
    for i in range(num_teams):
        time.sleep(1)
        print(f" გუნდი #{i+1}: {teams[i]}")

# გამოყენება:
all_kids = ["დათო", "ანი", "საბა", "კესო", "ალექსი", "ნატა", "თომა", "ია"]
pro_team_splitter(all_kids, 3)