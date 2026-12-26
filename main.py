
original_text = input("Введите сообщение ")
print(original_text)
text_length = len(original_text)
print(text_length)
print(original_text[1])
print(original_text[-1])
print(original_text[:3])
print(original_text[-3:])
print("\u001b[35m")
print(original_text)
print("\u001b[37m")
print(original_text)
color_start = int(input("Введите индекс начала покраски: "))
color_end = int(input("Введите индекс конца покраски: "))
color_name = int(input("""Выберите цвет:
1. Красный
2. Синий
3. Зеленый
"""))
if color_name == 1:
    colorized_text = f"{original_text[:color_start]}\u001b[31m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}"

elif color_name == 2:    
    colorized_text = f"{original_text[:color_start]}\u001b[34m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}"

elif color_name == 3:
    colorized_text = f"{original_text[:color_start]}\u001b[32m{original_text[color_start:color_end]}\u001b[0m{original_text[color_end:]}"
print(colorized_text)

old_char = input("введите символ который хотите сменить ")
new_char = input(f"введите символ на который вы хотите заменить {old_char}, ")
modified_text = original_text.replace(old_char,new_char)
print(modified_text)

even_chars = modified_text[::2] 
odd_chars = modified_text[1::2]
print(f"Срез почетным символам {even_chars}")
print(f"Срез понечетным символам {odd_chars}")
reversed_text = original_text[::-1]
print(reversed_text)
middle_index = len(original_text) //2
swapped_text = original_text[middle_index:] + original_text[:middle_index]
print(swapped_text)
