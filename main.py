import tkinter as tk
import requests
import random

url = "https://api.api-ninjas.com/v1/quotes"
headers = {"X-Api-Key": "q1Q7b4QoOPg/PJ6Z98m3+g==60JMmwtMhBo06s5A"}




root = tk.Tk()
root.title("✨🥀 Quote Generator 🍂💫")
root.geometry("500x300")
root.configure(bg="light blue")



def get_quote():
    qoute_label.config(text="Fetching...")
    auther_label.config(text="")
    try:
        # get the latest dropdown value
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        quote_text = data[0]["quote"]
        author = data[0]["author"]
        bg_colors = ["#FFEBEE", "#E3F2FD", "#E8F5E9", "#FFF3E0", "#F3E5F5","red","yellow"]
        col=random.choice(bg_colors)
        qoute_label.config(text=quote_text)
        qoute_label.config(bg=col)
        auther_label.config(text=" - " + author)
        auther_label.config(bg=col)
    except Exception as e:
        qoute_label.config(text="Failed to fetch quote!")
        auther_label.config(text=str(e))






qoute_label = tk.Label(root, text="Click 'New Quote' to get inspired!", relief="groove",
                       justify="center", font=("Helvetica", 14, "bold"),
                       wraplength=400, highlightthickness=2, highlightbackground="red")
qoute_label.pack(pady=20)

auther_label = tk.Label(root, text="- System", font=("Helvetica", 12, "italic"), justify="center")
auther_label.pack(pady=5)

qoute_button = tk.Button(root, text="New Quote", font=("Helvetica", 12), bg="#81C784", command=get_quote)
qoute_button.pack(pady=10)

root.mainloop()

