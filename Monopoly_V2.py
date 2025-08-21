import random

monopoly_board = [
    "GO",
    "Mediterranean Avenue", 
    "Community Chest", 
    "Baltic Avenue", 
    "Income Tax", 
    "Reading Railroad", 
    "Oriental Avenue", 
    "Chance", 
    "Vermont Avenue", 
    "Connecticut Avenue",
    "Jail / Just Visiting",     #End Side One
    "St. Charles Place", 
    "Electric Company", 
    "States Avenue", 
    "Virginia Avenue", 
    "Pennsylvania Railroad", 
    "St. James Place", 
    "Community Chest", 
    "Tennessee Avenue", 
    "New York Avenue",
    "Free Parking",             #End Side Two
    "Kentucky Avenue", 
    "Chance", 
    "Indiana Avenue", 
    "Illinois Avenue", 
    "B. & O. Railroad", 
    "Atlantic Avenue", 
    "Ventnor Avenue", 
    "Water Works", 
    "Marvin Gardens",
    "Go to Jail",               #End Side 3
    "Pacific Avenue", 
    "North Carolina Avenue", 
    "Community Chest", 
    "Pennsylvania Avenue", 
    "Short Line", 
    "Chance", 
    "Park Place", 
    "Luxury Tax", 
    "Boardwalk"                 #Back to GO
]

purchasable_properties = {
    "Mediterranean Avenue": 60,
    "Baltic Avenue": 60,
    "Oriental Avenue": 100,
    "Vermont Avenue": 100,
    "Connecticut Avenue": 120,
    "St. Charles Place": 140,
    "States Avenue": 140,
    "Virginia Avenue": 160,
    "St. James Place": 180,
    "Tennessee Avenue": 180,
    "New York Avenue": 200,
    "Kentucky Avenue": 220,
    "Indiana Avenue": 220,
    "Illinois Avenue": 240,
    "Atlantic Avenue": 260,
    "Ventnor Avenue": 260,
    "Marvin Gardens": 280,
    "Pacific Avenue": 300,
    "North Carolina Avenue": 300,
    "Pennsylvania Avenue": 320,
    "Park Place": 350,
    "Boardwalk": 400,
    "Reading Railroad": 200,
    "Pennsylvania Railroad": 200,
    "B. & O. Railroad": 200,
    "Short Line": 200,
    "Electric Company": 150,
    "Water Works": 150
}

monopoly_properties = {
    #Key is property name, the value is a dictionary with [purchase price, rent, rent with house..., rent with hotel..., and mortgage value]
    "Mediterranean Avenue": [60, 2, 10, 30, 90, 160, 250, 30],
    "Baltic Avenue": [60, 4, 20, 60, 180, 320, 450, 30],
    "Oriental Avenue": [100, 6, 30, 90, 270, 400, 550, 50],
    "Vermont Avenue": [100, 6, 30, 90, 270, 400, 550, 50],
    "Connecticut Avenue": [120, 8, 40, 100, 300, 450, 600, 60],
    "St. Charles Place": [140, 10, 50, 150, 450, 625, 750, 70],
    "States Avenue": [140, 10, 50, 150, 450, 625, 750, 70],
    "Virginia Avenue": [160, 12, 60, 180, 500, 700, 900, 80],
    "St. James Place": [180, 14, 70, 200, 550, 750, 950, 90],
    "Tennessee Avenue": [180, 14, 70, 200, 550, 750, 950, 90],
    "New York Avenue": [200, 16, 80, 220, 600, 800, 1000, 100],
    "Kentucky Avenue": [220, 18, 90, 250, 700, 875, 1050, 110],
    "Indiana Avenue": [220, 18, 90, 250, 700, 875, 1050, 110],
    "Illinois Avenue": [240, 20, 100, 300, 750, 925, 1100, 120],
    "Atlantic Avenue": [260, 22, 110, 330, 800, 975, 1150, 130],
    "Ventnor Avenue": [260, 22, 110, 330, 800, 975, 1150, 130],
    "Marvin Gardens": [280, 24, 120, 360, 850, 1025, 1200, 140],
    "Pacific Avenue": [300, 26, 130, 390, 900, 1100, 1275, 150],
    "North Carolina Avenue": [300, 26, 130, 390, 900, 1100, 1275, 150],
    "Pennsylvania Avenue": [320, 28, 150, 450, 1000, 1200, 1400, 160],
    "Park Place": [350, 35, 175, 500, 1100, 1300, 1500, 175],
    "Boardwalk": [400, 50, 200, 600, 1400, 1700, 2000, 200],
    "Reading Railroad": [200, 25, 50, 100, 200, None, None, 100],
    "Pennsylvania Railroad": [200, 25, 50, 100, 200, None, None, 100],
    "B. & O. Railroad": [200, 25, 50, 100, 200, None, None, 100],
    "Short Line": [200, 25, 50, 100, 200, None, None, 100],
    "Electric Company": [150, 4, 10, None, None, None, None, 75],
    "Water Works": [150, 4, 10, None, None, None, None, 75]
}

class Properties():
    def __init__(self, name, cost, rent, one_house, two_house, three_house, four_house, hotel, mortgage):
        self.name = name
        self.cost = cost
        self.rent = rent
        self.one_house = one_house
        self.two_house = two_house
        self.three_house = three_house
        self.four_house = four_house
        self.hotel = hotel
        self.mortgage = mortgage
    def __repr__(self):
        return self.name

class Railroad():
    def __init__(self, name, cost, rent,  mortgage):
        self.name = name
        self.cost = cost
        self.rent = rent    
        self.mortgage = mortgage
    def __repr__(self):
        return self.name

class Utilites():
    def __init__(self, name, cost, rent,  mortgage):
        self.name = name
        self.cost = cost
        self.rent = rent    
        self.mortgage = mortgage
    def __repr__(self):
        return self.name

class Special_Cases():
    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return self.name
      

class Player():
    def __init__(self, name, position = 0, bank_account = 1500):
        self.name = name
        self.position = position
        self.bank_account = bank_account
        self.owned_properties = []
        self.bankrupt = False
    def __repr__(self):
        return self.name
        
def turn(player: Player, dice):
    '''
    this function takes the player and a dice roll to determine the position on the board
    '''
    player.position += dice[1]
    if player.position > 39:
        player.position -= 40
    #print(player.position)
    return monopoly_board[player.position]

def roll_dice():
    '''
    This Function will roll two dice and return the sum, and if the dice were the same
    '''
    first_dice = random.randint(1, 6)
    second_dice = random.randint(1, 6)
    if first_dice == second_dice:
        doubles = True
    else:
        doubles = False
    roll = first_dice + second_dice

    return [doubles, roll]

def purchase_property(player):
    if monopoly_board[player.position] in purchasable_properties:
        if player.bank_account > purchasable_properties[monopoly_board[player.position]]:
            player.owned_properties.append(monopoly_board[player.position])
            player.bank_account -= purchasable_properties[monopoly_board[player.position]] ### !!!!!!UNCOMMENT THIS WHEN DONE TESTING PROPERTY PURCHASING!!!!!!!
            purchasable_properties.pop(monopoly_board[player.position])
            print(repr(player) + " purchased: " + monopoly_board[player.position])
            print(repr(player) + " has $" + str(player.bank_account) + " remaining in their bank account.")

def rent(player):
    '''
    This function is meant to check if rent is owed and to who. IT IS CURRENTLY INCOMPLETE.
    '''
    #print(player.position)
    if monopoly_board[player.position] in purchasable_properties: #checks if the property is not owned or if it is the current players
        print("This property is unowned")
    elif monopoly_board[player.position] in player.owned_properties:
        print(repr(player) + ' owns the property')
    else:
        #this section searches through each players owned properties and charges rent/pays the appropriate players
        ### NEED TO PROGRAM THE APPROPRIATE RENT VALUES !!! 
        for each_player in all_players:
            if monopoly_board[player.position] in each_player.owned_properties:
                if player == each_player:
                    continue
                else:
                    print('-------------------' + repr(player) + ' bank acount before rent is: ' + str(player.bank_account) + '------------------------')
                    print('-------------------' + repr(each_player) + ' bank acount before rent is : ' + str(each_player.bank_account) + '------------------------')
                    player.bank_account -= 50 #TEMPORARY RENT CHARGE OF 50 UNTIL I GET A WAY TO ACTUALLY GET THE APPROPIRATE RENT VALUES.
                    each_player.bank_account += 50
                    print('-------------------' + repr(player) + ' bank acount is now: ' + str(player.bank_account) + '------------------------')
                    print('-------------------' + repr(each_player) + ' bank acount is now: ' + str(each_player.bank_account) + '------------------------')
        


player_one = Player('Player One')
player_two = Player('Player Two')
player_three = Player('Player Three')
player_four = Player('Player Four')
all_players = [player_one, player_two, player_three, player_four]

mediterranean = Properties("Mediterranean Avenue", 60, 2, 10, 30, 90, 160, 250, 30)
baltic = Properties("Baltic Avenue", 60, 4, 20, 60, 180, 320, 450, 30)
oriental = Properties("Oriental Avenue", 100, 6, 30, 90, 270, 400, 550, 50)
vermont = Properties("Vermont Avenue", 100, 6, 30, 90, 270, 400, 550, 50)
connecticut = Properties("Connecticut Avenue", 120, 8, 40, 100, 300, 450, 600, 60)
stcharles = Properties("St. Charles Place", 140, 10, 50, 150, 450, 625, 750, 70)
states = Properties("States Avenue", 140, 10, 50, 150, 450, 625, 750, 70)
virginia = Properties("Virginia Avenue", 160, 12, 60, 180, 500, 700, 900, 80)
stjames = Properties("St. James Place", 180, 14, 70, 200, 550, 750, 950, 90)
tennessee = Properties("Tennessee Avenue", 180, 14, 70, 200, 550, 750, 950, 90)
new_york = Properties("New York Avenue", 200, 16, 80, 220, 600, 800, 1000, 100)
kentucky = Properties("Kentucky Avenue", 220, 18, 90, 250, 700, 875, 1050, 110)
indiana = Properties("Indiana Avenue", 220, 18, 90, 250, 700, 875, 1050, 110)
illinois = Properties("Illinois Avenue", 240, 20, 100, 300, 750, 925, 1100, 120)
atlantic = Properties("Atlantic Avenue", 260, 22, 110, 330, 800, 975, 1150, 130)
ventnor = Properties("Ventnor Avenue", 260, 22, 110, 330, 800, 975, 1150, 130)
marvin_gardens= Properties("Marvin Gardens", 280, 24, 120, 360, 850, 1025, 1200, 140)
pacific = Properties("Pacific Avenue", 300, 26, 130, 390, 900, 1100, 1275, 150)
north_carolina = Properties("North Carolina Avenue", 300, 26, 130, 390, 900, 1100, 1275, 150)
pennsylvania_ave = Properties("Pennsylvania Avenue", 320, 28, 150, 450, 1000, 1200, 1400, 160)
park = Properties("Park Place", 350, 35, 175, 500, 1100, 1300, 1500, 175)
boardwalk = Properties("Boardwalk", 400, 50, 200, 600, 1400, 1700, 2000, 200)
reading = Railroad("Reading Railroad", 200, 25, 100)
pennsylvania_rr = Railroad("Pennsylvania Railroad", 200, 25, 100)
b_and_o = Railroad("B. & O. Railroad", 200, 25, 100)
short_line = Railroad("Short Line", 200, 25, 100)
electric = Utilites("Electric Company", 150, 4, 75)
water = Utilites("Water Works", 150, 4, 75)
go = Special_Cases("GO")
community_chest = Special_Cases("Community Chest")
jail = Special_Cases("Jail")
free = Special_Cases("Free Parking")
go_to_jail = Special_Cases("Go to Jail")
chance = Special_Cases("Chance")
income_tax = Special_Cases("Income Tax")
luxury_tax = Special_Cases("Luxury Tax")

board_positions = [
    go,
    mediterranean,
    community_chest,      # Community Chest 1
    baltic,
    income_tax,
    reading,
    oriental,
    chance,               # Chance 1
    vermont,
    connecticut,
    jail,                 # Just Visiting / In Jail
    stcharles,
    electric,
    states,
    virginia,
    pennsylvania_rr,
    stjames,
    community_chest,      # Community Chest 2
    tennessee,
    new_york,
    free,                 # Free Parking
    kentucky,
    chance,               # Chance 2
    indiana,
    illinois,
    b_and_o,
    atlantic,
    ventnor,
    water,
    marvin_gardens,
    go_to_jail,
    pacific,
    north_carolina,
    community_chest,      # Community Chest 3
    pennsylvania_ave,
    short_line,
    chance,               # Chance 3
    park,
    luxury_tax,
    boardwalk
]


print("Starting properties available: " + str(len(purchasable_properties)))

#This loop IS the game.
for x in range(1):
    for player in all_players:
        print(repr(player) + ' ' + turn(player, roll_dice())) 
        #turn(player_one, roll_dice())
        #print(repr(player) + ' owns ' + str(player.owned_properties))
        purchase_property(player)
        rent(player)
        #print(repr(player) + ' now owns ' + str(player.owned_properties))
    


print("Ending properties available: " + str(len(purchasable_properties)))
