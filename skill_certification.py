
# skill_certification.py

import random

SKILL_QUIZZES = {

    "Python": [
        {
            "question": "Which keyword is used to define a function?",
            "options": ["func", "def", "function", "define"],
            "answer": "def"
        },
        {
            "question": "Which data type stores key-value pairs?",
            "options": ["List", "Tuple", "Dictionary", "Set"],
            "answer": "Dictionary"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "--"],
            "answer": "#"
        },
        {
            "question": "Which function returns the length of a list?",
            "options": ["count()", "size()", "len()", "length()"],
            "answer": "len()"
        },
        {
            "question": "Which keyword is used for a loop?",
            "options": ["repeat", "for", "loop", "iterate"],
            "answer": "for"
        }
    ],

    "SQL": [
        {
            "question": "Which command retrieves data?",
            "options": ["GET", "SELECT", "FETCH", "OPEN"],
            "answer": "SELECT"
        },
        {
            "question": "Which command removes a table?",
            "options": ["DELETE", "REMOVE", "DROP", "CLEAR"],
            "answer": "DROP"
        },
        {
            "question": "Which clause filters records?",
            "options": ["WHERE", "ORDER", "GROUP", "SORT"],
            "answer": "WHERE"
        },
        {
            "question": "Which function counts rows?",
            "options": ["SUM()", "COUNT()", "TOTAL()", "ROWS()"],
            "answer": "COUNT()"
        },
        {
            "question": "Which command adds records?",
            "options": ["ADD", "INSERT", "CREATE", "UPDATE"],
            "answer": "INSERT"
        }
    ],

    "HTML": [
        {
            "question": "Which tag creates a hyperlink?",
            "options": ["<link>", "<a>", "<href>", "<url>"],
            "answer": "<a>"
        },
        {
            "question": "Which tag creates a paragraph?",
            "options": ["<p>", "<para>", "<text>", "<h>"],
            "answer": "<p>"
        },
        {
            "question": "Which attribute specifies an image source?",
            "options": ["href", "link", "src", "path"],
            "answer": "src"
        },
        {
            "question": "Which tag creates a table row?",
            "options": ["<td>", "<tr>", "<th>", "<table-row>"],
            "answer": "<tr>"
        },
        {
            "question": "Which tag creates the largest heading?",
            "options": ["<h6>", "<head>", "<h1>", "<title>"],
            "answer": "<h1>"
        }
    ],

    "JavaScript": [
        {
            "question": "Which keyword declares a block-scoped variable?",
            "options": ["var", "let", "define", "dim"],
            "answer": "let"
        },
        {
            "question": "Which operator checks strict equality?",
            "options": ["=", "==", "===", "!="],
            "answer": "==="
        },
        {
            "question": "Which method prints to the console?",
            "options": ["print()", "console.log()", "echo()", "display()"],
            "answer": "console.log()"
        },
        {
            "question": "Which value represents no assigned value?",
            "options": ["null", "undefined", "zero", "empty"],
            "answer": "undefined"
        },
        {
            "question": "Which method converts JSON text into an object?",
            "options": ["JSON.parse()", "JSON.stringify()", "JSON.object()", "JSON.convert()"],
            "answer": "JSON.parse()"
        }
    ],

    "DSA": [
        {
            "question": "Which data structure follows FIFO?",
            "options": ["Stack", "Queue", "Tree", "Graph"],
            "answer": "Queue"
        },
        {
            "question": "Which data structure follows LIFO?",
            "options": ["Queue", "Array", "Stack", "Graph"],
            "answer": "Stack"
        },
        {
            "question": "What is the average time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "answer": "O(log n)"
        },
        {
            "question": "Which structure represents hierarchical data?",
            "options": ["Tree", "Queue", "Stack", "Array"],
            "answer": "Tree"
        },
        {
            "question": "Which algorithm finds the shortest path in an unweighted graph?",
            "options": ["DFS", "BFS", "Bubble Sort", "Selection Sort"],
            "answer": "BFS"
        }
    ]
}


def get_skill_quiz(skill):

    if skill not in SKILL_QUIZZES:
        return []

    return SKILL_QUIZZES[skill].copy()
    
def evaluate_skill_quiz(skill, answers):

    questions = SKILL_QUIZZES.get(skill, [])

    if not questions:
        return None

    total = len(questions)
    correct = 0
    results = []

    for index, question in enumerate(questions):

        user_answer = answers[index] if index < len(answers) else ""

        is_correct = (
            user_answer.strip().lower()
            == question["answer"].strip().lower()
        )

        if is_correct:
            correct += 1

        results.append({
            "question": question["question"],
            "your_answer": user_answer,
            "correct_answer": question["answer"],
            "is_correct": is_correct
        })

    score = round((correct / total) * 100)

    if score >= 80:
        badge = "Expert"
    elif score >= 60:
        badge = "Intermediate"
    else:
        badge = "Beginner"

    passed = score >= 60

    return {
        "skill": skill,
        "total": total,
        "correct": correct,
        "wrong": total - correct,
        "score": score,
        "badge": badge,
        "passed": passed,
        "results": results
    }
