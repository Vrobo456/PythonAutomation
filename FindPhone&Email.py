import pyperclip, re
# 1
phone_re = re.compile(r'''(
    (\d{3}|\(\d{3}\))?  # area code
    (\s|-|\.)?   # separator, optional
    (\d{3}) # first 3 digits
    (\s|-|\.)   # another separator, not optional 
    (\d{4}) # last 4 digits
    (\s*(ext|x|ext\.)\s*(\d{2,5}))? # extention
    )''', re.VERBOSE)
#2
email_re = re.compile(r'''(
    [a-zA-Z0-9._%+-]+   # first half of the email
    @   # @ symbol
    [a-zA-Z0-9.-]+  # second half of the email
    (\.[a-zA-Z]{2,4})   # dot.something
    )''', re.VERBOSE)

# 3
text = str(pyperclip.paste())
matches = []
for groups in phone_re.findall(text):
    phone_num = '-'.join([groups[1], groups[3],groups[5]])
    if groups[6] != '':
        phone_num += ' x' + groups[6]
    matches.append(phone_num)

for groups in email_re.findall(text):
    matches.append(groups[0])

# 4
if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('Copied to clipboartd:')
    print('\n'.join(matches))
else:
    print('No phone numbers or email addresses found')
