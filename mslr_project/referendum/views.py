from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from .models import Voter, ElectionCommission, Referendum, ReferendumOption, Vote, ShangriLaCitizenCode
from .forms import VoterRegistrationForm, VoterLoginForm, ECLoginForm, ReferendumForm
import hashlib


def home(request):
    """Home page"""
    return render(request, 'home.html')


def qr_test(request):
    """QR code testing page"""
    return render(request, 'qr_test.html')


def voter_register(request):
    """Voter registration view"""
    if request.method == 'POST':
        form = VoterRegistrationForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    # Create user
                    email = form.cleaned_data['email']
                    password = form.cleaned_data['password']
                    user = User.objects.create_user(
                        username=email,
                        email=email,
                        password=password
                    )
                    
                    # Create voter profile
                    voter = form.save(commit=False)
                    voter.user = user
                    voter.save()
                    
                    # Mark SCC as used
                    scc_obj = ShangriLaCitizenCode.objects.get(code=voter.scc)
                    scc_obj.is_used = True
                    scc_obj.used_by = voter
                    scc_obj.save()
                    
                    messages.success(request, 'Registration successful! You can now login.')
                    return redirect('login')
            except Exception as e:
                messages.error(request, f'Registration failed: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{error}')
    else:
        form = VoterRegistrationForm()
    
    return render(request, 'register.html', {'form': form})


def voter_login(request):
    """Voter login view"""
    # Get the last used email from cookies
    last_email = request.COOKIES.get('last_email', '')
    
    if request.method == 'POST':
        form = VoterLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            remember_me = form.cleaned_data.get('remember_me', False)
            
            # Authenticate user
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                # Check if user is a voter
                try:
                    voter = Voter.objects.get(user=user)
                    login(request, user)
                    
                    response = redirect('voter_dashboard')
                    
                    # Remember email in cookie if remember_me is checked
                    if remember_me:
                        response.set_cookie('last_email', email, max_age=30*24*60*60)  # 30 days
                    else:
                        response.delete_cookie('last_email')
                    
                    return response
                except Voter.DoesNotExist:
                    messages.error(request, 'Invalid credentials or not a registered voter.')
            else:
                messages.error(request, 'Invalid email or password.')
    else:
        form = VoterLoginForm(initial={'email': last_email})
    
    return render(request, 'login.html', {'form': form})


def voter_logout(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required
def voter_dashboard(request):
    """Voter dashboard - view and vote on referendums"""
    try:
        voter = Voter.objects.get(user=request.user)
    except Voter.DoesNotExist:
        messages.error(request, 'Voter profile not found.')
        return redirect('login')
    
    # Get all open referendums
    open_referendums = Referendum.objects.filter(status='open')
    
    # Get all closed referendums
    closed_referendums = Referendum.objects.filter(status='closed')
    
    # Get referendums the voter has already voted in
    voted_referendum_ids = Vote.objects.filter(voter=voter).values_list('referendum_id', flat=True)
    
    context = {
        'voter': voter,
        'open_referendums': open_referendums,
        'closed_referendums': closed_referendums,
        'voted_referendum_ids': list(voted_referendum_ids),
    }
    
    return render(request, 'voter_dashboard.html', context)


@login_required
@require_http_methods(["POST"])
def cast_vote(request, referendum_id):
    """Cast a vote for a referendum"""
    try:
        voter = Voter.objects.get(user=request.user)
    except Voter.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Voter profile not found.'})
    
    referendum = get_object_or_404(Referendum, id=referendum_id)
    
    # Check if referendum is open
    if referendum.status != 'open':
        return JsonResponse({'success': False, 'error': 'This referendum is not open for voting.'})
    
    # Check if voter has already voted
    if Vote.objects.filter(voter=voter, referendum=referendum).exists():
        return JsonResponse({'success': False, 'error': 'You have already voted in this referendum.'})
    
    # Get selected option
    option_id = request.POST.get('option_id')
    if not option_id:
        return JsonResponse({'success': False, 'error': 'Please select an option.'})
    
    option = get_object_or_404(ReferendumOption, id=option_id, referendum=referendum)
    
    try:
        with transaction.atomic():
            # Create vote
            Vote.objects.create(
                voter=voter,
                referendum=referendum,
                option=option
            )
            
            # Check if referendum should auto-close (50% threshold)
            referendum.check_auto_close()
        
        return JsonResponse({
            'success': True,
            'message': 'Your vote has been cast successfully!',
            'auto_closed': referendum.status == 'closed'
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': f'Failed to cast vote: {str(e)}'})


def ec_login(request):
    """Election Commission login view"""
    if request.method == 'POST':
        form = ECLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            # Authenticate user
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                # Check if user is EC
                try:
                    ec = ElectionCommission.objects.get(user=user)
                    login(request, user)
                    return redirect('ec_dashboard')
                except ElectionCommission.DoesNotExist:
                    messages.error(request, 'Invalid credentials or not an Election Commission account.')
            else:
                messages.error(request, 'Invalid email or password.')
    else:
        form = ECLoginForm()
    
    return render(request, 'ec_login.html', {'form': form})


@login_required
def ec_dashboard(request):
    """Election Commission dashboard"""
    try:
        ec = ElectionCommission.objects.get(user=request.user)
    except ElectionCommission.DoesNotExist:
        messages.error(request, 'Access denied. Election Commission account required.')
        return redirect('ec_login')
    
    # Get all referendums
    referendums = Referendum.objects.all().prefetch_related('options')
    
    # Calculate statistics for each referendum
    referendum_data = []
    total_registered_voters = Voter.objects.count()
    
    for ref in referendums:
        options_data = []
        for option in ref.options.all():
            vote_count = option.vote_count()
            options_data.append({
                'id': option.id,
                'text': option.option_text,
                'votes': vote_count
            })
        
        referendum_data.append({
            'referendum': ref,
            'options': options_data,
            'total_votes': ref.total_votes(),
            'can_edit': not ref.is_ever_opened
        })
    
    context = {
        'ec': ec,
        'referendum_data': referendum_data,
        'total_registered_voters': total_registered_voters,
    }
    
    return render(request, 'ec_dashboard.html', context)


@login_required
def ec_create_referendum(request):
    """Create a new referendum"""
    try:
        ec = ElectionCommission.objects.get(user=request.user)
    except ElectionCommission.DoesNotExist:
        messages.error(request, 'Access denied.')
        return redirect('ec_login')
    
    if request.method == 'POST':
        form = ReferendumForm(request.POST)
        if form.is_valid():
            referendum = form.save(commit=False)
            referendum.status = 'draft'
            referendum.save()
            
            # Create options
            options = request.POST.getlist('options[]')
            for idx, option_text in enumerate(options):
                if option_text.strip():
                    ReferendumOption.objects.create(
                        referendum=referendum,
                        option_text=option_text.strip(),
                        option_order=idx
                    )
            
            messages.success(request, 'Referendum created successfully!')
            return redirect('ec_dashboard')
    else:
        form = ReferendumForm()
    
    return render(request, 'ec_create_referendum.html', {'form': form})


@login_required
def ec_edit_referendum(request, referendum_id):
    """Edit a referendum (only if not opened yet)"""
    try:
        ec = ElectionCommission.objects.get(user=request.user)
    except ElectionCommission.DoesNotExist:
        messages.error(request, 'Access denied.')
        return redirect('ec_login')
    
    referendum = get_object_or_404(Referendum, id=referendum_id)
    
    # Check if referendum can be edited
    if referendum.is_ever_opened:
        messages.error(request, 'Cannot edit referendum after it has been opened.')
        return redirect('ec_dashboard')
    
    if request.method == 'POST':
        form = ReferendumForm(request.POST, instance=referendum)
        if form.is_valid():
            form.save()
            
            # Update options
            referendum.options.all().delete()
            options = request.POST.getlist('options[]')
            for idx, option_text in enumerate(options):
                if option_text.strip():
                    ReferendumOption.objects.create(
                        referendum=referendum,
                        option_text=option_text.strip(),
                        option_order=idx
                    )
            
            messages.success(request, 'Referendum updated successfully!')
            return redirect('ec_dashboard')
    else:
        form = ReferendumForm(instance=referendum)
    
    context = {
        'form': form,
        'referendum': referendum,
        'options': referendum.options.all()
    }
    
    return render(request, 'ec_edit_referendum.html', context)


@login_required
@require_http_methods(["POST"])
def ec_toggle_referendum(request, referendum_id):
    """Toggle referendum status (open/close)"""
    try:
        ec = ElectionCommission.objects.get(user=request.user)
    except ElectionCommission.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Access denied.'})
    
    referendum = get_object_or_404(Referendum, id=referendum_id)
    
    if referendum.status == 'draft' or referendum.status == 'closed':
        # Open the referendum
        referendum.status = 'open'
        referendum.opened_at = timezone.now()
        referendum.is_ever_opened = True
        referendum.save()
        message = 'Referendum opened successfully!'
    elif referendum.status == 'open':
        # Close the referendum
        referendum.status = 'closed'
        referendum.closed_at = timezone.now()
        referendum.save()
        message = 'Referendum closed successfully!'
    
    return JsonResponse({'success': True, 'message': message, 'new_status': referendum.status})


@login_required
@require_http_methods(["POST"])
def ec_close_referendum(request, referendum_id):
    """Manually close a referendum"""
    try:
        ec = ElectionCommission.objects.get(user=request.user)
    except ElectionCommission.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Access denied.'})
    
    referendum = get_object_or_404(Referendum, id=referendum_id)
    
    if referendum.status == 'open':
        referendum.status = 'closed'
        referendum.closed_at = timezone.now()
        referendum.save()
        return JsonResponse({'success': True, 'message': 'Referendum closed successfully!'})
    else:
        return JsonResponse({'success': False, 'error': 'Referendum is not open.'})
