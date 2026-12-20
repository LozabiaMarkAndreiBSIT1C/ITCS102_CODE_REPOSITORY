"""
ITCS102: Fundamentals of Computer Programming
Author : Mark Andrei Lozabia
ID     : 026A-14598
"""

import ast
import getpass
import os
import random


def clear():
    """Clear the terminal screen across Windows, Linux, and macOS."""
    os.system("cls" if os.name == "nt" else "clear")


def pause(message="\nPress Enter to continue..."):
    input(message)


def run_submenu(title, options, handlers):
    """Reusable menu runner to avoid repeating while/clear/pause boilerplate."""
    while True:
        clear()
        print("=" * 50)
        print(f"   {title}")
        print("=" * 50)
        for key, label in options:
            print(f"{key}. {label}")
        print("0. Back")

        choice = input("\nChoose: ").strip()
        if choice == "0":
            break

        clear()
        handler = handlers.get(choice)
        if handler:
            handler()
        else:
            print("Invalid choice.")
        pause()


# --- A. BASICS & STRINGS ---

def hello_menu():
    def demo():
        print("Hello World and Hello to my significant one")

    def custom():
        print(input("Your greeting: "))

    run_submenu(
        "A1. HELLO WORLD",
        [("1", "Run the code"), ("2", "Print your own greeting")],
        {"1": demo, "2": custom},
    )


def datatypes_menu():
    def demo():
        name = "Mark Andrei Lozabia"
        is_handsome = True
        house_number = 17
        shoe_size = 7.6
        print(f"String:  {name}")
        print(f"Boolean: {is_handsome}")
        print(f"Integer: {house_number}")
        print(f"Float:   {shoe_size}")

    def inspect_value():
        print("Tip: Use quotes for text, digits for numbers, True/False for booleans.")
        raw = input("Enter a value: ").strip()
        try:
            val = ast.literal_eval(raw)
        except (ValueError, SyntaxError):
            val = raw
        print(f"{val!r} -> {type(val).__name__}")

    run_submenu(
        "A2. DATA TYPES",
        [("1", "Run the code"), ("2", "Show type of any value you enter")],
        {"1": demo, "2": inspect_value},
    )


def escape_menu():
    def demo():
        motto = (
            "The Quick \rBrown Fox Jumps\t\t\t over the Lazy Dog. A \n"
            'negative mind would never\b\b\b\b\b give you a \\positive" life'
        )
        print(motto)

    def show_table():
        rows = [
            (r"\n", "new line"),
            (r"\t", "tab"),
            (r"\r", "carriage return"),
            (r"\\", "backslash"),
            (r"\"", "double quote"),
            (r"\b", "backspace"),
        ]
        for seq, desc in rows:
            print(f"{seq:<4} = {desc}")

    def custom_seq():
        seq = input("Enter a sentence with escape sequence/s: ")
        try:
            decoded = bytes(seq, "utf-8").decode("unicode_escape")
            print(decoded)
        except UnicodeDecodeError:
            print(seq)

    run_submenu(
        "A3. ESCAPE SEQUENCES",
        [
            ("1", "Run the code"),
            ("2", "Show each escape sequence"),
            ("3", "Try your own sentence with escape sequences"),
        ],
        {"1": demo, "2": show_table, "3": custom_seq},
    )


def eval_type_menu():
    def read_number(prompt):
        raw = input(prompt).strip()
        return int(raw) if raw.lstrip("-").isdigit() else float(raw)

    def demo():
        try:
            x = read_number("Enter a number --> ")
            print(f"type(x) = {type(x)}")
            print(f"x + 5 = {x + 5}")
        except ValueError:
            print("Please enter a valid number.")

    def add_five():
        try:
            x = read_number("Enter a number: ")
            print(f"{x} + 5 = {x + 5}")
        except ValueError:
            print("Please enter a valid number.")

    run_submenu(
        "A4. INPUT & TYPE()",
        [("1", "Run the code"), ("2", "Add 5 to your own number")],
        {"1": demo, "2": add_five},
    )


def strings_menu():
    def demo():
        hobbies = ["reading", "coding", "gaming"]
        print(f"So, my hobbies are {', '.join(hobbies)}.")

    def interactive():
        items = [
            input("What are your hobbies --> ").strip(),
            input("What else --> ").strip(),
            input("What else --> ").strip(),
        ]
        sentence = ""
        for i, item in enumerate(items):
            sentence += item + (". " if i == len(items) - 1 else ", ")
        print(f"So, my hobbies are {sentence.strip()}")

    run_submenu(
        "A5. STRING CONCATENATION",
        [("1", "Demo"), ("2", "Interactive")],
        {"1": demo, "2": interactive},
    )


def ascii_art_menu():
    def star_banner():
        banner = [
            "        *        ",
            "       * *       ",
            "      *   *      ",
            "     *     *     ",
            "    *  Hi!  *    ",
            '   * "MARK A." * ',
            "     *     *     ",
            "      * * *      ",
        ]
        print("\n".join(banner))

    def name_box():
        name = input("Enter your name: ").strip()
        border = "+" + "-" * (len(name) + 4) + "+"
        print(border)
        print(f"|  {name}  |")
        print(border)

    run_submenu(
        "A6. ASCII ART",
        [("1", "Show star name banner"), ("2", "Box with your own name")],
        {"1": star_banner, "2": name_box},
    )


# --- B. OPERATORS ---

def arithmetic_menu():
    def compute(a, b):
        print(f"{a} + {b} = {a + b}")
        print(f"{a} - {b} = {a - b}")
        print(f"{a} * {b} = {a * b}")
        print(f"{a} / {b} = {a / b if b != 0 else 'undefined (div by 0)'}")
        try:
            print(f"{a} ** {b} = {a ** b}")
        except OverflowError:
            print(f"{a} ** {b} = result too large")
        print(f"{a} // {b} = {a // b if b != 0 else 'undefined'}")
        print(f"{a} % {b} = {a % b if b != 0 else 'undefined'}")

    def custom():
        try:
            a = float(input("First: "))
            b = float(input("Second: "))
            compute(a, b)
        except ValueError:
            print("Please enter numbers.")

    run_submenu(
        "B1. ARITHMETIC OPERATORS",
        [("1", "Run the code (23, 4)"), ("2", "Custom two numbers")],
        {"1": lambda: compute(23, 4), "2": custom},
    )


def assignment_menu():
    def run():
        total = 0.0
        print(f"Start: total = {total}")
        for op in ["+", "+", "+", "+", "-", "-", "*", "*", "/", "/"]:
            try:
                n = float(input(f"total {op}= ? : "))
            except ValueError:
                print("Skipping invalid input.")
                continue
            if op == "+":
                total += n
            elif op == "-":
                total -= n
            elif op == "*":
                total *= n
            elif op == "/":
                if n == 0:
                    print("Cannot divide by zero.")
                    continue
                total /= n
            print(f"  total = {total}")
        print(f"Final total: {total}")

    run_submenu("B2. COMPOUND ASSIGNMENT", [("1", "Run the code")], {"1": run})


def relational_menu():
    def demo():
        x, y = 67, 76
        t1, t2 = "Mamamo", "mamamo"
        for expr, val in [
            (f"{x} > {y}", x > y),
            (f"{x} < {y}", x < y),
            (f"{x} >= {y}", x >= y),
            (f"{x} <= {y}", x <= y),
            (f"{x} == {y}", x == y),
            (f"{t1} == {t2}", t1 == t2),
            (f"{x} != {y}", x != y),
            (f"{t1} != {t2}", t1 != t2),
        ]:
            print(f"{expr} = {val}")

    def custom():
        try:
            a = int(input("First: "))
            b = int(input("Second: "))
            print(f"{a} > {b}  = {a > b}")
            print(f"{a} < {b}  = {a < b}")
            print(f"{a} == {b} = {a == b}")
            print(f"{a} != {b} = {a != b}")
        except ValueError:
            print("Please enter integers.")

    run_submenu(
        "B3. RELATIONAL OPERATORS",
        [("1", "Run the code"), ("2", "Compare your own")],
        {"1": demo, "2": custom},
    )


def logical_menu():
    def demo():
        a, b, c = 4, 30, 23
        print(f"a > b or c < a = {a > b or c < a}")
        print(f"(a > b) or (c < a and c == b) = {a > b or (c < a and c == b)}")
        print(f"c < a and c == b = {c < a and c == b}")
        print(f"not(c < a and c == b) = {not (c < a and c == b)}")

    def truth_table():
        for t in (True, False):
            for f in (True, False):
                print(f"{t!s:<5} and {f!s:<5} = {str(t and f):<5} | {t!s:<5} or {f!s:<5} = {str(t or f):<5}")

    run_submenu(
        "B4. LOGICAL OPERATORS",
        [("1", "Run the code"), ("2", "Truth table")],
        {"1": demo, "2": truth_table},
    )


def money_menu():
    def breakdown():
        try:
            amount = int(input("Enter money deposited (PHP): "))
        except ValueError:
            print("Please enter an integer.")
            return
        remaining = amount
        print("=" * 40)
        print(f"Money deposited: PHP {amount}")
        for denom in [1000, 500, 200, 100, 50, 20, 10, 5, 1]:
            count, remaining = divmod(remaining, denom)
            print(f"{denom:>5} = {count}")
        print("=" * 40)

    run_submenu(
        "B5. MONEY BREAKDOWN",
        [("1", "Run the code"), ("2", "Custom amount")],
        {"1": breakdown, "2": breakdown},
    )


# --- C. CONDITIONALS ---

def if_else_menu():
    def login():
        u = input("Input username --> ").strip()
        p = input("Input password --> ").strip()
        print("ACCESS GRANTED" if (u, p) == ("userako", "markpassword123") else "ACCESS DENIED")

    def even_odd():
        try:
            n = int(input("Enter a number: "))
            print(f"{n} is {'EVEN' if n % 2 == 0 else 'ODD'}")
        except ValueError:
            print("Please enter an integer.")

    run_submenu("C1. IF / ELSE", [("1", "Login demo"), ("2", "Even or odd")], {"1": login, "2": even_odd})


def getpass_menu():
    def run():
        u = input("Input username --> ").strip()
        try:
            p = getpass.getpass("Input password --> ")
        except Exception:
            p = input("Input password --> ")
        print("ACCESS GRANTED" if (u, p) == ("userako", "markpassword123") else "ACCESS DENIED")

    run_submenu("C2. IF/ELSE + getpass", [("1", "Run the code")], {"1": run})


def if_elif_menu():
    def classify():
        try:
            age = int(input("Age --> "))
        except ValueError:
            print("Please enter an integer.")
            return
        brackets = [
            (1, 5, "INFANT"),
            (6, 12, "KID"),
            (13, 19, "TEENAGER"),
            (20, 29, "EARLY ADULT"),
            (30, 45, "ADULT"),
            (46, 59, "LATE ADULT"),
            (60, 150, "SENIOR"),
        ]
        if age < 1:
            print("INVALID")
        elif age >= 151:
            print("IMMORTAL")
        else:
            for low, high, label in brackets:
                if low <= age <= high:
                    print(label)
                    break

    run_submenu("C3. IF / ELIF / ELSE", [("1", "Age bracket classifier")], {"1": classify})


def nested_menu():
    def loan():
        try:
            age = int(input("Age: "))
            employed = input("Employed? (Y/N) --> ").strip().lower() == "y"
            credit = int(input("Credit score: "))
            income = float(input("Annual income: "))
            collateral = input("Collateral? (Y/N) --> ").strip().lower() == "y"
        except ValueError:
            print("Invalid input.")
            return
        if not (21 <= age < 60 and employed):
            print("Rejected: Fails baseline criteria")
            return
        if credit >= 750:
            rate = 4.5 if income >= 100000 else 5.0
            print(f"Approved. Interest = {rate}%")
        elif 600 <= credit < 750:
            if collateral:
                print("Approved with collateral. Interest = 7.0%")
            elif income < 40000:
                print("High risk / low income. Interest = 9.5%")
            else:
                print("Review required.")
        else:
            print("Rejected: Credit score too low")

    def shipping():
        try:
            name = input("Sender name: ")
            item = input("Order: ")
            fragile = input("Fragile? (yes/no) --> ").strip().lower() == "yes"
            weight = float(input("Weight (kg): "))
            distance = float(input("Distance (km): "))
            express = input("Express? (yes/no) --> ").strip().lower() == "yes"
            intl = input("International? (yes/no) --> ").strip().lower() == "yes"
        except ValueError:
            print("Invalid input.")
            return

        base = (weight * 2.5) + (distance * 0.15)
        if distance <= 100 and weight <= 2 and not express and not intl:
            total = 0.0
        elif intl and express:
            total = (base * 1.4) + 50
        elif (weight > 20 and intl) or express:
            total = (base * 1.2) + 25
        elif distance > 1000 or weight > 30:
            total = base + 30
        else:
            total = base

        fee = total - base
        print(f"Sender: {name} | Order: {item} | Fragile: {fragile}")
        print(f"Base: PHP {base:.2f} | Surcharge/Adj: PHP {fee:.2f} | Total: PHP {total:.2f}")

    def business_loan():
        try:
            age = int(input("Owner age: "))
            revenue = float(input("Monthly revenue: "))
            credit = int(input("Credit score: "))
            years = float(input("Years in business: "))
            defaults = input("Bankruptcy? (Y/N) --> ").strip().lower() == "y"
            collateral_name = input("Collateral name: ")
            collateral_val = float(input("Collateral value: "))
        except ValueError:
            print("Invalid input.")
            return

        if not (age >= 21 and years >= 2 and not defaults):
            print("Did not pass baseline requirements.")
            return
        if credit < 620:
            print("Credit score too low.")
            return

        if credit >= 720:
            max_loan = revenue * 3
            rate = 0.015 if revenue >= 50000 else 0.025
        else:
            max_loan = revenue * 1.5
            rate = 0.02 if years >= 5 else 0.035

        fee = max_loan * rate
        surcharge = 250.0 if int(collateral_val) % 5000 != 0 else 0.0
        status = "Sufficient" if collateral_val >= max_loan else f"Insufficient ({collateral_name})"
        print(f"Max loan: PHP {max_loan:.2f} | Rate: {rate*100:.1f}% | Fee: PHP {fee:.2f}")
        print(f"Collateral check: {status} | Surcharge: PHP {surcharge:.2f}")

    run_submenu(
        "C4. NESTED CONDITIONALS",
        [("1", "Loan interest"), ("2", "Shipping fee"), ("3", "Business loan reviewer")],
        {"1": loan, "2": shipping, "3": business_loan},
    )


# --- D. LOOPS, E. LISTS, F. FUNCTIONS, G. EXTRAS ---

def taga_triangle(n):
    for row in range(n, 0, -1):
        print("* " * row)


def sum_two(x, y):
    return x + y


def my_factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def jeepney_menu():
    def sim():
        route = ["Terminal", "Perez Park", "Pacific Mall"]
        passengers = []
        seats, fare, total = 6, 13, 0
        while True:
            print(f"\nPassengers: {passengers} ({len(passengers)}/{seats})")
            print("1 Sakay  2 Priority  3 Para po!  4 Baba pinto  5 Baba harap  6 Check  7 Balikan  8 Exit")
            c = input("Choice: ").strip()
            if c in ("1", "2"):
                if len(passengers) >= seats:
                    print("Puno na!")
                    continue
                name = input("Name: ").strip()
                passengers.append(name) if c == "1" else passengers.insert(0, name)
                total += fare
            elif c == "3":
                name = input("Who is getting off? ").strip()
                passengers.remove(name) if name in passengers else print("Not on board.")
            elif c == "4":
                print(f"{passengers.pop()} got off." if passengers else "Empty.")
            elif c == "5":
                print(f"{passengers.pop(0)} got off." if passengers else "Empty.")
            elif c == "6":
                for i, p in enumerate(passengers, 1):
                    print(f"Seat {i}: {p}")
            elif c == "7":
                route.reverse()
                print("Route:", route)
            elif c == "8":
                print(f"Total fare: PHP {total}")
                break

    run_submenu("E3. JEEPNEY MANAGER", [("1", "Run jeepney simulation")], {"1": sim})


def snake_demo():
    try:
        import pygame
    except ImportError:
        print("Install pygame first: pip install pygame")
        return

    pygame.init()
    screen = pygame.display.set_mode((480, 360))
    pygame.display.set_caption("Snake (Recreated)")
    clock = pygame.time.Clock()
    snake = [(10, 7), (9, 7), (8, 7)]
    direction = (1, 0)
    food = (random.randint(0, 23), random.randint(0, 17))
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                moves = {
                    pygame.K_UP: (0, -1),
                    pygame.K_DOWN: (0, 1),
                    pygame.K_LEFT: (-1, 0),
                    pygame.K_RIGHT: (1, 0),
                }
                if event.key in moves:
                    nx, ny = moves[event.key]
                    if (nx, ny) != (-direction[0], -direction[1]):
                        direction = (nx, ny)

        head = ((snake[0][0] + direction[0]) % 24, (snake[0][1] + direction[1]) % 18)
        if head in snake:
            break
        snake.insert(0, head)
        if head == food:
            food = (random.randint(0, 23), random.randint(0, 17))
        else:
            snake.pop()

        screen.fill((30, 30, 40))
        pygame.draw.rect(screen, (235, 80, 80), (food[0] * 20, food[1] * 20, 18, 18))
        for x, y in snake:
            pygame.draw.rect(screen, (90, 200, 120), (x * 20, y * 20, 18, 18))
        pygame.display.flip()
        clock.tick(10)
    pygame.quit()


def main_menu():
    menus = {
        "1": ("Hello World", hello_menu),
        "2": ("Data Types", datatypes_menu),
        "3": ("Escape Sequences", escape_menu),
        "4": ("Input & type()", eval_type_menu),
        "5": ("String Concatenation", strings_menu),
        "6": ("ASCII Art", ascii_art_menu),
        "7": ("Arithmetic Operators", arithmetic_menu),
        "8": ("Compound Assignment", assignment_menu),
        "9": ("Relational Operators", relational_menu),
        "10": ("Logical Operators", logical_menu),
        "11": ("Money Breakdown", money_menu),
        "12": ("if / else", if_else_menu),
        "13": ("if / else + getpass", getpass_menu),
        "14": ("if / elif / else", if_elif_menu),
        "15": ("Nested Conditionals", nested_menu),
        "16": ("Jeepney Manager", jeepney_menu),
        "17": ("Snake Game", lambda: (clear(), snake_demo(), pause())),
    }

    while True:
        clear()
        print("=" * 50)
        print("   ITCS102 MENU - MARK ANDREI LOZABIA")
        print("=" * 50)
        for key, (label, _) in menus.items():
            print(f"{key:>2}. {label}")
        print(" 0. Exit")

        choice = input("\nChoose: ").strip()
        if choice == "0":
            break
        if choice in menus:
            menus[choice][1]()
        else:
            print("Invalid choice.")
            pause()


if __name__ == "__main__":
    main_menu()