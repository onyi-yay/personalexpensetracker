import json, boto3, os
from decimal import Decimal

ddb = boto3.resource('dynamodb').Table('ExpenseTracker')
sns = boto3.client('sns')
TOPIC_ARN = os.environ['TOPIC_ARN']


def lambda_handler(event, context):
    body = json.loads(event.get('body', '{}'))
    user = body.get('userId', 'onyi')
    income = float(body.get('income', 0) or 0)
    expenses = body.get('expenses', [])

    spent = 0.0
    clean_expenses = []
    for e in expenses:
        cost = float(e.get('cost', 0) or 0)
        spent += cost
        clean_expenses.append({'name': e.get('name', ''), 'cost': Decimal(str(cost))})

    balance = income - spent

    ddb.put_item(Item={
        'userId': user,
        'income': Decimal(str(income)),
        'expenses': clean_expenses,
        'spent': Decimal(str(spent)),
        'balance': Decimal(str(balance))
    })

    alert_sent = False
    if income > 0 and spent >= income * 0.8:
        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='Budget alert: 80% of income spent',
            Message=f"You've spent {spent:,.0f} of {income:,.0f}. Balance left: {balance:,.0f}."
        )
        alert_sent = True

    return {
        'statusCode': 200,
        'headers': {'Access-Control-Allow-Origin': '*'},
        'body': json.dumps({'spent': spent, 'balance': balance, 'alertSent': alert_sent})
    }
