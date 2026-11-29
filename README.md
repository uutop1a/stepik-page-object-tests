# Selenium Page Object tests

Учебный проект для курса Stepik «Автоматизация тестирования с помощью Selenium и Python».
Тесты проверяют страницы магазина, товара, корзины и регистрации на
`selenium1py.pythonanywhere.com`. Page Object классы и локаторы находятся в `pages/`.

## Запуск

Нужны Python, браузер Chrome и доступ к тестовому магазину.

```bash
python -m pip install -r requirements.txt
python -m pytest -v --tb=line --language=en -m need_review
```

Команда запускает четыре сценария для финальной взаимной проверки.
Все тесты: `python -m pytest -v --tb=line --language=en`.
Три теста помечены `xfail`: два учебных сценария проверяют заведомо неверное
ожидание об исчезновении сообщения, а третий воспроизводит дефект промоакции `offer7`.
Для локального запуска в Edge вместо Chrome можно установить переменную
окружения `COURSE_BROWSER=edge`.
