import random
score = 0
modif = 0
def Compile(target, extras):
    target += 1 + extras
    print("Files == " + str(target))


while True:
    terminal = str(input(""))
    if terminal == "compile":
        Compile(score,modif)
        print("command finished.")
    elif terminal == "":
        pass
    elif terminal == "end":
        quit()

    else:
        print("Commands Not found. please do command 'help' for list of commands")
