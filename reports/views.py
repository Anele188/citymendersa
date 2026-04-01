from django.shortcuts import render, redirect
import uuid
from datetime import datetime

def home(request):
    return redirect('reports:lodge_report')

def lodge_report(request):
    context = {
        'issue_types': [
            {'icon': '🕳️', 'name': 'Pothole', 'value': 'pothole'},
            {'icon': '💧', 'name': 'Water Leak', 'value': 'water'},
            {'icon': '⚡', 'name': 'Power Outage', 'value': 'power'},
            {'icon': '🗑️', 'name': 'Illegal Dumping', 'value': 'dumping'},
            {'icon': '🚦', 'name': 'Traffic Signal', 'value': 'traffic'},
            {'icon': '➕', 'name': 'Other', 'value': 'other'},
        ]
    }
    
    if request.method == 'POST':
        issue_type = request.POST.get('issue_type')
        location_choice = request.POST.get('location')
        address_manual = request.POST.get('address_manual')
        
        if location_choice == 'current':
            final_address = "12 Main Street, Cape Town"
        else:
            final_address = address_manual
        
        ticket_number = f"CITY-{uuid.uuid4().hex[:6].upper()}"
        current_time = datetime.now().strftime("%d %B %Y, %H:%M")
        
        request.session['report_data'] = {
            'ticket_number': ticket_number,
            'issue_type': issue_type,
            'address': final_address,
            'submitted_time': current_time,
            'estimated_response': "48 hours"
        }
        
        return redirect('reports:confirmation')
    
    return render(request, 'reports/lodge.html', context)

def confirmation(request):
    report_data = request.session.get('report_data', None)
    
    if not report_data:
        return redirect('reports:lodge_report')
    
    issue_names = {
        'pothole': 'Pothole',
        'water': 'Water Leak',
        'power': 'Power Outage',
        'dumping': 'Illegal Dumping',
        'traffic': 'Traffic Signal',
        'other': 'Other Issue'
    }
    
    context = {
        'ticket': {
            'number': report_data.get('ticket_number'),
            'issue': issue_names.get(report_data.get('issue_type'), 'Service Issue'),
            'location': report_data.get('address'),
            'time': report_data.get('submitted_time'),
            'estimated': report_data.get('estimated_response')
        },
        'status_stages': [
            {'name': 'Received', 'completed': True},
            {'name': 'Reviewed', 'completed': False},
            {'name': 'Assigned', 'completed': False},
            {'name': 'In Progress', 'completed': False},
            {'name': 'Resolved', 'completed': False},
        ]
    }
    
    return render(request, 'reports/confirmation.html', context)
