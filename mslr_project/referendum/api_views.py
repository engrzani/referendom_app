from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Referendum, ReferendumOption, Vote


@require_http_methods(["GET"])
def get_referendums_by_status(request):
    """
    REST API Endpoint: Get all referendums by status
    GET /mslr/referendums?status=open
    GET /mslr/referendums?status=closed
    """
    status = request.GET.get('status', '').lower()
    
    if status not in ['open', 'closed']:
        return JsonResponse({
            'error': 'Invalid status parameter. Must be "open" or "closed".'
        }, status=400)
    
    # Get referendums by status
    referendums = Referendum.objects.filter(status=status).prefetch_related('options')
    
    referendums_data = []
    for referendum in referendums:
        # Get options with vote counts
        options_data = []
        for option in referendum.options.all():
            vote_count = option.vote_count()
            options_data.append({
                str(option.id): option.option_text,
                "votes": str(vote_count)
            })
        
        referendum_dict = {
            "referendum_id": str(referendum.id),
            "status": referendum.status,
            "referendum_title": referendum.title,
            "referendum_desc": referendum.description,
            "referendum_options": {
                "options": options_data
            }
        }
        referendums_data.append(referendum_dict)
    
    response = {
        "Referendums": referendums_data
    }
    
    return JsonResponse(response, json_dumps_params={'indent': 3})


@require_http_methods(["GET"])
def get_referendum_detail(request, referendum_id):
    """
    REST API Endpoint: Get specific referendum details by ID
    GET /mslr/referendum/<id>/
    """
    try:
        referendum = Referendum.objects.get(id=referendum_id)
    except Referendum.DoesNotExist:
        return JsonResponse({
            'error': f'Referendum with ID {referendum_id} not found.'
        }, status=404)
    
    # Get options with vote counts
    options_data = []
    for option in referendum.options.all():
        vote_count = option.vote_count()
        options_data.append({
            str(option.id): option.option_text,
            "votes": str(vote_count)
        })
    
    response = {
        "referendum_id": str(referendum.id),
        "status": referendum.status,
        "referendum_title": referendum.title,
        "referendum_desc": referendum.description,
        "referendum_options": {
            "options": options_data
        }
    }
    
    return JsonResponse(response, json_dumps_params={'indent': 3})
