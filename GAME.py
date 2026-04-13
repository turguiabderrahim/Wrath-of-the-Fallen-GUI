import random
import tkinter as tk

class Player:
    def __init__(self, name, style):
        self.name = name
        self.style = style
        self.rage_points = 0
        self.inventory = []


class GameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Wrath of the Fallen")
        self.root.geometry("900x600")
        self.root.configure(bg="#0f172a")  # dark background

        self.player = None

        self.frame = tk.Frame(root, bg="#0f172a")
        self.frame.pack(fill="both", expand=True)

        self.show_intro()

    def clear(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

    # ---------- UI ELEMENTS ----------
    def title(self, text):
        return tk.Label(self.frame, text=text,
                        font=("Arial", 22, "bold"),
                        fg="#facc15", bg="#0f172a")

    def text(self, text):
        return tk.Label(self.frame, text=text,
                        font=("Arial", 12),
                        fg="#e2e8f0", bg="#0f172a")

    def button(self, text, color, cmd):
        return tk.Button(self.frame,
                         text=text,
                         command=cmd,
                         font=("Arial", 11, "bold"),
                         bg=color,
                         fg="white",
                         activebackground="#1e293b",
                         width=20,
                         height=2,
                         bd=0)

    # ---------- INTRO ----------
    def show_intro(self):
        self.clear()

        self.title("⚔ Titan Trials ⚔").pack(pady=20)
        self.text("Wrath of the Fallen").pack()
        self.text("You are Arkon, betrayed by the gods").pack(pady=10)

        self.button("Start Game", "#22c55e", self.choose_style).pack(pady=30)

    # ---------- STYLE ----------
    def choose_style(self):
        self.clear()

        self.title("Choose Your Style").pack(pady=20)

        self.name_entry = tk.Entry(self.frame, font=("Arial", 12))
        self.name_entry.pack(pady=10)
        self.name_entry.insert(0, "Your name")

        self.button("Berserker", "#ef4444",
                    lambda: self.create_player("Berserker")).pack(pady=5)

        self.button("Shadow Slayer", "#6366f1",
                    lambda: self.create_player("Shadow Slayer")).pack(pady=5)

        self.button("Storm Warrior", "#0ea5e9",
                    lambda: self.create_player("Storm Warrior")).pack(pady=5)

    def create_player(self, style):
        self.player = Player(self.name_entry.get(), style)
        self.level_one()

    # ---------- LEVEL 1 ----------
    def level_one(self):
        self.clear()

        self.title("Gate of the Fallen").pack(pady=20)

        self.button("Attack", "#dc2626",
                    lambda: self.resolve_l1("attack")).pack(pady=5)

        self.button("Dodge", "#16a34a",
                    lambda: self.resolve_l1("dodge")).pack(pady=5)

        self.button("Intimidate", "#9333ea",
                    lambda: self.resolve_l1("intimidate")).pack(pady=5)

    def resolve_l1(self, choice):
        if choice == "attack":
            success = random.random() < 0.7
            msg = "🔥 Attack successful!" if success else "❌ Attack failed!"
            self.player.rage_points += 5 if success else -3

        elif choice == "dodge":
            success = random.random() < 0.8
            msg = "💨 Dodge successful!" if success else "❌ Dodge failed!"
            self.player.rage_points += 7 if success else -3

        else:
            success = random.random() < 0.5
            msg = "😈 Intimidation worked!" if success else "❌ Failed!"
            self.player.rage_points += 3 if success else -3

        self.show_message(msg, self.level_two)

    # ---------- LEVEL 2 ----------
    def level_two(self):
        self.clear()

        self.title("Beast of the Abyss").pack(pady=20)

        self.button("Fight", "#b91c1c",
                    lambda: self.resolve_l2("fight")).pack(pady=5)

        self.button("Strategy", "#2563eb",
                    lambda: self.resolve_l2("strategy")).pack(pady=5)

    def resolve_l2(self, choice):
        success = random.random() < (0.6 if choice == "fight" else 0.75)

        if success:
            self.player.rage_points += 10
            msg = "🏆 Victory!"
        else:
            self.player.rage_points -= 5
            msg = "💀 You failed!"

        self.show_message(msg, self.level_three)

    # ---------- LEVEL 3 ----------
    def level_three(self):
        self.clear()

        self.title("Titan Guardian").pack(pady=20)

        self.button("Duel", "#f97316",
                    lambda: self.resolve_l3("duel")).pack(pady=5)

        self.button("Honor", "#14b8a6",
                    lambda: self.resolve_l3("honor")).pack(pady=5)

    def resolve_l3(self, choice):
        success = random.random() < (0.6 if choice == "duel" else 0.8)

        if success:
            self.player.rage_points += 15
            self.show_result()
        else:
            self.game_over()

    # ---------- RESULT ----------
    def show_result(self):
        self.clear()

        score = self.player.rage_points

        if score <= 0:
            title = "Fallen Warrior"
        elif score <= 20:
            title = "Temple Survivor"
        elif score <= 40:
            title = "Titan Slayer"
        else:
            title = "Godbreaker"

        self.title("🏁 Final Result").pack(pady=20)
        self.text(f"Score: {score}").pack()
        self.text(f"Title: {title}").pack(pady=10)

        self.button("Play Again", "#22c55e",
                    self.show_intro).pack(pady=20)

    def game_over(self):
        self.clear()

        self.title("💀 Game Over").pack(pady=20)

        self.button("Retry", "#ef4444",
                    self.show_intro).pack(pady=20)

    # ---------- MESSAGE ----------
    def show_message(self, msg, next_func):
        self.clear()

        self.text(msg).pack(pady=30)

        self.button("Continue", "#3b82f6",
                    next_func).pack()


# Run
root = tk.Tk()
app = GameApp(root)
root.mainloop()