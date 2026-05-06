import csv

# lists to store names and marks
marks = []
names = []

# using try except to avoid filenotfound error
try:
    with open("studentdata.csv","r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # using try to avoid value error
            try:
                names.append(row["name"])
                marks.append(int(row["marks"]))
            except ValueError:
                print("Skipping invalid row:",row)

    # if no valid data in file
    if len(marks) == 0:
        print("No valid data found.")
        exit()

    # doing calculations
    total=  len(marks)
    average = sum(marks) / total
    highest = max(marks)
    lowest = min(marks)

    topper = names[marks.index(highest)]

    passed = sum(1 for m in marks if m >= 40)
    failed = total - passed

    # printing performance
    print("\n \t Student Performance Report")
    print("\t --------------------------")
    print("Total Students:", total)
    print("Average Marks:", round(average))
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)
    print("Topper:", topper)
    print("Passed:", passed)
    print("Failed:", failed)

# handling file not found error
except FileNotFoundError:
    print("Error: studentdata.csv file not found.")