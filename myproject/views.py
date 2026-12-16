from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import RegistrationForm, TaskForm
from .models import Task


def register(request):
    if request.user.is_authenticated:
        return redirect('tasks')

    form = RegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Your account is ready. Welcome!')
        return redirect('tasks')

    return render(request, 'registration/register.html', {'form': form})


@require_POST
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required
def task_list(request):
    user_tasks = Task.objects.filter(user=request.user)
    return render(
        request,
        'myproject/task_list.html',
        {
            'tasks': user_tasks,
            'total_count': user_tasks.count(),
            'completed_count': user_tasks.filter(completed=True).count(),
            'pending_count': user_tasks.filter(completed=False).count(),
        },
    )


@login_required
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, 'Task created.')
        return redirect('tasks')

    return render(
        request,
        'myproject/task_form.html',
        {'form': form, 'page_title': 'Add a task', 'submit_label': 'Add task'},
    )


@login_required
def task_update(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Task updated.')
        return redirect('tasks')

    return render(
        request,
        'myproject/task_form.html',
        {'form': form, 'page_title': 'Edit task', 'submit_label': 'Save changes'},
    )


@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('tasks')

    return render(request, 'myproject/task_confirm_delete.html', {'task': task})
