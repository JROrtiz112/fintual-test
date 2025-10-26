# Before we start the code, here's the conversation with an LLM:
# https://chatgpt.com/share/68fe32bd-3300-8004-84fd-fb60ef7d6906
# the conversation was only about the context of stocks and portfolios for a better comprehension of the test

import random

class Stock:
    def __init__(self, name, shares, desired_percentage):
        self.name = name
        self.shares = shares
        self.desired_percentage = desired_percentage

        def currentPrice(self):
            # Random but in a real environment should be an API call using requests
            return random.random()
        
        def calculateStockValue(self):
            return self.currentPrice() * self.shares

class Portfolio:
    def __init__(self, stocks=[]):
        self.stocks = stocks
        self.allocated_stocks = self.setAllocatedStocks(self.getPercentages())
        
        def portfolioValue(self):
            total = sum(stock.calculateStockValue() for stock in self.stocks)
            return total
        
        def setAllocatedStocks(self, allocatedStocks):
            result = []
            for stock in allocatedStocks:
                result.append(str(stock[1] + '% ' + stock[0]))
            return self.allocated_stocks
        
        def getPercentages(self):
            percentages = []
            total = self.portfolioValue()
            for stock in self.stocks:
                actualSharePercentage = (stock.calculateStockValue()/total) * 100

                # The idea is to let the user know if their stock is above or below the desired percentage
                # of the portfolio by telling them the actual percentage vs the desired one.
                percentages.append((stock.name, actualSharePercentage, stock.desired_percentage))
            return percentages
        
        #this will only tell which stocks should be bought and which ones should be sold
        def portfolioRebalance(self):
            sell = []
            buy = []
            allocated_stocks = self.getPercentages()

            #In order to keep the collection up to date
            self.setAllocatedStocks(allocated_stocks)
            for stock in allocated_stocks:
                if stock[1] > stock[2]:
                    sell.append((stock[0]))
                elif stock[1] < stock[2]:
                    buy.append(stock[0])
                else:
                    pass
            return {
                "sell": sell,
                "buy": buy
            }

        
