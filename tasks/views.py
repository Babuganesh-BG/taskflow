from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def task_list(request):
    query = request.GET.get('q')
    filter_type = request.GET.get('filter')

    tasks = Task.objects.all()

    # 🔍 Search
    if query:
        tasks = tasks.filter(title__icontains=query)

    # 🎯 Filter
    if filter_type == 'completed':
        tasks = tasks.filter(completed=True)
    elif filter_type == 'pending':
        tasks = tasks.filter(completed=False)

    # ➕ Add Task
    if request.method == "POST":
        title = request.POST.get('title')
        priority = request.POST.get('priority')
        due_date = request.POST.get('due_date')

        if title:
            Task.objects.create(
                title=title,
                priority=priority,
                due_date=due_date if due_date else None
            )
        return redirect('task_list')

    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def complete_task(request, id):
    if request.method == "POST":
        task = get_object_or_404(Task, id=id)
        task.completed = True
        task.save()
    return redirect('task_list')


def delete_task(request, id):
    if request.method == "POST":
        task = get_object_or_404(Task, id=id)
        task.delete()
    return redirect('task_list')


def edit_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        task.title = request.POST.get('title')
        task.priority = request.POST.get('priority')
        task.due_date = request.POST.get('due_date')
        task.save()
        return redirect('task_list')

    return render(request, 'tasks/edit.html', {'task': task})