# Write a python program with merging list with constructor, and the print statement should be inside the class

class MergeList:
    def __init__(self, list1, list2):
        self.merged_list = list1 + list2

    def display(self):
        print("Merged List: ", self.merged_list)
list1 = [1, 2, 3]
list2 = [4, 5, 6]
merge = MergeList(list1, list2)
merge.display()