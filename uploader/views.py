from django.shortcuts import render
from .forms import UploadExcelForm


def upload_excel(request):
    if request.method == 'POST':
        form = UploadExcelForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.cleaned_data['file']
            file_size_bytes = uploaded_file.size
            context = {
                'form': UploadExcelForm(),
                'file_name': uploaded_file.name,
                'file_size_bytes': file_size_bytes,
            }
            return render(request, 'uploader/upload.html', context)
    else:
        form = UploadExcelForm()

    return render(request, 'uploader/upload.html', {'form': form})
