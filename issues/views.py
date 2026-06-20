from django.shortcuts import render
import json
from django.http import JsonResponse
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue
# Create your views here.

def reporters(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        try:
            reporter = Reporter(
                data['id'],
                data['name'],
                data['email'],
                data['team']
            )
            reporter.validate()
            with open('reporters.json', 'r') as f:
                reporters = json.load(f)
            reporters.append(
                reporter.to_dict()
            )
            with open('reporters.json', 'w') as f:
                json.dump(
                    reporters,
                    f,
                    indent=4
                )
            return JsonResponse(
                reporter.to_dict(),
                status=201
            )
        except Exception as e:
            return JsonResponse(
                {
                    'error': str(e)
                },
                status=400
            )
    elif request.method == 'GET':
        with open('reporters.json', 'r') as f:
            reporters = json.load(f)
        reporter_id = request.GET.get('id')
        if reporter_id:
            for reporter in reporters:

                if reporter['id'] == int(reporter_id):

                    return JsonResponse(

                        reporter,

                        status=200

                    )

            return JsonResponse(

                {

                    'error': 'Reporter not found'

                },

                status=404

            )

        return JsonResponse(

            reporters,

            safe=False,

            status=200

        )
