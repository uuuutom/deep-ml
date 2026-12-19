def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    if(mode == 'column'):
        for j in range(len(matrix[0])):
            column = []

            for i in range(len(matrix)): 
                column.append(matrix[i][j])

            mean = sum(column) / len(column)
            means.append(mean)

        return means

    elif mode == 'row':
        
        for i in range (len(matrix)):
            row_sum = 0
            for j in range(len(matrix[0])):
                row_sum = row_sum + matrix[i][j]
            means.append(row_sum/len(matrix[0]))
        return means