![ИИ-агенты в мастерской · От покупки мебели до объявления](design/cover.svg)

<p align="center"><a href="Module_03/homework.md"><b>Последняя работа</b></a>　 ·　 <a href="Module_03/PRD.md">Требования к продукту</a>　 ·　 <a href="https://github.com/sekachev/agentic_ai">Курс Николая Секачёва</a></p>

## Одна вещь — одна карточка

Мастер в Таллине покупает мебель, реставрирует её и продаёт. Я помогаю ему собрать фотографии, расходы и историю ремонта в одном месте. ИИ готовит объявление, а мастер проверяет текст и утверждает цену.

## Учебные работы

| Модуль | Материалы |
| :--- | :--- |
| **01**　[От покупки до объявления](Module_01/project_idea.md) | [Макеты](Module_01/project_idea.md#визуальная-концепция-проекта) · [PDF](Module_01/DZ_01.pdf) |
| **02**　[Модель, инструкции и данные](Module_02/homework.md) | [Python](Module_02/orders.py) · [PDF](Module_02/DZ_02_Andrey.pdf) |
| **03**　[Агенты и общая память](Module_03/homework.md) | [Карточка](Module_03/project_idea.md) · [PRD](Module_03/PRD.md) |

## Мастерская в трёх экранах

[![Главная страница мастерской с диваном Chesterfield](Module_01/mockups/home.png)](Module_01/mockups/home.png)

| [![Галерея работ](Module_01/mockups/gallery.png)](Module_01/mockups/gallery.png) | [![Форма заявки](Module_01/mockups/restore.png)](Module_01/mockups/restore.png) |
| :---: | :---: |
| Портфолио | Заявка на реставрацию |

Это макеты будущего сайта. Нажмите на изображение, чтобы рассмотреть детали.

## Что проверяем

- **129 уникальных снимков** осталось после удаления 15 точных повторов из подборки. Теперь нужно связать разные ракурсы с конкретными предметами.
- **10 000 учебных заказов** обработаны с помощью Python и SQLite. [Результаты расчёта](Module_02/summary.csv)
- **25% экономии времени** — цель пилота на трёх предметах. Отдельно измерим нагрузку на мастера. [План проверки](Module_03/project_idea.md)

<details>
<summary><b>Как повторить эксперименты второго модуля</b></summary>

Для повторного расчёта запустите Python 3 в папке Module_02 командой `python orders.py`. Скрипт перезапишет orders.csv и summary.csv с фиксированным начальным значением генератора 20261217.

Для повторения опыта в папке Module_02/local установите `npm install node-llama-cpp@3.22.4`, сохраните [веса Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf) под именем qwen.gguf и запустите `node cat.mjs`. Файл cat.json обновится. В репозитории сохранены исходные ответы опыта.

</details>

---

Задания курса　 [01](https://github.com/sekachev/agentic_ai/blob/main/Module_01/homework.md)　 [02](https://github.com/sekachev/agentic_ai/blob/main/Module_02/homework.md)　 [03](https://github.com/sekachev/agentic_ai/blob/main/Module_03/homework.md)
