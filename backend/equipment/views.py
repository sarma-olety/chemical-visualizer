import pandas as pd
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import EquipmentHistory
from .serializers import EquipmentHistorySerializer
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from .models import EquipmentHistory

@api_view(['POST'])
def upload_csv(request):
    file = request.FILES['file']
    df = pd.read_csv(file)

    summary = {
        "total_count": len(df),
        "avg_flowrate": df['Flowrate'].mean(),
        "avg_pressure": df['Pressure'].mean(),
        "avg_temperature": df['Temperature'].mean(),
        "type_distribution": df['Type'].value_counts().to_dict()
    }

    EquipmentHistory.objects.create(
        total_count=summary["total_count"],
        avg_flowrate=summary["avg_flowrate"],
        avg_pressure=summary["avg_pressure"],
        avg_temperature=summary["avg_temperature"]
    )

    # Keep only last 5
    if EquipmentHistory.objects.count() > 5:
        EquipmentHistory.objects.order_by('uploaded_at').first().delete()

    return Response(summary)


@api_view(['GET'])
def history(request):
    records = EquipmentHistory.objects.order_by('-uploaded_at')[:5]
    serializer = EquipmentHistorySerializer(records, many=True)
    return Response(serializer.data)



@api_view(['GET'])
def generate_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="equipment_report.pdf"'

    c = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Chemical Equipment Report")

    c.setFont("Helvetica", 12)
    y = height - 100

    latest = EquipmentHistory.objects.last()

    if latest:
        c.drawString(50, y, f"Total Equipment: {latest.total_count}")
        y -= 25
        c.drawString(50, y, f"Average Flowrate: {latest.avg_flowrate:.2f}")
        y -= 25
        c.drawString(50, y, f"Average Pressure: {latest.avg_pressure:.2f}")
        y -= 25
        c.drawString(50, y, f"Average Temperature: {latest.avg_temperature:.2f}")
    else:
        c.drawString(50, y, "No data available")

    c.showPage()
    c.save()

    return response
