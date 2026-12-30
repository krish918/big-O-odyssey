# Naive Solution Time: O(N*N) Space: O(N*N)
class Solution:
    def checkDuplicates(self, board_list: List[int]) -> bool:
        return len(board_list) == len(set(board_list))

    def toNum(self, item: str) -> int:
        return int(item) if (48 < ord(item) < 58) else 0

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        size: int = len(board)

        rows: List[int] = []
        cols: List[int] = []
        # setting up a 2-D array (list of lists) -  A list of N empty lists
        boxes: List[List[int]] = [[] for _ in range(size)]

        i = 0
        # checking each row and each column simultaneously for duplicate nums
        while i < size:
            j = 0
            rows = []
            cols = []
            while j < size:
                # getting the integer nums out of the list.
                row_num = self.toNum(board[i][j])
                col_num = self.toNum(board[j][i])
                
                # Get the appropriate index for boxes list.
                # Each 3x3 box is being stored as one full list inside the boxes list
                box_idx = (i // 3)*3 + (j // 3)

                # If row_num and col_num are not zero, then push the number into relavant lists
                if row_num:
                    rows.append(row_num)
                    boxes[box_idx].append(row_num)
                if col_num: cols.append(col_num)
                j = j + 1
            if not self.checkDuplicates(rows): return False
            if not self.checkDuplicates(cols): return False
            i = i + 1

        # Checking each 3x3 sub-box (stored as 1-D list) for the duplicate nums
        for box in boxes:
            if not self.checkDuplicates(box): return False

        return True





        
        
        