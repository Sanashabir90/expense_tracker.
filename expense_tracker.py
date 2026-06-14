import sys

def main():
    # ANSI Colors
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    RESET = "\033[0m"

    expenses = []
    
    print(f"\n{CYAN}========================================")
    print(f"   💰 PERSONAL EXPENSE TRACKER (v1.0)")
    print(f"========================================{RESET}")

    while True:
        print(f"\n{YELLOW}1.{RESET} Add Expense")
        print(f"{YELLOW}2.{RESET} View Total Expenses")
        print(f"{YELLOW}3.{RESET} Exit")
        
        choice = input(f"\n{CYAN}>> Select an option (1-3): {RESET}")

        if choice == '1':
            item = input("Enter expense name (e.g., Food): ")
            try:
                amount = float(input("Enter amount: "))
                expenses.append({"item": item, "amount": amount})
                print(f"{GREEN}✅ Expense added!{RESET}")
            except ValueError:
                print(f"{RED}⚠️ Invalid amount! Please enter a number.{RESET}")
            
        elif choice == '2':
            print(f"\n{CYAN}--- EXPENSE SUMMARY ---{RESET}")
            if not expenses:
                print(f"{RED} ( No expenses recorded ) {RESET}")
            else:
                total = 0
                for exp in expenses:
                    print(f"- {exp['item']}: ${exp['amount']:.2f}")
                    total += exp['amount']
                print(f"{GREEN}--------------------------")
                print(f"TOTAL: ${total:.2f}{RESET}")
            
        elif choice == '3':
            print(f"{YELLOW}👋 Exiting Expense Tracker. Goodbye!{RESET}")
            sys.exit()
            
        else:
            print(f"{RED}⚠️ Invalid choice!{RESET}")

if __name__ == "__main__":
    main()