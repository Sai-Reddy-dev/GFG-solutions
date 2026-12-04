class Solution:
    
    def merge(self,left,right):
        out,i,j = [] , 0, 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                out.append(left[i])
                i += 1
            else:
                out.append(right[j])
                j += 1
        
        out += left[i :] + right[j :]
        return out
        
    def merge_sort(self, a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        
        left = self.merge_sort(a[:mid])
        right = self.merge_sort(a[mid:])
        return self.merge(left, right)
        
    def mergeSort(self, arr, l, r):
        # code here
        if l < r:
            arr[l : r + 1] = self.merge_sort(arr[l : r + 1])