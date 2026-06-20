from django.shortcuts import render
import json
from django.http import JsonResponse
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def reporters(request):

    if request.method == 'POST':

        try:

            data = json.loads(request.body)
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

    return JsonResponse(
        {
            'error': 'Method not allowed'
        },
        status=405
    )
    
@csrf_exempt
def issues(request):

    if request.method == 'POST':

        try:

            data = json.loads(request.body)

            if data['priority'] == 'critical':

                issue = CriticalIssue(
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            elif data['priority'] == 'low':

                issue = LowPriorityIssue(
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            else:

                issue = Issue(
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            issue.validate()

            with open('issues.json', 'r') as f:

                issues_data = json.load(f)

            response_data = issue.to_dict()

            response_data['message'] = issue.describe()

            issues_data.append(response_data)

            with open('issues.json', 'w') as f:

                json.dump(
                    issues_data,
                    f,
                    indent=4
                )

            return JsonResponse(
                response_data,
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

        with open('issues.json', 'r') as f:

            issues_data = json.load(f)

        issue_id = request.GET.get('id')

        status_filter = request.GET.get('status')

        if issue_id:

            for issue in issues_data:

                if issue['id'] == int(issue_id):

                    return JsonResponse(
                        issue,
                        status=200
                    )

            return JsonResponse(
                {
                    'error': 'Issue not found'
                },
                status=404
            )

        if status_filter:

            filtered = []

            for issue in issues_data:

                if issue['status'] == status_filter:

                    filtered.append(issue)

            return JsonResponse(
                filtered,
                safe=False,
                status=200
            )

        return JsonResponse(
            issues_data,
            safe=False,
            status=200
        )

    return JsonResponse(
        {
            'error': 'Method not allowed'
        },
        status=405
    )