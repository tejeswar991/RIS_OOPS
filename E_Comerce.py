class Cart:
    def __init__(self):
        self.items = {}
        self.price_details = {"T-Shirts": 400,"Pants":1000}
    # Adding Item into Cart
    def add_items(self,item_name,quantity):
        self.items[item_name] = quantity
    # Removing Item from Cart
    def remove_item(self,item_name):
        del self.items[item_name]
    # Update quantity of an Item
    def update_quantity(self,item_name,quantity):
        self.items[item_name] = quantity
    # Price of items in Cart
    def get_total_price(self):
        total =0
        for item_name,quantity in self.items.items():
            total += self.price_details[item_name] * quantity
        return total
    # Print Items in Dictionary
    def get_items(self):
        print(self.items)

cart_obj = Cart()
cart_obj.add_items("T-Shirts",10)
cart_obj.get_items()
cart_obj.add_items("Pants",5)
cart_obj.get_items()
cart_obj.remove_item("T-Shirts")
cart_obj.get_items()
cart_obj.update_quantity("Pants",20)
cart_obj.get_items()
print(cart_obj.get_total_price())