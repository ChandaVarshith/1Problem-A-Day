class Cashier:
    
    n, discount = 0, 0
    products, prices = [], []
    price_map = defaultdict(int)
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.cur = self.n
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0.0
        self.cur -= 1

        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]
        
        if self.cur == 0:
            self.cur = self.n
            return bill * ((100 - self.discount) / 100)
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)