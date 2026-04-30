#Define menu list and price

menu = {
    'Pizza':80,
    'Burger':50,
    'Pasta':40,
    'Coffee':60,
    'Sandwich':50,
    
}

#Greet

print('Welcome to OMKAR Restaurant')
print('Pizza: Rs80\nBurger: Rs50\nPasta: Rs40\nCoffee: Rs60\nSandwich: Rs50')

order_total = 0

item_1 = input('Enter the name of item you want to order = ')
if item_1 in menu:
    order_total += menu[item_1]
    print(f'Your item {item_1} has been added to your order')

else:
    print(f'Ordered item {item_1} is not avaialable yet!')


another_order = input('Do you want to add another item?  (YES/NO)')
if another_order == 'YES':
    item_2 = input('Enter the name of second item = ')
    if item_2 in menu:
        order_total += menu[item_2]
        print(f'Item {item_2} has been added to order')
    else:
        print(f'Ordered item {item_2} is not avaialable!')

print(f'The total amount of items to payss is {order_total}')

