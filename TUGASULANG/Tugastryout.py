
#DECOOOO
deco = "|" #I give up bye
BOLD = '\033[1m'
END  = '\033[0m'
#DECOOOOO


print("="*44)
print(f'{"VENDING MACHINE": ^44}')
class drinks():
    def __init__(self, k, brand, price):
        self.k      = k
        self.brand  = brand
        self.price  = price

menu ={
    drinks('A', "Aqua", 3000),
    drinks('B', "Pucuk", 5000),
    drinks('C', "Fanta", 7000),
    drinks('D', "Indomilk", 7500),
    drinks('E', "Nescafe", 10000),
}


print("="*44)
for drinks in menu:
    print(f"    | {drinks.k} | {drinks.brand.rjust(10)} -> {str(drinks.price).rjust(7)} {deco.rjust(10)}")

#DECO
print("="*44)
print(f'{"VENDING MACHINE": ^44}')
print("="*44)
#DECO

print(f"Thirsty? GO buy yourself some drink ><!!!")

#TOP UPPPP
ecoin = 0
def top_up(current_balance):
    print("="*44)
    print(f"Current Balance: {current_balance}")
    amount = float(input("Insert amount to top up: "))
    return current_balance + amount

if ecoin ==0:
    print(f"OH no you can't buy anything YET TnT")
    print("="*44)
    print(f"You need ecoin to buy drinks here")
    print("currently you have:")
    print(f"{ecoin :-^19}")

    while True:
        answerA3 = input("Would you like to do a top up? (y/n): ")

        if answerA3 == 'y':
            print("Nice! Let's get started.")
            break  
        
        print("Too bad brokie, you can't buy anything haha!")
        print("Let's try again!")
        print("yes I'm forcing you to do a top up >U<")


print("="*44)
answertop = float(input(f"Insert amount       : "))
ecoin += answertop
print(f"Your e-coin is now {ecoin}")
ecoinA = ecoin

#buy
shopping_cart = []
total         = 0
go            = True

while go:
    print("="*44)
    answerA1 = input("BUY? (y/n)     : ").lower()
    
    if answerA1 == 'n':
        while True:
            print("DANG That's too bad twin")
            print("is bro a brokie?")
            print("ARE YOU SURE you want to leave?")
            answerD1 = input("(y/n) : ").lower()
            if answerD1 == 'y':
                print("Goodbye!")
                go = False 
                break
            elif answerD1 == 'n':
                break 
        continue 

    while True:
        answerA2 = input("PICK (A-E)     : ").upper()
        match = [x for x in menu if x.k == answerA2]
        
        if not match:
            print(" Invalid code! Please pick A-E.")
            continue
            
        item = match[0]
        print("Making sure, do you want to buy the item below?")
        print(f"{item.brand:-^19}")
        rusure = input("Are you sure? (y/n) : ").lower()
        print("-"*44)
        
        if rusure == 'y':
            shopping_cart.append(item)
            total += item.price
            ecoin -= item.price
            print("Added!!!!!!!!!! Your current total is:")
            print(f"{total:-^19}")
            print("Your ecoin is now")
            print(f"{ecoin:-^19}")
            print("="*44)
            if ecoin <= total :
                print("Let's top up first")
                print("u kinda broke TnT")
                print(f"you only have {ecoin} you need atleast{item.price}")
                ecoin = top_up(ecoin)
                print("because you have to top up mid way we need you to buy another drink >3<")
                break
            
           
        
        
        add_more = input("Add anything else? (y/n) : ").lower()
        if add_more == 'n':
            if ecoin <= total :
                print("Let's top up first")
                print("u kinda broke TnT")
                print(f"you only have {ecoin} you need atleast{item.price}")
                ecoin = top_up(ecoin)
                continue
            print("="*44)
            print(f"{BOLD}RECEIPT{END}")
            print("Items in your cart:")
            for item in shopping_cart:
                print(f"- {item.brand.rjust(10)} : {str(item.price).rjust(10)}")
            print("FINAL TOTAL================================================")
            print(f"{total:-^ 19}")
            print("THANKS FOR THE PURCHASE!!!")
            print("Your ecoin was-------------")
            print(f"{ecoinA:-^ 19}")
            print("Your current ecoin is------")
            print(f"{ecoin:-^ 19}")
            print("kindly please don't come back :D")
            print("="*44)
            go = False
            break









