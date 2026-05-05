# Nathan Todd
# CSC 231, section 001

from stack import Stack


def process_file(filename):
    stck = Stack()

    with open(filename, 'r') as f:
        text = f.read()

    for ch in text:
        if ch == '<':
            stck.pop()
        else:
            stck.push(ch)

    return stck


if __name__ == "__main__":
    stack_result = process_file('undo/undo1.txt')
    print(stack_result)

