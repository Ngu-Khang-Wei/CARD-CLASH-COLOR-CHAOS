from card import Card
from constants import Constants
from data_structures.array_sorted_list import ArraySortedList


class Player:
    """
    Player class to store the player details
    """
    def __init__(self, name: str, position: int) -> None:
        """
        Constructor for the Player class

        Args:
            name (str): The name of the player
            position (int): The position of the player

        Returns:
            None

        Complexity:
            Best Case Complexity: O(N) - Where N is the number of cards given to a player 
                                         when the game is initialized. This is because 
                                         ArrayR __init__ function has a for loop that will 
                                         loop N times when hand is created.

            Worst Case Complexity: O(N) - Where N is the number of cards given to a player 
                                         when the game is initialized. This is because 
                                         ArrayR __init__ function has a for loop that will 
                                         loop N times when hand is created.
        """
        self.name = name
        self.position = position
        self.hand = ArraySortedList(Constants.NUM_CARDS_AT_INIT)

    def add_card(self, card: Card) -> None:
        """
        Method to add a card to the player's hand

        Args:
            card (Card): The card to be added to the player's hand

        Returns:
            None

        Complexity:
            Best Case Complexity: O(log N) - Where N is the number of cards in the player 
            hand and the card received is added to the next available slot in the player hand. 
            Shifting does not occur since the card is added to the end. Log N due to binary search.

            Worst Case Complexity: O(N) - Where N is the number of cards in the player 
            hand and the card received is inserted into the first index of the player hand. This
            can only happen when the rest of the cards are shifted right. Whether resizing happens 
            or not, the worst case complexity remains O(N).
        """
        self.hand.add(card)

    def play_card(self, index: int) -> Card:
        """
        Method to play a card from the player's hand

        Args:
            index (int): The index of the card to be played

        Returns:
            Card: The card at the given index from the player's hand

        Complexity:
            Best Case Complexity: O(1) - This happens when the last card of the player hand is played,
                                         so shifting does not occur.

            Worst Case Complexity: O(N) - Where N is the number of cards in the player hand and the card 
            played is the very first card of the player hand. The rest of the cards are shifted left.
        """
        return self.hand.delete_at_index(index)

    def __len__(self) -> int:
        """
        Method to get the number of cards in the player's hand

        Args:
            None

        Returns:
            int: The number of cards in the player's hand

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return len(self.hand)

    def __getitem__(self, index: int) -> Card:
        """
        Method to get the card at the given index from the player's hand

        Args:
            index (int): The index of the card to be fetched

        Returns:
            Card: The card at the given index from the player's hand

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self.hand[index]
    
    

