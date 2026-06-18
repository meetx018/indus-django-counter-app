from django.shortcuts import render

# Create your views here.

def counter(request):
    count = 0

    if request.method == "POST":
        count = int(request.POST.get("count", 0))

        if "increment" in request.POST:
            count += 1

        elif "decrement" in request.POST:
            count -= 1

    return render(request, "counter.html", {"count": count})