# Проверка локализации магазина
Для запуска нужны Chrome, Python, pytest и selenium.
В каталоге проекта выполните `python -m pip install pytest selenium`, затем
`python -m pytest --language=es test_items.py`. Для французского языка замените es на fr.
Фикстура передаёт язык браузеру. Тест проверяет видимость единственной кнопки добавления товара в корзину.
