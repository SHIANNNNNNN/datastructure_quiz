import random
import time
from django.shortcuts import render, redirect
from .models import Question, ScoreRecord


def make_options(question):
    original_options = [
        {"text": question.choice_a, "value": "A"},
        {"text": question.choice_b, "value": "B"},
        {"text": question.choice_c, "value": "C"},
        {"text": question.choice_d, "value": "D"},
    ]

    random.shuffle(original_options)

    display_labels = ["A", "B", "C", "D"]

    options = []
    for i, option in enumerate(original_options):
        options.append({
            "label": display_labels[i],
            "text": option["text"],
            "value": option["value"]
        })

    return options


def get_choice_text(question, answer):
    if answer == "A":
        return question.choice_a
    elif answer == "B":
        return question.choice_b
    elif answer == "C":
        return question.choice_c
    elif answer == "D":
        return question.choice_d
    return "未作答"


def difficulty_point(question):
    if question.difficulty == "Easy":
        return 1
    elif question.difficulty == "Medium":
        return 2
    elif question.difficulty == "Hard":
        return 3
    return 1


def home(request):
    total_time = 60

    if request.method == "POST" and "start_quiz" in request.POST:
        name = request.POST.get("name")
        student_id = request.POST.get("student_id")
        quiz_count = int(request.POST.get("quiz_count"))

        all_ids = list(Question.objects.values_list("id", flat=True))
        selected_ids = random.sample(all_ids, min(quiz_count, len(all_ids)))

        request.session["player_name"] = name
        request.session["student_id"] = student_id
        request.session["question_ids"] = selected_ids
        request.session["current_index"] = 0
        request.session["answers"] = {}
        request.session["start_time"] = time.time()

        return redirect("home")

    question_ids = request.session.get("question_ids")

    if request.method == "POST" and "submit_answer" in request.POST:
        current_index = request.session.get("current_index", 0)
        question_id = str(question_ids[current_index])
        user_answer = request.POST.get("answer")

        answers = request.session.get("answers", {})
        answers[question_id] = user_answer
        request.session["answers"] = answers

        if current_index + 1 >= len(question_ids):
            questions = Question.objects.filter(id__in=question_ids)

            score = 0
            difficulty_score = 0
            wrong_questions = []

            for question in questions:
                answer = answers.get(str(question.id))
                correct_answer = question.correct_answer

                if answer == correct_answer:
                    score += 1
                    difficulty_score += difficulty_point(question)
                else:
                    wrong_questions.append({
                        "question_text": question.question_text,
                        "user_answer": answer,
                        "user_choice": get_choice_text(question, answer),
                        "correct_answer": correct_answer,
                        "correct_choice": get_choice_text(question, correct_answer),
                    })

            total = len(question_ids)
            name = request.session.get("player_name", "匿名")
            student_id = request.session.get("student_id", "")

            start_time = request.session.get("start_time", time.time())
            used_time = int(time.time() - start_time)

            ScoreRecord.objects.create(
                name=name,
                student_id=student_id,
                score=score,
                total=total,
                difficulty_score=difficulty_score,
                used_time=used_time
            )

            request.session.flush()
            
            percentage = round((score / total) * 100)
            if percentage >= 90:
                comment = "🏆 資料結構高手"
            elif percentage >= 70:
                comment = "⭐ 表現優良"
            elif percentage >= 60:
                comment = "📚 持續努力"
            else:
                comment = "⚠️ 建議多複習"

            return render(request, "quiz/home.html", {
                "finished": True,
                "name": name,
                "student_id": student_id,
                "score": score,
                "total": total,
                "percentage": percentage,
                "difficulty_score": difficulty_score,
                "used_time": used_time,
                "comment": comment,
                "wrong_questions": wrong_questions
            })

        request.session["current_index"] = current_index + 1
        return redirect("home")

    if question_ids:
        current_index = request.session.get("current_index", 0)
        question = Question.objects.get(id=question_ids[current_index])

        start_time = request.session.get("start_time", time.time())
        elapsed_time = int(time.time() - start_time)
        remaining_time = max(total_time - elapsed_time, 0)

        if remaining_time <= 0:
            request.session.flush()
            return redirect("home")

        progress_percent = int(((current_index + 1) / len(question_ids)) * 100)
        is_last = current_index + 1 == len(question_ids)

        return render(request, "quiz/home.html", {
            "exam_mode": True,
            "question": question,
            "options": make_options(question),
            "number": current_index + 1,
            "total": len(question_ids),
            "progress_percent": progress_percent,
            "is_last": is_last,
            "name": request.session.get("player_name"),
            "student_id": request.session.get("student_id"),
            "remaining_time": remaining_time,
            "total_time": total_time
        })

    request.session.flush()

    return render(request, "quiz/home.html", {
    "select_mode": True,
    "question_count": Question.objects.count(),
    "record_count": ScoreRecord.objects.count()
    })


def leaderboard(request):
    records = ScoreRecord.objects.all().order_by(
        "-score",
        "-total",
        "-difficulty_score",
        "used_time",
        "created_at"
    )[:10]

    return render(request, "quiz/leaderboard.html", {
        "records": records
    })


def records(request):
    all_records = ScoreRecord.objects.all().order_by("-created_at")

    return render(request, "quiz/records.html", {
        "records": all_records
    })