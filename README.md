# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/jmjuve/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/jmjuve/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

One line, no more than 200 characters, that a CAPTCHA challenge says
to the human trying to prove they are not a robot — for the
[make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15).

## Entry

> Please click all the traffic lights to prove you're human. I already know you're a robot -- I just like watching you try.

(121 characters — gate is 1–200, one line, in the CAPTCHA's own voice.)

## How it works

`main.py` builds the entry text, validates it against the gate (1–200
UTF-8 bytes, single line, must address the human, name the robot
suspicion, and name the CAPTCHA challenge), and writes it to
`/output/entry.txt`. Run it with:

```sh
python3 main.py
```
