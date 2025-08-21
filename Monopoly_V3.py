import random
import csv

class Properties():
    def __init__(self, name, cost, rent, one_house, two_house, three_house, four_house, hotel, mortgage, color = 'TEMP'):
        self.name = name
        self.cost = cost
        self.owned = False
        self.rent = rent
        self.one_house = one_house
        self.two_house = two_house
        self.three_house = three_house
        self.four_house = four_house
        self.hotel = hotel
        self.mortgage = mortgage
        self.color = color
    def __repr__(self):
        return self.name

class Railroad():
    def __init__(self, name, cost, rent,  mortgage):
        self.name = name
        self.cost = cost
        self.owned = False
        self.rent = rent    
        self.mortgage = mortgage
    def __repr__(self):
        return self.name

class Utilites():
    def __init__(self, name, cost, rent,  mortgage):
        self.name = name
        self.cost = cost
        self.owned = False
        self.rent = rent    
        self.mortgage = mortgage
    def __repr__(self):
        return self.name

class Special_Cases():
    def __init__(self, name):
        self.name = name
        self.owned = True #this is so that these spaces can't be purchased and to skip them in rent calculations, there may be a better way
    def __repr__(self):
        return self.name
      
class Player():
    def __init__(self, name, position = 0, bank_account = 1500):
        self.name = name
        self.position = position
        self.bank_account = bank_account
        self.owned_properties = []
        self.times_around_board = 0
        self.bankrupt = False
        self.jailed = False
        self.turns_in_jail = 0
        self.property_values = 0
        self.action = []
    def __repr__(self):
        return self.name
    def player_reset(self):
        self.position = 0
        self.bank_account = 1500
        self.owned_properties = []
        self.times_around_board = 0
        self.bankrupt = False
        self.jailed = False
        self.turns_in_jail = 0
        self.property_values = 0
        self.action = []


mediterranean = Properties("Mediterranean Avenue", 60, 2, 10, 30, 90, 160, 250, 30, "Brown")
baltic = Properties("Baltic Avenue", 60, 4, 20, 60, 180, 320, 450, 30, "Brown")
oriental = Properties("Oriental Avenue", 100, 6, 30, 90, 270, 400, 550, 50, "Light Blue")
vermont = Properties("Vermont Avenue", 100, 6, 30, 90, 270, 400, 550, 50, "Light Blue")
connecticut = Properties("Connecticut Avenue", 120, 8, 40, 100, 300, 450, 600, 60, "Light Blue")
stcharles = Properties("St. Charles Place", 140, 10, 50, 150, 450, 625, 750, 70, "Pink")
states = Properties("States Avenue", 140, 10, 50, 150, 450, 625, 750, 70, "Pink")
virginia = Properties("Virginia Avenue", 160, 12, 60, 180, 500, 700, 900, 80, "Pink")
stjames = Properties("St. James Place", 180, 14, 70, 200, 550, 750, 950, 90, "Orange")
tennessee = Properties("Tennessee Avenue", 180, 14, 70, 200, 550, 750, 950, 90, "Orange")
new_york = Properties("New York Avenue", 200, 16, 80, 220, 600, 800, 1000, 100, "Orange")
kentucky = Properties("Kentucky Avenue", 220, 18, 90, 250, 700, 875, 1050, 110, "Red")
indiana = Properties("Indiana Avenue", 220, 18, 90, 250, 700, 875, 1050, 110, "Red")
illinois = Properties("Illinois Avenue", 240, 20, 100, 300, 750, 925, 1100, 120, "Red")
atlantic = Properties("Atlantic Avenue", 260, 22, 110, 330, 800, 975, 1150, 130, "Yellow")
ventnor = Properties("Ventnor Avenue", 260, 22, 110, 330, 800, 975, 1150, 130, "Yellow")
marvin_gardens = Properties("Marvin Gardens", 280, 24, 120, 360, 850, 1025, 1200, 140, "Yellow")
pacific = Properties("Pacific Avenue", 300, 26, 130, 390, 900, 1100, 1275, 150, "Green")
north_carolina = Properties("North Carolina Avenue", 300, 26, 130, 390, 900, 1100, 1275, 150, "Green")
pennsylvania_ave = Properties("Pennsylvania Avenue", 320, 28, 150, 450, 1000, 1200, 1400, 160, "Green")
park = Properties("Park Place", 350, 35, 175, 500, 1100, 1300, 1500, 175, "Dark Blue")
boardwalk = Properties("Boardwalk", 400, 50, 200, 600, 1400, 1700, 2000, 200, "Dark Blue")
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

player_one = Player('Player One')
player_two = Player('Player Two')
player_three = Player('Player Three')
player_four = Player('Player Four')
all_players = [player_one, player_two, player_three, player_four]

monopoly_board = [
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

def turn(player: Player, dice):
    '''
    this function takes the player and a dice roll to determine the position on the board

    It definitely does more than that now... I need to update this description and maybe break it up into multiple functions.
    '''
    if player.jailed is False: #If player is not in jail, player position is advanced to the next position.
        player.position += dice[1]

    elif player.jailed: #If the player is in jail, position will not be advanced. A counter will be advanced to prevent player from being in jail more than 3 turns. If the dice roll is doubles player leaves jail.
        player.turns_in_jail += 1
        player.action.append('jailed') 
        if player.turns_in_jail == 3:
            player.jailed = False
            player.turns_in_jail = 0
            player.action.append('left_jail_turns')
        if dice[0] is True:
            player.jailed = False
            player.action.append('left_jail_doubles')

    if player.position > 39: #If the position is over 39 (because of 0 index) subtract 40 so the position is within the monopoly board.
        player.position -= 40
        print(repr(player) + " Passed GO!\n" + repr(player) + "'s bank account was: " + str(player.bank_account))
        player.action.append('passed_go')
        player.bank_account += 200
        print(repr(player) + "'s bank account is now: " + str(player.bank_account))
        player.times_around_board += 1

    if player.position == 30: #Position 30 is Go to Jail.
        player.jailed = True
        player.action.append('go_to_jail')
        player.action.append('jailed')
        player.position = 10

    if player.position == 4: #Position 4 is income tax
        player.bank_account -= 200
        print('----------' + repr(player) + ' payed income tax----------')
        player.action.append('income_tax')
    if player.position == 38: #Position 38 is luxury tax
        player.bank_account -= 100
        print('----------' + repr(player) + ' payed luxury tax----------')
        player.action.append('luxury_tax')
            
    return monopoly_board[player.position]

def purchase_property(player):
    if not isinstance(monopoly_board[player.position], Special_Cases) and monopoly_board[player.position].owned is False:
    #if type(monopoly_board[player.position]) != Special_Cases and monopoly_board[player.position].owned is False:
        if player.bank_account > monopoly_board[player.position].cost:
            player.owned_properties.append(monopoly_board[player.position])
            player.bank_account -= monopoly_board[player.position].cost 
            monopoly_board[player.position].owned = True
            print(repr(player) + " purchased: " + str(monopoly_board[player.position]))
            print(repr(player) + " has $" + str(player.bank_account) + " remaining in their bank account.")
            player.property_values += monopoly_board[player.position].cost
            player.action.append('purchase')

def rent(player):
    '''
    This function is meant to check if rent is owed and to who. IT IS CURRENTLY INCOMPLETE.
    '''
    if monopoly_board[player.position].owned is False: #checks if the property is not owned or if it is the current players
        print("This property is unowned")

    elif monopoly_board[player.position] in player.owned_properties:
        print(repr(player) + ' owns the property')
        player.action.append('owned_property')

    else:
        #this section searches through each players owned properties and charges rent/pays the appropriate players
        
        for each_player in all_players:#'each_player' is each individual player, it's a little confusing, should maybe rename temp variable.

            if monopoly_board[player.position] in each_player.owned_properties:

                if player == each_player: #Checks if the current player owns the property
                    continue

                else:
                    #print('-------------------' + repr(player) + ' bank acount before rent is: ' + str(player.bank_account) + '------------------------')
                    #print('-------------------' + repr(each_player) + ' bank acount before rent is : ' + str(each_player.bank_account) + '------------------------')
                    player.bank_account -= monopoly_board[player.position].rent 
                    each_player.bank_account += monopoly_board[player.position].rent
                    #print('-------------------' + repr(player) + ' bank acount is now: ' + str(player.bank_account) + '------------------------')
                    #print('-------------------' + repr(each_player) + ' bank acount is now: ' + str(each_player.bank_account) + '------------------------')
                    player.action.append('rent')

    if player.bank_account <= 0:
        player.bankrupt = True

number_of_games = int(input('How many games would you like to play? '))
number_of_rounds = int(input('How many rounds would you like each game to be? '))

turn_tracking = [['game_number', 'turn_number', 'player', 'position', 'action', 'bank_account_start_of_turn', 'bank_account_end_of_turn', 'value_of_player\'s_properties', 'properties_owned_by_player', 'times_around_board', 'in_jail']]
game_number = 0

for y in range (number_of_games): #This loop controls the number of games played.
    game_number += 1

    for x in range(number_of_rounds): #This loop controls the number of rounds per game.
        turn_number = x + 1

        for player in all_players:
            player.action = []
            acct_at_start_of_turn = player.bank_account
            
            if player.bank_account <= 0: # I think this should go somewhere else so I don't have to check this each time?
                player.bankrupt = True
            
            if player.bankrupt is True:
                player.action.append('BANKRUPT')
            
            else:
                turn(player, roll_dice())
                rent(player)
                purchase_property(player)

            turn_tracking.append([game_number, turn_number, player, monopoly_board[player.position], player.action, acct_at_start_of_turn, player.bank_account, player.property_values, str(player.owned_properties), player.times_around_board, player.jailed])
    
    '''Sets all players back to default values and all properties to back to unowned prior to starting the second game'''
    for player in all_players:
        player.player_reset()
    for tile in monopoly_board:
        if not isinstance(tile, Special_Cases):
            tile.owned = False
    

with open("monopoly.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(turn_tracking)
