class PhoneNumberStack:
    def __init__(self):
        self.stack = []

    def push(self, phone_number):
        """Add a phone number to the stack"""
        self.stack.append(phone_number)
        print(f"Pushed: {phone_number}")

    def pop(self):
        """Remove and return the top phone number from the stack"""
        if self.is_empty():
            print("Stack is empty. Cannot pop.")
            return None
        return self.stack.pop()

    def peek(self):
        """Return the top phone number without removing it"""
        if self.is_empty():
            print("Stack is empty. Nothing to peek.")
            return None
        return self.stack[-1]

    def is_empty(self):
        """Check if the stack is empty"""
        return len(self.stack) == 0

    def display(self):
        """Display all phone numbers in the stack"""
        print("Phone Number Stack:")
        for number in reversed(self.stack):
            print(number)

# Example usage
stack = PhoneNumberStack()
stack.push("9876543210")
stack.push("9123456789")
stack.push("9988776655")

stack.display()

print("Top of stack:", stack.peek())
print("Popped:", stack.pop())
stack.display()
