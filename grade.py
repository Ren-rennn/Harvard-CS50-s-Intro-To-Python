def main():
    score = int(input("Enter Your Score: "))
    score_letter = transmutation(score)
    score_verdict = verdict(score)

    if score_verdict is None:
        print(score_letter)
    else:
        print(f"{score_letter}\n{score_verdict}")

def transmutation(score):

    if 90 <= score <= 100:
        return("Grade: A")
    elif 80 <= score < 90:
        return("Grade: B")
    elif 70 <= score < 80:
        return("Grade: C")
    elif 60 <= score < 70:
        return("Grade: D")
    elif 0 <= score < 60:
        return("Grade: F")
    else:
        return("Invalid Grade")
        

def verdict(score):
    if 60 <= score <= 100:
        return("Passed")
    elif 0 <= score < 60:
        return("Failed")
    else:
        return None
main()

'''
if 0 > score or score > 100:
        print("Invalid Grade")
'''