from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Message, Notification
from properties.models import Property
from accounts.models import CustomUser

@login_required
def inbox(request):
    msgs = Message.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    ).order_by('-created_at')
    # Get unique conversations
    conversations = {}
    for msg in msgs:
        other = msg.receiver if msg.sender == request.user else msg.sender
        key = (min(msg.sender.id, msg.receiver.id), max(msg.sender.id, msg.receiver.id), msg.property.id)
        if key not in conversations:
            conversations[key] = {'other': other, 'property': msg.property, 'last_msg': msg}
    return render(request, 'messaging/inbox.html', {'conversations': conversations.values()})

@login_required
def send_message(request, property_id, receiver_id):
    prop = get_object_or_404(Property, pk=property_id)
    receiver = get_object_or_404(CustomUser, pk=receiver_id)
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            Message.objects.create(
                sender=request.user, receiver=receiver,
                property=prop, content=content
            )
            Notification.objects.create(
                user=receiver,
                message=f"New message from {request.user.username} about '{prop.title}'"
            )
            messages.success(request, 'Message sent!')
        return redirect('conversation', property_id=property_id, receiver_id=receiver_id)
    return redirect('property_detail', pk=property_id)

@login_required
def conversation(request, property_id, receiver_id):
    prop = get_object_or_404(Property, pk=property_id)
    other_user = get_object_or_404(CustomUser, pk=receiver_id)
    msgs = Message.objects.filter(
        property=prop
    ).filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).order_by('created_at')
    msgs.filter(receiver=request.user).update(is_read=True)
    return render(request, 'messaging/conversation.html', {
        'messages_list': msgs, 'property': prop, 'other_user': other_user
    })
