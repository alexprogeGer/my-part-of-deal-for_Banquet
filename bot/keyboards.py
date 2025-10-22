from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton("Категории"))
    keyboard.add(KeyboardButton("О нас"), KeyboardButton("Контакты"))
    return keyboard

def categories_kb():
    keyboard = InlineKeyboardMarkup()
    keyboard.add(InlineKeyboardButton("Электроника", callback_data="cat_electronics"))
    keyboard.add(InlineKeyboardButton("Одежда", callback_data="cat_clothing"))
    return keyboard

def subcategories_kb(category):
    keyboard = InlineKeyboardMarkup()
    
    if category == "electronics":
        keyboard.add(InlineKeyboardButton("Смартфоны", callback_data="sub_smartphones"))
        keyboard.add(InlineKeyboardButton("Ноутбуки", callback_data="sub_laptops"))
    elif category == "clothing":
        keyboard.add(InlineKeyboardButton("Мужская", callback_data="sub_mens"))
        keyboard.add(InlineKeyboardButton("Женская", callback_data="sub_womens"))
    
    keyboard.add(InlineKeyboardButton("Назад", callback_data="back_categories"))
    return keyboard

def products_kb(subcategory):
    keyboard = InlineKeyboardMarkup()
    
    if subcategory == "smartphones":
        keyboard.add(InlineKeyboardButton("iPhone 14 - 799$", callback_data="prod_iphone"))
        keyboard.add(InlineKeyboardButton("Samsung S23 - 699$", callback_data="prod_samsung"))
    elif subcategory == "laptops":
        keyboard.add(InlineKeyboardButton("MacBook Pro - 1999$", callback_data="prod_macbook"))
        keyboard.add(InlineKeyboardButton("ThinkPad X1 - 1499$", callback_data="prod_thinkpad"))
    elif subcategory == "mens":
        keyboard.add(InlineKeyboardButton("Футболка - 25$", callback_data="prod_tshirt"))
        keyboard.add(InlineKeyboardButton("Джинсы - 45$", callback_data="prod_jeans"))
    elif subcategory == "womens":
        keyboard.add(InlineKeyboardButton("Платье - 35$", callback_data="prod_dress"))
        keyboard.add(InlineKeyboardButton("Юбка - 30$", callback_data="prod_skirt"))
    
    keyboard.add(InlineKeyboardButton("Назад", callback_data=f"back_sub_{subcategory}"))
    return keyboard

def back_to_products(subcategory):
    keyboard = InlineKeyboardMarkup()
    keyboard.add(InlineKeyboardButton("Назад", callback_data=f"back_prod_{subcategory}"))
    return keyboard