from backend.data.models import Tasks, TaskCase

TASKS_DB = [
    Tasks(
        lessonNumber=1,
        task="Проверка на четность",
        description="Напишите функцию navi(number), которая принимает целое число и возвращает True, если число четное, и False, если нечетное.",
        task_cases=[
            TaskCase(input="4", expected_output="True"),
            TaskCase(input="7", expected_output="False"),
            TaskCase(input="0", expected_output="True"),
            TaskCase(input="-2", expected_output="True"),
        ]
    ),

    Tasks(
        lessonNumber=2,
        task="Подсчет положительных чисел",
        description="Напишите функцию navi(numbers), которая принимает список чисел и возвращает количество положительных чисел в списке.",
        task_cases=[
            TaskCase(input="[1, -2, 3, -4, 5]", expected_output="3"),
            TaskCase(input="[-1, -2, -3]", expected_output="0"),
            TaskCase(input="[10, 20, 30]", expected_output="3"),
            TaskCase(input="[]", expected_output="0"),
        ]
    ),

    Tasks(
        lessonNumber=3,
        task="Максимальное число в списке",
        description="Напишите функцию navi(numbers), которая принимает непустой список чисел и возвращает максимальное число. Не используйте встроенную функцию max().",
        task_cases=[
            TaskCase(input="[3, 7, 2, 9, 1]", expected_output="9"),
            TaskCase(input="[-5, -2, -10]", expected_output="-2"),
            TaskCase(input="[42]", expected_output="42"),
            TaskCase(input="[100, 200, 50, 150]", expected_output="200"),
        ]
    ),

    Tasks(
        lessonNumber=4,
        task="Таблица умножения",
        description="Напишите функцию navi(n), которая принимает число n и возвращает список списков, представляющий таблицу умножения от 1 до n.",
        task_cases=[
            TaskCase(input="3", expected_output="[[1, 2, 3], [2, 4, 6], [3, 6, 9]]"),
            TaskCase(input="2", expected_output="[[1, 2], [2, 4]]"),
            TaskCase(input="1", expected_output="[[1]]"),
            TaskCase(input="4", expected_output="[[1, 2, 3, 4], [2, 4, 6, 8], [3, 6, 9, 12], [4, 8, 12, 16]]"),
        ]
    ),

    Tasks(
        lessonNumber=5,
        task="Фильтр четных чисел",
        description="Напишите функцию navi(numbers), которая принимает список чисел и возвращает новый список, содержащий только четные числа из исходного списка в том же порядке.",
        task_cases=[
            TaskCase(input="[1, 2, 3, 4, 5, 6]", expected_output="[2, 4, 6]"),
            TaskCase(input="[1, 3, 5, 7]", expected_output="[]"),
            TaskCase(input="[10, 15, 20, 25]", expected_output="[10, 20]"),
            TaskCase(input="[]", expected_output="[]"),
        ]
    ),

    Tasks(
        lessonNumber=6,
        task="Проверка на простое число",
        description="Напишите функцию navi(n), которая принимает целое число n (n >= 2) и возвращает True, если число простое, и False в противном случае. Простое число делится только на 1 и само на себя.",
        task_cases=[
            TaskCase(input="7", expected_output="True"),
            TaskCase(input="10", expected_output="False"),
            TaskCase(input="2", expected_output="True"),
            TaskCase(input="17", expected_output="True"),
        ]
    ),

    Tasks(
        lessonNumber=7,
        task="Числа Фибоначчи до N",
        description="Напишите функцию navi(n), которая принимает число n и возвращает список всех чисел Фибоначчи, не превышающих n. Последовательность начинается с 0 и 1.",
        task_cases=[
            TaskCase(input="10", expected_output="[0, 1, 1, 2, 3, 5, 8]"),
            TaskCase(input="1", expected_output="[0, 1, 1]"),
            TaskCase(input="50", expected_output="[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]"),
            TaskCase(input="0", expected_output="[0]"),
        ]
    ),
    Tasks(
        lessonNumber=8,
        task="Спиральная матрица",
        description="Напишите функцию navi(n), которая принимает число n и возвращает матрицу n×n, заполненную числами от 1 до n² по спирали (по часовой стрелке, начиная с верхнего левого угла).",
        task_cases=[
            TaskCase(input="3", expected_output="[[1, 2, 3], [8, 9, 4], [7, 6, 5]]"),
            TaskCase(input="1", expected_output="[[1]]"),
            TaskCase(input="2", expected_output="[[1, 2], [4, 3]]"),
            TaskCase(input="4", expected_output="[[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]"),
        ]
    )
]

def get_all_tasks():
    return TASKS_DB

def get_task(id: int):
    for task in TASKS_DB:
        if task.lessonNumber == id:
            return task
    return None
