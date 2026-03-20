import tkinter as tk
from tkinter import scrolledtext

products = {
    "burger": 50,
    "pizza": 100,
    "fries": 30,
    "drink": 20,
    "ice cream": 40
}
cart = {}
order_status = "No active order"

def reply():
    global order_status
    
    user_input = entry.get().lower().strip()
    entry.delete(0, tk.END)
    
    if user_input == "":
        response = "Please type something."
        chat_area.config(state='normal')
        chat_area.insert(tk.END, "You: " + user_input + "\n\n", "user")
        chat_area.insert(tk.END, "Alpha: " + response + "\n\n", "bot")
        chat_area.config(state='disabled')
        chat_area.see(tk.END)
        return
    
    if 'menu' in user_input or 'product' in user_input :
        response = "Here is our MENU:\n\n"
        for item, price in products.items():
            response += "- " + item + ": ₱" + str(price) + "\n"
        response += "\nJust say 'add burger' or 'add pizza' to order!"
    
    elif user_input.startswith("add "):
        item = user_input.replace("add ", "")
        
        if item in products:
            if item in cart:
                cart[item] += 1
            else:
                cart[item] = 1
            response = "Added " + item + " to your cart! \nSay 'cart' to see your order."
        else:
            response = "Sorry, we don't have '" + item + "'.\nSay 'menu' to see what we have!"
    
    elif "cart" in user_input:
        if cart:
            response = "Your Cart:\n\n"
            total = 0
            for item, qty in cart.items():
                price = products[item]
                subtotal = price * qty
                response += "- " + item + " x" + str(qty) + " = ₱" + str(subtotal) + "\n"
                total += subtotal
            response += "\nTotal: ₱" + str(total) + "\n\nSay 'order' to checkout!"
        else:
            response = "Your cart is empty! \nSay 'menu' to see our products."
    
    elif "order" in user_input or "checkout" in user_input:
        if cart:
            total = sum(products[item] * qty for item, qty in cart.items())
            order_status = "Ordered: " + str(cart) + " | Total: ₱" + str(total)
            response = "Order placed! \n\nTotal: ₱" + str(total) + "\nYour food will be ready soon!\n\nSay 'status' to check your order."
            cart.clear()
        else:
            response = "Your cart is empty! \nSay 'add burger' or 'add pizza' to order."
    
    elif  "status" in user_input:
        response = "Order Status: " + order_status
    
    elif "clear" in user_input :
        cart.clear()
        response = "Cart cleared! 🗑️\nSay 'menu' to start again."
    
    elif  "help" in user_input:
        response = "I can help you order food!\n\n"
        response += "- Say 'menu' to see products\n"
        response += "- Say 'add burger' to add item\n"
        response += "- Say 'cart' to see your order\n"
        response += "- Say 'order' to checkout\n"
        response += "- Say 'status' to check order\n"
        response += "- Say 'clear' to clear cart"
    
    elif  "hi" in user_input or "hello" in user_input or "hey" in user_input:
        response = "Hello! \nI'm your food ordering bot!\nSay 'menu' to see what we have!"
    
    elif "thank you" in user_input or "thanks" in user_input:
        response = "You're welcome! \nSay 'menu' to order food!"
    
    elif "bye" in user_input or "goodbye" in user_input:
        response = "Goodbye! \nCome back soon!"
    
    else:
        response = "I didn't understand that. \nSay 'help' to see what I can do!"

    chat_area.config(state='normal')
    chat_area.insert(tk.END, "You: " + user_input + "\n\n", "user")
    chat_area.insert(tk.END, "Alpha: " + response + "\n\n", "bot")
    chat_area.config(state='disabled')
    chat_area.see(tk.END)

root = tk.Tk()
root.title("Food Order Chatbot")
root.geometry("400x500")
root.configure(bg="#f0f8ff")

title_label = (tk.Label(root, text="FOOD ORDER BOT", font=("Arial", 15, "bold"), bg="#f0f8ff", fg="#1e3a8a")
             .pack(pady=15))

chat_area = scrolledtext.ScrolledText(root, width=40, height=10, font=("Arial", 11), bg="white", bd=2, relief="groove", state='disabled')
chat_area.pack(pady=5, padx=20, fill='both', expand=True)

chat_area.tag_config("user", justify="right", foreground="green", font=("Arial", 12))
chat_area.tag_config("bot", justify="left", foreground="black", font=("Arial", 12))

chat_area.config(state='normal')
chat_area.insert(tk.END, "Alpha: Hello! How can I help you?\n\n", "bot")
chat_area.config(state='disabled')

input_frame = tk.Frame(root, bg="#f0f8ff")
input_frame.pack(pady=5, padx=20, fill='x')

entry = tk.Entry(input_frame, width=30, font=("Arial", 12))
entry.pack(side='left', padx=(0, 10))

tk.Button(input_frame, text="Send", command=reply, font=("Arial", 10, "bold"), bg="#3b82f6", fg="white", padx=15, pady=5, relief="flat").pack(side='right')

root.mainloop()
