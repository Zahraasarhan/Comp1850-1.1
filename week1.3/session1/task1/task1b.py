# Week 1.3, Session 1: Task 1b

fruit = ['apple','pear','banana','orange']

# loop through the list
while fruit:
	print(fruit.pop())


# Why does this work?
# The loop contines until the list is empty.

# What features of Python does it rely on?
# It relies on truthy and falsy values and the pop() method.
# A non-empty list is True in a Boolean context.\ An empty list is False in a Boolean context.