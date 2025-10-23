a = str(input())
b = str(input())
c = str(input())
d = str(input())
cart0 =[]
#Taking input and create a cart
def update_cart(item, action, cart=list):
    '''Function that has the the ability to take input of the item to update a cart item with 3 actions add, has, remove and print according results like boolean or a new list agfter midification'''
    cart1 = []
    if action == 'add': # If the action is add we add the item to the list
        cart1.append(item)
        cart0.extend(cart1)
        print(cart0)
    elif action == 'has': # If the action is has we create new cart and check if the item is in cart
        cart2 = []
        print(item in cart2)
    elif action == 'remove': #If the action is remove we remove the item, if there's no that item there we pass
        try:
            cart0.remove(item)
            print(cart0)
        except:
            print(cart0)
update_cart(a,'add')
update_cart(b,'has')
update_cart(c,'add')
update_cart(d,'remove')
# Use function according to how the problem asks