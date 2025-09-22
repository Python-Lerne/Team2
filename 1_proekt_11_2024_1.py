print("Привет! Давай определим, какая IT-профессия тебе подходит больше всего.")

    # Вопросы с вариантами ответов
questions = [
        "Что тебе нравится больше всего в процессе создания программного продукта?",
        "Какая из следующих задач тебе кажется наиболее интересной?",
        "Какие навыки ты считаешь наиболее важными для успешной работы в IT?"
    ]

answers = [
        ["Придумывать новые идеи", "Находить и исправлять ошибки", "Анализировать данные"],
        ["Писать код", "Проектировать архитектуру системы", "Изучать поведение пользователей"],
        ["Логическое мышление", "Креативность", "Внимательность к деталям"]
    ]

user_answers = []

# Цикл для задавания вопросов
for i in range(len(questions)):
        print(questions[i])
        for j in range(len(answers[i])):
#            print(f"{j+1}. {answers[i][j]}")            
            print("{}. {}".format(j + 1, answers[i][j]))
        user_answer = int(input("Выберите номер ответа: "))
        user_answers.append(user_answer)

    # Подсчет баллов для каждой профессии
tester_score = 0
developer_score = 0
analyst_score = 0

if user_answers[0] == 2:
        tester_score += 1
elif user_answers[0] == 1:
        developer_score += 1
else:
        analyst_score += 1

if user_answers[1] == 1:
        developer_score += 1
elif user_answers[1] == 2:
        analyst_score += 1
else:
        tester_score += 1

if user_answers[2] == 3:
        tester_score += 1
elif user_answers[2] == 1:
        developer_score += 1
else:
        analyst_score += 1

    # Определение наиболее подходящей профессии
if tester_score > developer_score and tester_score > analyst_score:
        print("Тебе больше всего подходит профессия тестировщика!")
elif developer_score > tester_score and developer_score > analyst_score:
        print("Разработчик - это твоя стихия!")
else:
        print("Анализ данных - это то, что тебе нужно!")
