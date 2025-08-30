from __future__ import annotations
from enum import auto, IntEnum

class CardColor(IntEnum):
    """
    Enum class for the color of the card
    """
    RED = 0
    BLUE = auto()
    GREEN = auto()
    YELLOW = auto()
    CRAZY = auto()


class CardLabel(IntEnum):
    """
    Enum class for the value of the card
    """
    ZERO = 0
    ONE = auto()
    TWO = auto()
    THREE = auto()
    FOUR = auto()
    FIVE = auto()
    SIX = auto()
    SEVEN = auto()
    EIGHT = auto()
    NINE = auto()
    SKIP = auto()
    REVERSE = auto()
    DRAW_TWO = auto()
    CRAZY = auto()
    DRAW_FOUR = auto()


class Card:
    def __init__(self, color: CardColor, label: CardLabel) -> None:
        """
        Constructor for the Card class

        Args:
            color (CardColor): The color of the card
            label (CardLabel): The label of the card

        Returns:
            None

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        self.color = color
        self.label = label

    def get_color(self) -> CardColor:
        """
        Method to return the color of the card

        Args:
            None

        Returns:
            CardColor - The color of the card

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self.color
    
    def get_label(self) -> CardLabel:
        """
        Method to return the label of the card

        Args:
            None

        Returns:
            CardLabel - The label of the card

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
        return self.label    
    
    def __lt__(self, other: Card) -> bool:
        """
        Method to compare a card object with another card object based on their color and label

        Args:
            other (Card): The card to compare against

        Returns:
            bool - Whether a card is "less than" another card

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """
    
        if self.color != other.color:
            return self.color < other.color
        elif self.label != other.label:
            return self.label < other.label
        return False
    
    def __le__(self, other: Card) -> bool:
        """
        Method to compare a card object with another card object based on their color and label

        Args:
            other (Card): The card to compare against

        Returns:
            bool - Whether a card is "less than or equal to" another card

        Complexity:
            Best Case Complexity: O(1)
            Worst Case Complexity: O(1)
        """

        return self.color <= other.color



