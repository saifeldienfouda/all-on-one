import re
class Stack:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def push(self,item):
        self.items.append(item)
    def pop(self):
        return self.items.pop() if not self.is_empty() else None
    def check_tags (html):
        stack = Stack()
        for tag in re.findall("<[^>]+>",html):
            if tag[1] != "/" :
                stack.push(tag[1:-1])
            else:
                if stack.is_empty() or stack.pop() != tag[2:-1]:
                    return "Invalid"
        return "Valid" if stack.is_empty() else "Invalid"

html_valid = "<html><body><h1>hi</h1></body></html>"
print(Stack.check_tags(html_valid))
html_invalid = "<html><body><h1>hi</body></html>"
print(Stack.check_tags(html_invalid))
