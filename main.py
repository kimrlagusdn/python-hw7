from my_package.operation import NumberAnalyzer 

try:
    empty_analyzer = NumberAnalyzer([])
except ValueError as e:
    print(f"1. 에러 테스트 결과: {e}")

print("-" * 30)

# 정상 작동 테스트
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
analyzer = NumberAnalyzer(data)

print(f"2. 분석할 데이터: {data}")
print(f"3. 평균값: {analyzer.get_average()}")
print(f"4. 짝수 목록: {analyzer.get_evens()}")
print(f"5. 홀수 목록: {analyzer.get_odds()}")
print(f"6. 최대/최소: {analyzer.get_MaxMin()}")