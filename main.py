from pyscript import display, document

# Product prices
prices = {
    "Cinnamoroll Cake": 499,
    "Banana Cake": 50,
    "Chicken Tenders": 150,
    "Iced Tea": 30,
    "Cinnamoroll Latte": 150
}

def create_order(event):
    # Collect selected menu items
    checkboxes = document.querySelectorAll("input[type=checkbox]")
    selected_items = [cb.value for cb in checkboxes if cb.checked]

    # Get customer details
    name = document.querySelector("#name").value
    address = document.querySelector("#address").value
    contact = document.querySelector("#contact").value

    # Compute total
    total = sum(prices[item] for item in selected_items)

    # Format order summary
    summary = f"""Order for: {name}
Address: {address}
Contact number: {contact}
Items: {', '.join(selected_items) if selected_items else 'None'}
Total: ₱ {total:.2f}
"""

    display(summary, target="output")

def refresh(event):
    # Uncheck all checkboxes
    checkboxes = document.querySelectorAll("input[type=checkbox]")
    for cb in checkboxes:
        cb.checked = False

    # Clear input fields
    document.querySelector("#name").value = ""
    document.querySelector("#address").value = ""
    document.querySelector("#contact").value = ""

    # Clear output
    document.querySelector("#output").innerText = ""