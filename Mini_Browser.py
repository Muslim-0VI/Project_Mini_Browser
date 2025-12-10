from tkinter import *
import webbrowser

def open_link(url):
    webbrowser.open(url)

def search_google():
    query = search_entry.get()
    if query:
        webbrowser.open(f"https://www.google.com/search?q={query}")

root = Tk()
root.title("Mini Chrome")
root.geometry("800x600")
root.configure(bg="gray")

title_label = Label(root, text="Mini Chrome", font=("Helvetica", 24, "bold"), bg="gray")
title_label.pack(pady=20)

search_entry = Entry(root, width=50, font=("Helvetica", 16))
search_entry.pack(pady=10)

search_button = Button(root, text="Search", font=("Helvetica", 14, "bold"), fg="white", bg="black", command=search_google)
search_button.pack(pady=5)

buttons_frame = Frame(root, bg="gray")
buttons_frame.pack(pady=50)

facebook_btn = Button(buttons_frame, text="Facebook", width=15, height=3, font=("Helvetica", 12, "bold"),
                      fg="white", bg="#3b5998", command=lambda: open_link("https://www.facebook.com"))
facebook_btn.grid(row=0, column=0, padx=10, pady=10)

instagram_btn = Button(buttons_frame, text="Instagram", width=15, height=3, font=("Helvetica", 12, "bold"),
                       fg="white", bg="#E1306C", command=lambda: open_link("https://www.instagram.com"))
instagram_btn.grid(row=0, column=1, padx=10, pady=10)

github_btn = Button(buttons_frame, text="GitHub", width=15, height=3, font=("Helvetica", 12, "bold"),
                    fg="white", bg="black", command=lambda: open_link("https://github.com"))
github_btn.grid(row=0, column=2, padx=10, pady=10)

college_btn = Button(buttons_frame, text="College", width=15, height=3, font=("Helvetica", 12, "bold"),
                     fg="white", bg="#008080", command=lambda: open_link("http://Student.metmans.edu.eg"))
college_btn.grid(row=1, column=0, padx=10, pady=10)

telegram_btn = Button(buttons_frame, text="Telegram", width=15, height=3, font=("Helvetica", 12, "bold"),
                      fg="white", bg="#0088cc", command=lambda: open_link("https://t.me"))
telegram_btn.grid(row=1, column=1, padx=10, pady=10)

Button(
    root, 
    text="ُExist",
    font="Helvetica 10 bold",
    fg="light gray",
    bg="dark blue", 
    command=exit
).pack(pady=10)

root.mainloop()
