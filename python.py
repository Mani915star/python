# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         numMap = {}
#         n = len(nums)

#         # Build the hash table
#         for i in range(n):
#             numMap[nums[i]] = i

#         # Find the complement
#         for i in range(n):
#             complement = target - nums[i]
#             if complement in numMap and numMap[complement] != i:
#                 return [i, numMap[complement]]

#         return []  # No solution found
    


#     sell stock
#     class Solution:
#     def maxProfit(self, prices):
#         buy = prices[0]
#         profit = 0
#         for i in range(1, len(prices)):
#             if prices[i] < buy:
#                 buy = prices[i]
#             elif prices[i] - buy > profit:
#                 profit = prices[i] - buy
#         return profit
    


#     binary search

#     class Solution(object):
#     def search(self, nums, target):
#         """
#         :type nums: List[int]
#         :type target: int
#         :rtype: int
#         """
#         left = 0
#         right = len(nums) - 1
        
#         while left <= right:
#             mid = (left + right) // 2
            
#             if nums[mid] == target:
#                 return mid
#             elif nums[mid] < target:
#                 left = mid + 1
#             else:
#                 right = mid - 1
        
#         return -1
    



#     linked list

#     class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Solution(object):
#     def reverseList(self, head):
#         prev = None  # Initialize prev as None
#         curr = head  # Start with curr at the head of the list

#         while curr:
#             temp = curr.next  # Store the next node
#             curr.next = prev  # Reverse the pointer
#             prev = curr       # Move prev forward
#             curr = temp      # Move curr forward

#         return prev  # prev is the new head of the reversed list
    

#     class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Solution(object):
#     def reverseList(self, head):
#         prev = None
#         curr = head

#         while curr:
#             temp = curr.next
#             curr.next = prev
#             prev = curr
#             curr = temp

#         return prev


# # Function to create a linked list
# def create_linked_list(values):
#     if not values:
#         return None

#     head = ListNode(values[0])
#     current = head

#     for value in values[1:]:
#         current.next = ListNode(value)
#         current = current.next

#     return head


# Function to print the linked list
# def print_linked_list(head):
#     current = head
#     while current:
#         print(current.val, end=" -> " if current.next else "")
#         current = current.next
#     print()


# # ---------------- Main Program ----------------

# n = int(input("Enter the number of nodes: "))

# values = list(map(int, input("Enter the node values separated by spaces: ").split()))

# if len(values) != n:
#     print("Error: Number of values does not match the number of nodes.")
# else:
#     head = create_linked_list(values)

#     print("Original Linked List:")
#     print_linked_list(head)

#     solution = Solution()
#     reversed_head = solution.reverseList(head)

#     print("Reversed Linked List:")
#     print_linked_list(reversed_head)


  #  search insertion position

# class Solution:
#     def searchInsert(self, nums, target):
#         left = 0
#         right = len(nums) - 1

#         while left <= right:
#             mid = (left + right) // 2

#             if nums[mid] == target:
#                 return mid
#             elif nums[mid] > target:
#                 right = mid - 1
#             else:
#                 left = mid + 1

#         return left


# nums = list(map(int, input("Enter the sorted elements: ").split()))
# if len(nums) != n:
#     print("Error: Number of elements does not match.")
# else:
#     target = int(input("Enter the target element: "))

#     obj = Solution()
#     result = obj.searchInsert(nums, target)

#     print("Search Insert Position:", result)



   # search in rotated sorted array


# class Solution:
#     def search(self, nums, target):
#         left = 0
#         right = len(nums) - 1

#         while left <= right:
#             mid = (left + right) // 2

#             # Check if target is found
#             if nums[mid] == target:
#                 return mid

#             # Left half is sorted
#             if nums[left] <= nums[mid]:
#                 if nums[left] <= target < nums[mid]:
#                     right = mid - 1
#                 else:
#                     left = mid + 1
#             # Right half is sorted
#             else:
#                 if nums[mid] < target <= nums[right]:
#                     left = mid + 1
#                 else:
#                     right = mid - 1

#         return -1


# # -------- Main Program --------
# n = int(input("Enter the number of elements: "))

# nums = list(map(int, input("Enter the rotated sorted array: ").split()))

# if len(nums) != n:
#     print("Error: Number of elements does not match.")
# else:
#     target = int(input("Enter the target element: "))

#     obj = Solution()
#     result = obj.search(nums, target)

#     print("Target Index:", result)

# #reverse linked list
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# class Solution(object):
#     def reverseList(self, head):
#         prev = None
#         curr = head

#         while curr:
#             temp = curr.next
#             curr.next = prev
#             prev = curr
#             curr = temp

#         return prev


# # Function to create a linked list
# def createLinkedList(values):
#     if not values:
#         return None

#     head = ListNode(values[0])
#     current = head

#     for value in values[1:]:
#         current.next = ListNode(value)
#         current = current.next

#     return head


# # Function to display a linked list
# def display(head):
#     current = head
#     while current:
#         print(current.val, end=" ")
#         current = current.next
#     print()


# # -------- Main Program --------
# n = int(input("Enter the number of nodes: "))

# values = list(map(int, input("Enter the node values: ").split()))

# if len(values) != n:
# #     print("Error: Number of values does not match the number of nodes.")
# # else:
# #     head = createLinkedList(values)

# #     print("Original Linked List:")
# #     display(head)

# #     obj = Solution()
# #     reversedHead = obj.reverseList(head)

# #     print("Reversed Linked List:")
# #     display(reversedHead)5


#     #merge two sorted 

# #     

#     #add two numbers

#     class ListNode:
#     def __init__(self, val=0):
#         self.val = val
#         self.next = None


# class Solution:
#     def addTwoNumbers(self, l1, l2):
#         dummy = ListNode()
#         current = dummy
#         carry = 0

#         while l1 or l2 or carry:
#             total = carry

#             if l1:
#                 total += l1.val
#                 l1 = l1.next

#             if l2:
#                 total += l2.val
#                 l2 = l2.next

#             carry = total // 10
#             current.next = ListNode(total % 10)
#             current = current.next

#         return dummy.next


# # Function to create a linked list
# def createLinkedList(values):
#     if not values:
#         return None

#     head = ListNode(values[0])
#     current = head

#     for value in values[1:]:
#         current.next = ListNode(value)
#         current = current.next

#     return head


# # Function to print a linked list
# def printLinkedList(head):
#     while head:
#         print(head.val, end=" ")
#         head = head.next
#     print()


# # -------- Main Program --------

# n1 = int(input("Enter the number of digits in Number 1: "))
# arr1 = list(map(int, input("Enter the digits (reverse order): ").split()))

# n2 = int(input("Enter the number of digits in Number 2: "))
# arr2 = list(map(int, input("Enter the digits (reverse order): ").split()))

# if len(arr1) != n1 or len(arr2) != n2:
#     print("Error: Number of digits does not match.")
# else:
#     l1 = createLinkedList(arr1)
#     l2 = createLinkedList(arr2)

#     obj = Solution()
#     result = obj.addTwoNumbers(l1, l2)

#     print("Sum Linked List (reverse order):")
#     printLinkedList(result)


    #  valid parentheses
#     
    