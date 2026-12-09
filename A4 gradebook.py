print("Aisosa Osawaru")
print("A4 assignment")
print("----------------------")

gradebook = {"John":[89,99,90],"Daniella":[78,87,91],"Michelle":[90,95,89]}
name = input("student name: ")

def print_report (name, scores):
    average = sum(scores)/len(scores)
    highest = max(scores)
    above_count = 0
    for s in scores:
        if s > average:
            above_count += 1
    sorted_scores = sorted(scores, reverse=True)
if name in gradebook:
    scores = gradebook[name]


else:
    print("The user name wasn't found")
    choice = input("Would you like to add this student? Enter Y or N: ")
    if choice.upper() == "Y":
        raw_scores = input("Enter scores separated by commas: ")
        scores = []
        for score in raw_scores.split(","):
            scores.append(int(score))
        gradebook[name] = scores
        print(name, "added")
    else:
        scores = None

if scores is not None:
    average = sum(scores) / len(scores)
    highest = max(scores)

    above_count = 0
    for s in scores:
        if s > average:
            above_count += 1

    sorted_scores = sorted(scores, reverse=True)
    print(f"sorted scores: {sorted_scores}")
    print(f"Highest score: {highest}")
    print(f"Average score: {average:.2f}")
    print(f"scores above average: {above_count}")

#Built A grade book with dictionaries

