# Helper to create a linked list from a list
def create_list(arr):
    dummy = ListNode(0)
    curr = dummy
    for val in arr:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next

# Helper to print linked list
def print_list(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    print(vals)

# Example
head = create_list([1, 2, 3, 3, 4, 4, 5])
sol = Solution()
new_head = sol.deleteDuplicates(head)
print_list(new_head)  # Output: [1, 2, 5]
