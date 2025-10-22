from aiogram import Router, types, F
from aiogram.filters import CommandStart

import data
import keyboards as kb

main_router = Router()
categories_router = Router()

@main_router.message(CommandStart())
async def start_command(message: types.Message):
    await message.answer("Добро пожаловать в магазин! Выберите действие:", reply_markup=kb.main_menu())

@main_router.message(F.text == "Категории")
async def show_categories(message: types.Message):
    await message.answer("Выберите категорию:", reply_markup=kb.categories_kb())

@main_router.message(F.text == "О нас")
async def about_us(message: types.Message):
    await message.answer("Наш магазин - лучший!")

@main_router.message(F.text == "Контакты")
async def contacts(message: types.Message):
    await message.answer("Телефон: +7 (999) 123-45-67")

@categories_router.callback_query(F.data.startswith("cat_"))
async def handle_category(callback: types.CallbackQuery):
    category = callback.data.split("_")[1]
    text = "Электроника - техника и гаджеты" if category == "electronics" else "Одежда - модная одежда"
    await callback.message.edit_text(text, reply_markup=kb.subcategories_kb(category))

@categories_router.callback_query(F.data.startswith("sub_"))
async def handle_subcategory(callback: types.CallbackQuery):
    subcategory = callback.data.split("_")[1]
    text = data.subcategories["electronics"].get(subcategory) or data.subcategories["clothing"].get(subcategory)
    await callback.message.edit_text(f"{text} - выбирайте товар:", reply_markup=kb.products_kb(subcategory))

@categories_router.callback_query(F.data.startswith("prod_"))
async def handle_product(callback: types.CallbackQuery):
    product = callback.data.split("_")[1]
    description = data.product_details[product]
    
    for subcategory, products in data.products.items():
        if product in products:
            break
    
    product_name = data.products[subcategory][product]
    await callback.message.edit_text(f"Товар: {product_name}\n\nОписание: {description}\n\nДля заказа напишите нам!", 
                                   reply_markup=kb.back_to_products(subcategory))

@categories_router.callback_query(F.data == "back_categories")
async def handle_back_categories(callback: types.CallbackQuery):
    await callback.message.edit_text("Выберите категорию:", reply_markup=kb.categories_kb())

@categories_router.callback_query(F.data.startswith("back_sub_"))
async def handle_back_sub(callback: types.CallbackQuery):
    subcategory = callback.data.split("_")[2]
    category = "electronics" if subcategory in data.subcategories["electronics"] else "clothing"
    text = "Электроника - техника и гаджеты" if category == "electronics" else "Одежда - модная одежда"
    await callback.message.edit_text(text, reply_markup=kb.subcategories_kb(category))

@categories_router.callback_query(F.data.startswith("back_prod_"))
async def handle_back_prod(callback: types.CallbackQuery):
    subcategory = callback.data.split("_")[2]
    text = data.subcategories["electronics"].get(subcategory) or data.subcategories["clothing"].get(subcategory)
    await callback.message.edit_text(f"{text} - выбирайте товар:", reply_markup=kb.products_kb(subcategory))