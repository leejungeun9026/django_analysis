from django.shortcuts import render

# Create your views here.
def home(request):
  return render(request, 'home.html')

def dashboard(request):
  context = {}
  return render(request, 'dataset/dashboard.html', context)

def ttest_upload(request):
  context = {}
  return render(request, 'dataset/ttest_upload.html', context)