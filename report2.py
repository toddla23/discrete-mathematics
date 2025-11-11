import sys

input = sys.stdin.readline


def printMatrix(matrix):
    for i in matrix:
        print(i)


def checkBooleanMatrix(arr):
    for i in arr:
        if i not in [0, 1]:
            return False
    return True


def checkReflectiveRelation(matrix: list, size: int):
    for i in range(size):
        if matrix[i][i] != 1:
            return False
    return True


def getReflectiveClosure(matrix: list, size: int):
    result = []
    for i in range(size):
        if matrix[i][i] != 1:
            result.append((i + 1, i + 1))
    return result


def checkSymmetricRelation(matrix: list, size: int):
    for i in range(size):
        for j in range(i + 1):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True


def getSymmetricRelation(matrix: list, size: int):
    result = []
    for i in range(size):
        for j in range(i + 1):
            if matrix[i][j] != matrix[j][i]:
                temp = (i + 1, j + 1) if matrix[i][j] == 0 else (j + 1, i + 1)
                result.append(temp)
    return result


def checkTransitiveRelation(matrix: list, size: int):
    for i in range(size):
        for j in range(size):
            for k in range(size):
                if matrix[i][j] == 1 and matrix[j][k] == 1:
                    if matrix[i][k] != 1:
                        return False
    return True


def getTransitiveRelation(matrix: list, size: int):
    result = []
    for i in range(size):
        for j in range(size):
            for k in range(size):
                if matrix[i][j] == 1 and matrix[j][k] == 1:
                    if matrix[i][k] != 1:
                        result.append((i + 1, k + 1))
    return result


def getEquivalenceClass(matrix: list, size: int):
    result = {}
    for i in range(size):
        temp = []
        for j in range(size):
            if matrix[i][j] == 1:
                temp.append(j + 1)

        if len(temp) != 0:
            result[i + 1] = temp

    return result


A = []
print("집합 A = {1,2,3,4,5} 에 관한 관계행렬을 입력")
print("행단위로 띄어쓰기로 구분하여 입력")
while len(A) != 5:
    temp = list(map(int, input().split(" ")))
    if len(temp) != 5 or not checkBooleanMatrix(temp):
        print("잘못된 입력입니다. 다시 입력해 주세요")
        continue
    A.append(temp)


printMatrix(A)

while True:
    print("1. 반사관계 판벌 / 2. 대칭관계 판별 / 3. 추이관계 판별 / 4. 동치관계 판별")
    t1 = int(input())
    
    if t1 == 1:
        if checkReflectiveRelation(matrix=A, size=5):
            print("반사관계입니다.")
        else:
            print("반사관계가 아닙니다. 폐포로 변환 하시겠습니까? (1. 네 / 2. 아니오)")
            t2 = int(input())
            if t2 == 1:
                result = getReflectiveClosure(matrix=A, size=5)
                print(f"추가해야할 관계: {result}")
                for a, b in result:
                    A[a - 1][b - 1] = 1
                print("결과")
                printMatrix(A)

    if t1 == 2:
        if checkSymmetricRelation(matrix=A, size=5):
            print("대칭관계입니다.")
        else:
            print("대칭관계가 아닙니다. 폐포로 변환 하시겠습니까? (1. 네 / 2. 아니오)")
            t2 = int(input())
            if t2 == 1:
                result = getSymmetricRelation(matrix=A, size=5)
                print(f"추가해야할 관계: {result}")
                for a, b in result:
                    A[a - 1][b - 1] = 1
                print("결과")
                printMatrix(A)

    if t1 == 3:
        if checkTransitiveRelation(matrix=A, size=5):
            print("추이관계입니다.")
        else:
            print("추이관계가 아닙니다. 폐포로 변환 하시겠습니까? (1. 네 / 2. 아니오)")
            t2 = int(input())
            if t2 == 1:
                result = getTransitiveRelation(matrix=A, size=5)
                print(f"추가해야할 관계: {result}")
                for a, b in result:
                    A[a - 1][b - 1] = 1
                print("결과")
                printMatrix(A)
    if t1 == 4:
        isValid = True
        if not checkReflectiveRelation(matrix=A, size=5):
            print("반사관계가 아닙니다.")
            isValid = False

        if not checkSymmetricRelation(matrix=A, size=5):
            print("대칭관계가 아닙니다.")
            isValid = False

        if not checkTransitiveRelation(matrix=A, size=5):
            print("추이관계가 아닙니다.")
            isValid = False

        if isValid:
            print(f"동치행렬 입니다. 동치류 : {getEquivalenceClass(matrix=A, size=5)}")
            break
