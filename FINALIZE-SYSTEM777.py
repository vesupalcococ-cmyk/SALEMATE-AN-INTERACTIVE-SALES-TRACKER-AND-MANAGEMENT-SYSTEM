OWNER_USERNAME = "owner"
OWNER_PASSWORD = "12345"

coffee_names = ["Caramel Macchiato", "Spanish Latte", "Vanilla", "Cappucino", "Americano"]
coffee_stock = [30, 30, 30, 30, 30]
coffee_price = [25.0, 23.0, 25.0, 23.0, 30.0]

sales_dates = []
sales_items = []
sales_quantities = []
sales_amounts = []
sales_count = 0


program_running = True
while program_running == True:
    #LOG-IN START
    print("~~~~ SALEMATE LOGIN ~~~~")
    print("\n PLEASE ENTER YOUR LOG-IN CREDENTIALS. \n ")
    attempts = 3
    access_granted = False

    while attempts > 0:
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username == "owner" and password == "12345":
            print("\nLogin successful! Welcome to SaleMate!\n")
            access_granted = True
            attempts = 0
        else:
            attempts = attempts - 1
            print("Invalid credentials. Attempts left:", attempts)

    if access_granted == False:
        print("Access denied. Exiting program.")
        program_running = False
        break

    #MAIN MENU LOOP
    logout = False
    while logout == False:

        print("~~~~ SALEMATE SALES TRACKER ~~~~")
        print("1. Record Daily Sales")
        print("2. View Overall Sales")
        print("3. Revenue and Profit Analysis")
        print("4. Analyze Sales Trends")
        print("5. Logout")
        print("-------------------------------------")

        option = input("Select a number: ")
        # OPTION 1: RECORD DAILY SALES
        if option == "1":
            print("\n--- Record Daily Sales ---")
            print("No. | Coffee Name           | Stock | Price")
            print("-----------------------------------------------")

            index = 0
            number = 1
            while index < 5:
                print(f"{number:<3} | {coffee_names[index]:<20} | {coffee_stock[index]:<5} | ₱ {coffee_price[index]}")
                number = number + 1
                index = index + 1

            # date input
            while True:
                date = input("\nEnter Date (ex. 11-11-2025): ")
                date_valid = False
                dash = 0
                digit = 0

                for characters in date:
                    if characters == "-":
                        dash = dash + 1
                    else:
                        for date_digit in "0123456789":
                            if characters == date_digit:
                                digit = digit + 1
                if dash == 2 and digit == 8:
                    date_valid = True
                    break
                else:
                    print("Invalid date format! Try again.")

            # coffee selection
            valid = False
            while valid == False:
                coffee_num = input("Enter Coffee Number (1-5): ")

                if coffee_num >= "1" and coffee_num <= "5":
                    valid = True
                    coffee_index = int(coffee_num) - 1
                else:
                    print("Invalid number! Enter only 1-5.")

            # quantity input
            valid_qty = False
            while valid_qty == False:
                qty = input("Enter Quantity Sold: ")

                is_number = True
                for ch in qty:
                    if ch < '0' or ch > '9':
                        is_number = False

                if is_number == True and qty != "":
                    qty = int(qty)

                    if qty <= coffee_stock[coffee_index]:
                        valid_qty = True
                    else:
                        print("Not enough stock! Available:", coffee_stock[coffee_index])
                        back = input("Return to menu? (yes/no): ")

                        if back == "yes":
                            valid_qty = True
                            qty = -1
                else:
                    print("Invalid! Numbers only.")

                if qty != -1:
                    coffee_stock[coffee_index] = coffee_stock[coffee_index] - qty
                    amount = qty * coffee_price[coffee_index]

                    sales_dates.append(date)
                    sales_items.append(coffee_names[coffee_index])
                    sales_quantities.append(qty)
                    sales_amounts.append(amount)
                    sales_count = sales_count + 1

                    print("\n======== SALE RECEIPT ========")
                    print("On", date, "you sold", qty, "cup(s) of", coffee_names[coffee_index])
                    print("Total Amount: ₱", amount)
                    print("Remaining Stock:", coffee_stock[coffee_index])
                    print("===============================\n")

        # OPTION 2: VIEW OVERALL SALES
        elif option == "2":
            print("\n--- Overall Sales ---")

            if sales_count == 0:
                print("No sales recorded yet.\n")
            else:
                print("No. | Date | Item | Qty | Amount")
                print("-------------------------------------")

                i = 0
                counter = 1
                total_sales = 0

                while i < sales_count:
                    print(counter, " | ", sales_dates[i], " | ", sales_items[i], " | ", sales_quantities[i], " | ₱", sales_amounts[i])
                    total_sales = total_sales + sales_amounts[i]
                    i = i + 1
                    counter = counter + 1

                print("-------------------------------------")
                print("Total Sales Amount: ₱", total_sales, "\n")

        # OPTION 3: REVENUE & PROFIT
        elif option == "3":
            print("\n--- Revenue and Profit Analysis ---")

            valid_capital = False
            while valid_capital == False:
                capital = input("Enter total capital used: ₱")

                if capital == "":
                    print("Invalid! Capital cannot be empty.")
                else:
                    is_number = True
                    for c in capital:
                        if (c < '0' or c > '9') and c != '.':
                            is_number = False

                    if is_number == False:
                        print("Invalid! Numbers only.")
                    else:
                        capital = float(capital)
                        if capital == 0:
                            print("Invalid! Capital cannot be 0.")
                        else:
                            valid_capital = True

            total_sales = 0
            i = 0
            while i < sales_count:
                total_sales = total_sales + sales_amounts[i]
                i = i + 1

            profit = total_sales - capital

            print("Total Sales: ₱", total_sales)
            print("Capital: ₱", capital)

            if profit > 0:
                print("Profit: ₱", profit, "\n")
            elif profit == 0:
                print("Break-even.\n")
            else:
                print("Loss: ₱", (profit * -1), "\n")

        # OPTION 4: SALES TRENDS
        elif option == "4":
            print("\n--- Sales Trends ---")

            if sales_count == 0:
                print("No data for analysis.\n")
            else:
                totals = [0, 0, 0, 0, 0]
                i = 0
                while i < sales_count:
                    item = sales_items[i]
                    j = 0
                    while j < 5:
                        if item == coffee_names[j]:
                            totals[j] = totals[j] + sales_quantities[i]
                        j = j + 1
                    i = i + 1

                best_qty = -1
                low_qty = 99999
                best_item = ""
                low_item = ""

                i = 0
                while i < 5:
                    if totals[i] > best_qty:
                        best_qty = totals[i]
                        best_item = coffee_names[i]
                    if totals[i] < low_qty:
                        low_qty = totals[i]
                        low_item = coffee_names[i]
                    i = i + 1

                print("Best-Selling:", best_item, "(", best_qty, ") - CONSIDER ADDING MORE STOCK!")
                print("Lowest-Selling:", low_item, "(", low_qty, ") - CONSIDER REDUCING STOCK!\n")

        # OPTION 5: LOGOUT
        elif option == "5":
            print("Logging out...\n")
            logout = True

        else:
            print("Invalid choice.\n")

    again = input("Do you want to log in again? (yes/no): ")
    if again != "yes":
        print("Thank you for using SaleMate!")
        program_running = False
