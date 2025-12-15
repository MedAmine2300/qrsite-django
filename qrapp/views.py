from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import ProfileLink
import qrcode
from io import BytesIO


def home(request):
    """
    Page d’accueil : affiche simplement le formulaire (home.html).
    """
    return render(request, "qrapp/home.html")


def qr_image(request):
    """
    Retourne l'image PNG du QR à partir des paramètres GET.
    URL : /qr-image/?data=...&fill_color=...&back_color=...&box_size=...
    """
    data = request.GET.get("data", "")
    fill_color = request.GET.get("fill_color", "#000000")
    back_color = request.GET.get("back_color", "#ffffff")
    box_size = int(request.GET.get("box_size", 10))

    if not data:
        return HttpResponse("Aucune donnée fournie", status=400)

    # Génération du QR code
    qr = qrcode.QRCode(
        version=1,
        box_size=box_size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return HttpResponse(buffer.getvalue(), content_type="image/png")


def profile_links(request, slug):
    """
    Page multi-liens : /p/<slug>/
    Affiche tous les liens associés à un profil.
    """
    profile = get_object_or_404(ProfileLink, slug=slug)
    return render(request, "qrapp/profile_links.html", {"profile": profile})
