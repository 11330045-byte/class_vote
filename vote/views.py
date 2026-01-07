from django.http import HttpResponse
from .models import Vote

def vote_view(request):
    if request.method == 'POST':
        Vote.objects.create(choice=request.POST.get('choice'))
    yes = Vote.objects.filter(choice='要').count()
    no = Vote.objects.filter(choice='不要').count()
    return HttpResponse(f'''
        <h1>要不要打三角洲？</h1>
        <form method="post">
            <button name="choice" value="要">要</button>
            <button name="choice" value="不要">不要</button>
        </form>
        <p>要：{yes} 票</p>
        <p>不要：{no} 票</p>
    ''')
