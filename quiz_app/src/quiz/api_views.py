import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from .models import Exam, Question, Choice

def serialize_exam(exam):
    return {
        "id": exam.id,
        "title": exam.title,
        "description": exam.description,
        "created_date": exam.created_date.isoformat(),
        "question_count": exam.get_question_count(),
    }

def serialize_question(q):
    return {
        "id": q.id,
        "text": q.text,
        "choices": [{"id": c.id, "text": c.text, "is_correct": c.is_correct} for c in q.choices.all()]
    }

def exam_with_questions(exam):
    return {
        **serialize_exam(exam),
        "questions": [serialize_question(q) for q in exam.questions.all()],
    }

def exams_list(request):
    return JsonResponse([serialize_exam(e) for e in Exam.objects.all().order_by('-created_date')], safe=False)

@csrf_exempt
def exams_list_create(request):
    if request.method == 'GET':
        return exams_list(request)
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
        except json.JSONDecodeError:
            return HttpResponseBadRequest("Invalid JSON")
        title = data.get('title')
        description = data.get('description', '')
        if not title:
            return HttpResponseBadRequest("Title is required")
        exam = Exam.objects.create(title=title, description=description)
        return JsonResponse(serialize_exam(exam), status=201)
    return HttpResponseBadRequest("Unsupported method")

def exam_detail(request, exam_id):
    exam = get_object_or_404(Exam, id=exam_id)
    return JsonResponse(exam_with_questions(exam))

@csrf_exempt
def questions_create(request, exam_id):
    if request.method != 'POST':
        return HttpResponseBadRequest("Only POST")
    exam = get_object_or_404(Exam, id=exam_id)
    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return HttpResponseBadRequest("Invalid JSON")
    text = data.get('text')
    choices = data.get('choices', [])
    if not text or not isinstance(choices, list) or len(choices) < 2:
        return HttpResponseBadRequest("Provide 'text' and at least two 'choices'")
    correct_count = sum(1 for c in choices if c.get('is_correct'))
    if correct_count != 1:
        return HttpResponseBadRequest("There must be exactly one correct choice")
    q = Question.objects.create(exam=exam, text=text)
    for c in choices:
        Choice.objects.create(question=q, text=c.get('text', ''), is_correct=bool(c.get('is_correct')))
    return JsonResponse(serialize_question(q), status=201)
