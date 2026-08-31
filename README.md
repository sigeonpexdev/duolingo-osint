# duolingo-osint
![example image](image_example.png)

osint for duolingo (ouu shii 👀👀)

## what it does

takes an email and checks if its registered on duolingo. if it is it pulls whatever info is public.

shows:
- username and name
- bio and location
- xp and streaks
- connected accounts (google/facebook)
- languages theyre learning
- plus subscription status
- profile pic url

## setup

```bash
pip install requests
```

thats it

## usage

```bash
python3 duolingo.py
```

type the email when it and yeah ur gonna get the thing in return

## output example

```
[?] email: test@example.com
[*] checking test@example.com
[+] found
[+] saved lookups/duo_test_example_com_1234567890.json

Name: John Doe
Username: johndoe123
ID: 12345678
Location: America/New_York
Created: 2020-03-15
Email verified: yes
Phone: no
Plus: no
Total XP: 42069
Streak: 69
Learning: SPANISH (42069 XP, 420 crowns)
Social: Google [yes] | FB [no]
```

## notes

- duolingo changes their api sometimes. might break
- some info only shows if the user hasnt put their profile visibility on private
