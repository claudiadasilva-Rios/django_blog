# blog/views/policies.py


from django.conf import settings

from django.contrib import messages

from django.core.mail import send_mail

from django.shortcuts import redirect, render

from ..forms import ContactForm

import logging






def policies(request):

  
        return render(

        request,

        'policies.html',

        {

          

            'page_title': 'Politica de privacidade'                                             

        }

    )