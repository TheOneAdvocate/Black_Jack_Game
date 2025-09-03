import random

suits = ('Hearts', 'Diamonds', 'Spades', 'Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {
    'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 
    'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 
    'Ten': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 
    'Ace': [1, 11]
    }

class Card:
    '''
    This class outlines the structure of the card.  There are only standard cards - no Jokers.
    '''
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = values[rank]
    
    def __str__(self):
        # On string call return for example, 'Ace of Spades'
        return f'{self.rank} of {self.suit}'

class Deck:
    def __init__(self):
        self.all_cards = []
        for suit in suits:
            for rank in ranks:
                self.all_cards.append(Card(suit,rank))
    
    def shuffle(self):
        random.shuffle(self.all_cards)
    
    def deal_one(self):
        return self.all_cards.pop()
        
class Player:
    def __init__(self, name: str, money: int):
        self.name = name
        self.money = money
        # A new player starts with no cards
        self.hand = []
    
    def add_cards(self, new_cards):
        '''
        Function that allows cards to be added to player's hands.
        If more than one new card, i.e. list, then extend() function is used.
        Otherwise append() function is used.
        '''
        if type(new_cards) == type([]):
            self.hand.extend(new_cards)
        else:
            self.hand.append(new_cards)
            
    def new_round(self):
        self.hand = []
        
    def bet(self, amount: int):
        '''
        Function that allows player to bet.  Returns true/false flag depending on whether bet is completed.
        Bets are not allowed if toal exceeds available money.
        '''
        if amount <= self.money:
            self.money -= amount
            print(f'Player {self.name} bet {amount}')
            return True
        else:
            print('Inadequate funds')
            return False
        
    def __str__(self):
        return f'{self.name}\tAvailable funds: {self.money}\t {self.hand}'
    
    def display_hand(self):
        pass
    