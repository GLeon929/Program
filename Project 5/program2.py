def reverse_sentence(text):
    words = text.split()
    reversed_list = []

    for i in range(len(words) - 1, -1, -1):
        reversed_list.append(words[i])
    return " ".join(reversed_list)


def main():
    user_input = input("Enter a sentence: ")
    if len(user_input) > 0:
        print(f"Reversed: {reverse_sentence(user_input)}")
    else:
        print("No input provided.")


main()
  