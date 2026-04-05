import random

def calculator():
    while True:
        print("\n--- 🧮 قسم الآلة الحاسبة ---")
        try:
            num1 = float(input("أدخل الرقم الأول: "))
            op = input("أدخل العملية (+، -، *): ").strip()
            num2 = float(input("أدخل الرقم الثاني: "))

            if op == "+":
                print(f"✅ النتيجة: {num1} + {num2} = {num1 + num2}")
            elif op == "-":
                print(f"✅ النتيجة: {num1} - {num2} = {num1 - num2}")
            elif op == "*":
                print(f"✅ النتيجة: {num1} * {num2} = {num1 * num2}")
            else:
                print("⚠️ عملية غير صحيحة! استخدم (+ أو - أو *)")
                continue

        except ValueError:
            print("❌ خطأ: يرجى إدخال أرقام فقط!")
            continue


        while True:
            again = input("\nهل تريد إجراء عملية أخرى؟ (نعم / لا): ").strip().lower()
            if again in ["نعم", "ن"]:
                break  # يرجع لبداية حلقة الحاسبة
            elif again in ["لا", "ل"]:
                return  # يخرج من الدالة ويرجع للقائمة الرئيسية
            else:
                print("❓ خطأ: يرجى كتابة (نعم) أو (لا) فقط!")



def number_guessing_game():
    while True:
        target_number = random.randint(1, 100)
        attempts = 0
        print("\n--- 🎮 لعبة تخمين الأرقام ---")
        print("لقد اخترت رقماً بين 1 و 100. حاول تخمينه!")

        while True:
            try:
                user_input = input("\nأدخل تخمينك: ").strip()
                guess = int(user_input)

                if guess < 1 or guess > 100:
                    print("⚠️ الرجاء إدخال رقم بين 1 و 100 فقط!")
                    continue

                attempts += 1
                if guess < target_number:
                    print("⬆️ الرقم المطلوب (أكبر)")
                elif guess > target_number:
                    print("⬇️ الرقم المطلوب (أصغر)")
                else:
                    print(f"✨ أحسنت! الرقم الصحيح هو {target_number}")
                    print(f"✅ خمنت الرقم بعد {attempts} محاولات.")
                    break
            except ValueError:
                print("❌ خطأ: يرجى إدخال رقم صحيح!")

        while True:
            play_again = input("\nهل تريد اللعب مرة أخرى؟ (نعم / لا): ").strip().lower()
            if play_again in ["نعم", "ن"]:
                break
            elif play_again in ["لا", "ل"]:
                return
            else:
                print("❓ يرجى كتابة (نعم) أو (لا) فقط.")



def rock_paper_scissors():
    player_score = 0
    computer_score = 0
    draws = 0

    options = ["حجر", "ورقة", "مقص"]

    while True:
        print("\n--- 🎮 لعبة حجر، ورقة، مقص ---")
        user_choice = input("اختر (حجر، ورقة، مقص): ").strip()

        if user_choice not in options:
            print("❌ اختيار غير صحيح! يرجى كتابة (حجر) أو (ورقة) أو (مقص).")
            continue

        computer_choice = random.choice(options)
        print(f"\nأنت اخترت: {user_choice}")
        print(f"الكمبيوتر اختار: {computer_choice}")

        if user_choice == computer_choice:
            print("🤝 تعادل!")
            draws += 1
        elif (user_choice == "حجر" and computer_choice == "مقص") or \
                (user_choice == "ورقة" and computer_choice == "حجر") or \
                (user_choice == "مقص" and computer_choice == "ورقة"):
            print("🎉 أنت فزت في هذه الجولة!")
            player_score += 1
        else:
            print("🤖 الكمبيوتر فاز في هذه الجولة!")
            computer_score += 1

        print("-" * 25)
        print(f"📊 النتيجة الحالية:")
        print(f"أنت: {player_score} | الكمبيوتر: {computer_score} | تعادل: {draws}")
        print("-" * 25)

        while True:
            again = input("\nهل تريد لعب جولة أخرى؟ (نعم / لا): ").strip().lower()
            if again in ["نعم", "ن"]:
                break
            elif again in ["لا", "ل"]:
                return
            else:
                print("❓ يرجى كتابة (نعم) أو (لا) فقط.")


def main_menu():
    while True:
        print("\n" + "=" * 30)
        print("  🌟 مركز البرامج الصغير 🌟  ")
        print("=" * 30)
        print("1. الآلة الحاسبة")
        print("2. لعبة تخمين الأرقام")
        print("3. لعبة حجر ورقة مقص")
        print("4. خروج")
        print("-" * 30)

        try:
            choice = input("اختر رقم المشروع (1-4): ").strip()

            if choice == "1":
                calculator()
            elif choice == "2":
                number_guessing_game()
            elif choice == "3":
                rock_paper_scissors()
            elif choice == "4":
                print("\n👋 شكراً لاستخدامك برامجي! مع السلامة.")
                break
            else:
                print("⚠️ اختيار غير موجود، حاول مرة أخرى.")
        except Exception as e:
            print(f"حدث خطأ ما: {e}")



if __name__ == "__main__":
    main_menu()