import json
import sys
from datetime import datetime

import numpy as np
from django.contrib.auth import authenticate, login
from django.db.models import Count, Func, Value, F
from django.shortcuts import render, redirect

from linkdine.apis.sync_data import LinkedInScraper
from linkdine.helper import format_description, convert_timestamps
from linkdine.models import JobPost, CustomerUser
import pandas as pd
from django.http import HttpResponseRedirect, JsonResponse

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, update_session_auth_hash


def login_page(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


class Position(Func):
    function = 'POSITION'
    template = '%(function)s(%(expressions)s)'


def sync_job(request):
    link_obj = LinkedInScraper()
    card_list = link_obj.get_job_id(2000, "python")
    try:
        link_obj.get_all_card_details(card_list)
    except Exception as e:
        print('------------>', str(e))


def home_page(request):
    objs = JobPost.objects.filter(title__icontains='python')

    # objs = JobPost.objects.filter(title__icontains='angular')
    df = pd.DataFrame(objs.values())
    # print(df.shape[0],"###########################3")

    df['url'] = df['card_id'].apply(lambda
                                        x: f'<a href="https://www.linkedin.com/jobs/search/?currentJobId={x}&keywords=data analyst&origin=SWITCH_SEARCH_VERTICAL" target="_blank">click hare</a>')
    df['apply'] = df['card_id'].apply(
        lambda x: f'<a href="http://localhost:8012/apply_position/{x}" target="_blank">apply</a>')
    df['job_description'] = df['job_description'].apply(format_description)
    df['created_at'] = pd.to_numeric(df['created_at'], errors='coerce')
    df.created_at = df['created_at'].apply(convert_timestamps)
    current_date = pd.to_datetime(datetime.now())
    df['day_ago'] = (df['created_at'] - current_date).dt.days.abs()
    df = df.loc[df['day_ago'] <= 5]
    html_table = df.to_html(classes='table table-striped table-bordered', index=False, table_id="myTable", escape=False)
    return render(request, "home.html", {"html_table": html_table})


def apply_pos(request, pos):
    try:
        link_obj = LinkedInScraper()
        response = link_obj.apply_postion(pos)
        response = json.loads(response)
        return JsonResponse(response)
    except Exception as e:
        return HttpResponseRedirect(
            f'https://www.linkedin.com/jobs/search/?currentJobId={pos}&keywords=python&origin=SWITCH_SEARCH_VERTICAL')
