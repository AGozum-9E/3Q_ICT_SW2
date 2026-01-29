# if-elif-else statement
from pyscript import display, document


def student_registration(e):
    document.getElementById('output').innerHTML = ''

    register = document.getElementById('register').value.lower()

    if register == 'yes':
        display(f'Eligible', target='output')
    elif register == 'no':
        display(f'Please register first.', target='output')
    else:
        display(f'Invalid input', target='output')


    eligible = document.getElementById('input1').value.lower()

    if eligible == 'yes':
        display(f'Eligible', target='output')
    elif eligible == 'no':
        display(f'Not Eligible. Submit a certificate first', target='output')
    else:
        display(f'Invalid input', target='output')

    gradensec = document.getElementById('gradensec').value.lower()

    if gradensec == "Emerald" :
        display(f'You are Yellow Tigers!', target='output')
    elif gradensec == 'Ruby':
        display(f'You are Blue Bears!', target='output')
    elif gradensec == 'Sapphire':
        display(f'You are Green Hornets!', target='output')
    elif gradensec == 'Topaz':
        display(f'You are Red Bulldogs!', target='output')
    else:
        display(f'Invalid input', target='output')
