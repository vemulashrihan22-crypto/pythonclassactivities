buying_price=int(input( "buying price="))
selling_price=int(input( "selling price="))
if buying_price>selling_price:
    print("loss")
    print("loss amount=",buying_price-selling_price)
elif buying_price<selling_price:
    print("gain")
    print("gained amount",buying_price-selling_price)
elif buying_price==selling_price:
    print("no profit no loss")
    

