# קבלת מילה או משפט מהמשתמש
text = input("Enter text to convert: ")

# מעבר על כל אות, המרה לערך ה-ASCII שלה (ord), ואז להקסדצימלי (hex)
# ה-[2:] מוריד את הקידומת '0x', וה-upper() הופך לאותיות גדולות כדי שיהיה נוח לקריאה
hex_list = [hex(ord(char))[2:].upper() for char in text]

# חיבור כל הרשימה למחרוזת אחת עם רווחים, והוספת 00 בסוף
final_hex = " ".join(hex_list) + " 00"

print("Hex result:")
print(final_hex)