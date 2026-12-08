# pylint: disable=missing-docstring

from itertools import count

# CLI = Command Line Interface
from utils import Cli


class VickreyAuction():

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def play(self):
        # Input opening bid
        self.cli.display('Started auction of type: Vickrey')
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")

        # Input bidders
        bidders = []
        bids=[]
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")

        # Collect bids
        standing_bid = opening_bid
        winner = None
        for bidder in bidders:
            bid = self.cli.prompt(
                f"Opening bid is {opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            bids.append(bid)

        i1, i2 = None, None
        for i, x in enumerate(bids):
            if i1 is None or x > bids[i1]:
                i2, i1 = i1, i
            elif x != bids[i1] and (i2 is None or x > bids[i2]):
                i2 = i
        if i2 is None:
            raise ValueError("Tous les éléments sont égaux")

        winner=bidders[i1]
        standing_bid=bids[i2]

        # Display winner
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")


if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()
