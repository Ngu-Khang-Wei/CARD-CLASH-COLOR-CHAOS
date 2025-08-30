from data_structures.referential_array import ArrayR
from player import Player
from card import CardColor, CardLabel, Card
from random_gen import RandomGen
from constants import Constants
from customconstants import CustomConstants
from data_structures.stack_adt import ArrayStack
from data_structures.queue_adt import CircularQueue

class Game:
    """
    Game class to play the game
    """
    def __init__(self) -> None:
        """
        Constructor for the Game class

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of cards in the deck. This is because 
                                         ArrayR __init__ function has a for loop that will loop N times 
                                         when draw pile and discard pile is created. Number of players is
                                         not taken into account because the number of cards in the deck
                                         must be greater than the number of players.

            Worst Case Complexity: O(N) - Where N is the number of cards in the deck. This is because 
                                         ArrayR __init__ function has a for loop that will loop N times 
                                         when draw pile and discard pile is created. Number of players is
                                         not taken into account because the number of cards in the deck
                                         must be greater than the number of players.

        """
        self.players = CircularQueue(Constants.MAX_PLAYERS)
        self.draw_pile = ArrayStack(Constants.DECK_SIZE)
        self.discard_pile = ArrayStack(Constants.DECK_SIZE)
        self.current_player = None
        self.current_color = None
        self.current_label = None

    def generate_cards(self) -> ArrayR[Card]:
        """
        Method to generate the cards for the game

        Args:
            None

        Returns:
            ArrayR[Card]: The array of Card objects generated

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of cards in the deck.
            Worst Case Complexity: O(N) - Where N is the number of cards in the deck.
        """
        list_of_cards: ArrayR[Card] = ArrayR(Constants.DECK_SIZE)
        idx: int = 0

        for color in CardColor:
            if color != CardColor.CRAZY:
                # Generate 4 sets of cards from 0 to 9 for each color
                for i in range(10):
                    list_of_cards[idx] = Card(color, CardLabel(i))
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel(i))
                    idx += 1

                # Generate 2 of each special card for each color
                for i in range(2):
                    list_of_cards[idx] = Card(color, CardLabel.SKIP)
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel.REVERSE)
                    idx += 1
                    list_of_cards[idx] = Card(color, CardLabel.DRAW_TWO)
                    idx += 1
            else:
                # Generate the crazy and crazy draw 4 cards
                for i in range(4):
                    list_of_cards[idx] = Card(CardColor.CRAZY, CardLabel.CRAZY)
                    idx += 1
                    list_of_cards[idx] = Card(CardColor.CRAZY, CardLabel.DRAW_FOUR)
                    idx += 1

                # Randomly shuffle the cards
                RandomGen.random_shuffle(list_of_cards)

                return list_of_cards

    def initialise_game(self, players: ArrayR[Player]) -> None:
        """
        Method to initialise the game

        Args:
            players (ArrayR[Player]): The array of players

        Returns:
            None

        Complexity:
            Best Case Complexity: O(L + N * M * log N) - Where L is the number of cards 
            in the deck, M is the number of players and N is the number of cards a player 
            receives at the start of the game. L is included because the deck size can largely 
            surpass N * M * log N. Log N if we assume the cards are always added to the next 
            available slot in the player hand and shifting does not occur, only binary search.

            Worst Case Complexity: O(L + M * N^2) - Where L is the number of cards in the deck,
            M is the number of players and N is the number of cards a player receives at the start 
            of the game. This happens when the cards are always inserted into the first index of
            the player hand, so the other cards have to be shifted right.
        """
        # Transfer the players into the circular queue
        for player_index in range(len(players)):
            self.players.append(players[player_index])

        card_deck = self.generate_cards()
        card_index = CustomConstants.ZERO

        # Give cards to each player
        while card_index < Constants.NUM_CARDS_AT_INIT * len(self.players):
            self.players.peek().add_card(card_deck[card_index])
            self.players.append(self.players.serve())
            card_index += 1
        
        # The remaining cards are pushed into the draw pile
        while card_index < len(card_deck):
            self.draw_pile.push(card_deck[card_index])
            card_index += 1

        # The top card of the discard_pile should be a number card
        while (self.draw_pile.peek()).get_color() == CardColor.CRAZY or (self.draw_pile.peek()).get_label() > CardLabel.NINE:
            self.discard_pile.push(self.draw_pile.pop())

        self.discard_pile.push(self.draw_pile.pop())
        self.current_color = (self.discard_pile.peek()).get_color()
        self.current_label = (self.discard_pile.peek()).get_label()


    def crazy_play(self, card: Card) -> None:
        """
        Method to play a crazy card

        Args:
            card (Card): The card to be played

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1) - This occurs when the input card is not a draw four card, 
                                         so drawing does not happen.

            Worst Case Complexity: O(N) - Where N is the number of cards in the deck and the card
            played is a draw four card. This occurs when the draw pile is empty and a refill is required,
            so all the cards need to be accessed.
        """
        self.discard_pile.push(card)
        self.current_color = CardColor(RandomGen.randint(0,3))
        # Only execute if draw four card is obtained
        if card.get_label() == CardLabel.DRAW_FOUR:
            next_player = self.next_player()
            for _ in range(CustomConstants.DRAW_FOUR):
                self.draw_card(next_player, CustomConstants.CANNOT_PLAY_CARD)
            self.play_skip()

    def play_reverse(self) -> None:
        """
        Method to play a reverse card

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of players. This is because N 
                                         players are served and appended to the players queue.
            Worst Case Complexity: O(N) - Where N is the number of players. This is because N 
                                         players are served and appended to the players queue.
        """

        temp_stack = ArrayStack(len(self.players))
        while not self.players.is_empty():
            temp_stack.push(self.players.serve())

        # The arrangement is reversed after popping out from stack
        while not temp_stack.is_empty():
            self.players.append(temp_stack.pop())

    def play_skip(self) -> None:
        """
        Method to play a skip card

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        self.players.append(self.players.serve())
        
    def draw_card(self, player: Player, playing: bool) -> Card | None:
        """
        Method to draw a card from the deck

        Args:
            player (Player): The player who is drawing the card
            playing (bool): A boolean indicating if the player is able to play the card

        Returns:
            Card - When drawing a playable card, other return None

        Complexity:
            Best Case Complexity: O(1) - When the draw pile is not empty so there is no need to refill.
            Worst Case Complexity: O(N) - Where N is the number of cards in the deck. This occurs when 
            the draw pile is empty and a refill is required, so all the cards need to be accessed.
        """
        # Only refill if draw pile is empty
        if self.draw_pile.is_empty():
            self.refill_draw_pile()

        card_drawn = self.draw_pile.pop()
        if playing and (card_drawn.get_color() == self.current_color or 
                        card_drawn.get_label() == self.current_label or
                        card_drawn.get_color() == CardColor.CRAZY):
            return card_drawn
        else:
            player.add_card(card_drawn)

    def next_player(self) -> Player:
        """
        Method to get the next player

        Args:
            None

        Returns:
            Player: The next player

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self.players.peek()
        

    def play_game(self) -> Player:
        """
        Method to play the game

        Args:
            None

        Returns:
            Player: The winner of the game
        """
        # Loops until a winner is found
        while True:
            # Increments the player pointer
            self.current_player = self.players.serve()
            self.players.append(self.current_player)

            card_played = None

            for card_index in range(len(self.current_player)): 
                if self.current_player[card_index].get_color() == self.current_color or \
                    self.current_player[card_index].get_label() == self.current_label or \
                    self.current_player[card_index].get_color() == CardColor.CRAZY:
                    card_played = self.current_player.play_card(card_index)
                    break

            # Check if the card is playable
            if card_played:
                self.process_card_played(card_played)
            else:
                # if not, draw one and check again
                card_drawn = self.draw_card(self.current_player, CustomConstants.CAN_PLAY_CARD) 
                # if can play, play it otherwise it is added to the player hand
                if card_drawn:
                    self.process_card_played(card_drawn)

            if len(self.current_player) == 0:
                return self.current_player
            
  
    def refill_draw_pile(self) -> None:
        """
        Method to refill the draw pile when there are no cards left

        Args:
            None

        Returns:
            None

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of cards in the deck. This is 
            because all the cards in the discard pile except for the top card needs to be
            removed, shuffled and added into the empty draw pile. 

            Worst Case Complexity: O(N) - Where N is the number of cards in the deck. This is 
            because all the cards in the discard pile except for the top card needs to be
            removed, shuffled and added into the empty draw pile. 
        """        
        temp_card = self.discard_pile.pop()
        discard_pile_size = len(self.discard_pile)
        deck_to_be_shuffled = ArrayR(discard_pile_size)

        for index in range(discard_pile_size):
            deck_to_be_shuffled[index] = self.discard_pile.pop()

        RandomGen.random_shuffle(deck_to_be_shuffled)

        # After shuffling, the cards are added back to the draw pile
        for index in range(discard_pile_size):
            self.draw_pile.push(deck_to_be_shuffled[index])

        self.discard_pile.push(temp_card)    

    def process_card_played(self, card_played : Card) -> None:
        """
        Method to play the game

        Args:
            card_played (Card): The card played

        Returns:
            None
        """        

        # check if it is a crazy card played
        if card_played.get_color() == CardColor.CRAZY:
            self.crazy_play(card_played) 
        else:
            self.discard_pile.push(card_played)
            if card_played.get_label() == CardLabel.SKIP:
                self.play_skip() 
            elif card_played.get_label() == CardLabel.REVERSE:
                self.play_reverse() 
                self.play_skip()
            elif card_played.get_label() == CardLabel.DRAW_TWO:
                next_player = self.next_player()
                self.draw_card(next_player, CustomConstants.CANNOT_PLAY_CARD)
                self.draw_card(next_player, CustomConstants.CANNOT_PLAY_CARD)
                self.play_skip()
            self.current_color = self.discard_pile.peek().get_color()
        self.current_label = self.discard_pile.peek().get_label()

def test_case():
    players: ArrayR[Player] = ArrayR(4)
    players[0] = Player("Alice", 0)
    players[1] = Player("Bob", 1)
    players[2] = Player("Charlie", 2)
    players[3] = Player("David", 3)
    Constants.DECK_SIZE = 112
    g: Game = Game()
    g.initialise_game(players)
    winner: Player = g.play_game()
    print(f"Winner is {winner.name}")

if __name__ == '__main__':
    test_case()

