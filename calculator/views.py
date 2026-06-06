from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from collections import Counter

def index(request):

    distance_total = None
    similarity_total = None

    if request.method == "POST":

        left_text = request.POST.get("left")
        right_text = request.POST.get("right")

        left_numbers = list(map(int, left_text.split()))
        right_numbers = list(map(int, right_text.split()))

        # DISTANCE
        left_sorted = sorted(left_numbers)
        right_sorted = sorted(right_numbers)

        distance_total = 0

        for l, r in zip(left_sorted, right_sorted):
            distance_total += abs(l - r)

        # SIMILARITY
        right_counter = Counter(right_numbers)

        similarity_total = 0

        for num in left_numbers:
            similarity_total += num * right_counter[num]

    return render(request, "calculator/index.html", {
        "distance_total": distance_total,
        "similarity_total": similarity_total
    })