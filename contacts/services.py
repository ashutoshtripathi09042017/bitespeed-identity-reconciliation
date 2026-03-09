from django.db import models
from .models import Contact

def reconcile_identity(email, phone):

    contacts = Contact.objects.filter(
        models.Q(email=email) | models.Q(phoneNumber=phone)
    )

    if not contacts.exists():
        new_contact = Contact.objects.create(
            email=email,
            phoneNumber=phone,
            linkPrecedence='primary'
        )

        return {
            "primaryContatctId": new_contact.id,
            "emails": [email] if email else [],
            "phoneNumbers": [phone] if phone else [],
            "secondaryContactIds": []
        }

    primary = contacts.filter(linkPrecedence='primary').order_by('createdAt').first()

    emails = set()
    phones = set()
    secondary_ids = []

    for c in contacts:
        if c.email:
            emails.add(c.email)

        if c.phoneNumber:
            phones.add(c.phoneNumber)

        if c.linkPrecedence == 'secondary':
            secondary_ids.append(c.id)

    if email not in emails or phone not in phones:

        new_secondary = Contact.objects.create(
            email=email,
            phoneNumber=phone,
            linkedId=primary.id,
            linkPrecedence='secondary'
        )

        secondary_ids.append(new_secondary.id)

    emails.add(email)
    phones.add(phone)

    return {
        "primaryContatctId": primary.id,
        "emails": list(emails),
        "phoneNumbers": list(phones),
        "secondaryContactIds": secondary_ids
    }