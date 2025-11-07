def Open(file_name, mode):
    try:
        file = open(file_name, mode)

    except:

        print("File", file_name, "wasn't opened!")
        return None

    else:

        print("File", file_name, "was opened!")
        return file


file1_name = "TF2_1.txt"
file2_name = "TF2_2.txt"



file_1_w = Open(file1_name, "w")
if file_1_w is not None:
    try:
        file_1_w.write("alalala 5423534 gofsdghdshg jsadgsg44363 sgok443t3 padjgfqf7qf7qfq37er139qe-fguq")
        print("Information was successfully added to TF2_1.txt!")
    except:
        print("Error writing to file TF2_1.txt!")
    finally:
        file_1_w.close()
        print("File TF2_1.txt was closed!")


file_2_r = Open(file1_name, "r")
file_2_w = Open(file2_name, "w")

if file_2_r != None and file_2_w != None:
    content = file_2_r.read()

    if content:
        row = 1
        line = ""
        count = 0

        content2 = content.replace(' ', '')

        for char in content2:
            if char.isdigit():
                continue

            line += char
            count += 1

            if count == 10:
                file_2_w.write(f"{row:5d}.{line}\n")
                row += 1
                line = ""
                count = 0

        if line:
            file_2_w.write(f"{row:5d}.{line}")
    else:
        print("File TF2_1.txt is empty!")

    file_2_r.close()
    file_2_w.close()
    print("Files were closed!")

file_3_r = Open(file2_name, "r")
if file_3_r is not None:
    try:
        for line in file_3_r:
            print(line.strip())
    except Exception as e:
        print(f"Error reading file")
    finally:
        file_3_r.close()
        print("File TF2_2.txt was closed!")