class NQueens:
    def __init__(self, n):
        self.n = n
        self.board = [-1] * n
        self.solution_count = 0

    # Check constraints (Branch & Bound pruning)
    def is_safe(self, row, col):

        for i in range(row):
            # same column
            if self.board[i] == col:
                return False

            # diagonal conflict
            if abs(self.board[i] - col) == abs(i - row):
                return False

        return True

    # Backtracking function
    def solve(self, row):

        if row == self.n:
            self.solution_count += 1
            self.print_board()
            return

        for col in range(self.n):

            if self.is_safe(row, col):

                self.board[row] = col

                self.solve(row + 1)

                # backtrack
                self.board[row] = -1

    # Print solution
    def print_board(self):
        print("\nSolution", self.solution_count)

        for i in range(self.n):
            row = ["." for _ in range(self.n)]
            row[self.board[i]] = "Q"
            print(" ".join(row))


def main():

    n = int(input("Enter value of N: "))

    obj = NQueens(n)
    obj.solve(0)

    print("\nTotal solutions:", obj.solution_count)


if __name__ == "__main__":
    main()