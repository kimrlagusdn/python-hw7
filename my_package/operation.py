class NumberAnalyzer:
    def __init__(self, data_list):
        """숫자 리스트를 받아서 초기화합니다."""
        if not data_list:
            raise ValueError("데이터 리스트가 비어있습니다.")
        self.data = data_list

    def get_average(self):
        """평균을 계산합니다."""
        return sum(self.data) / len(self.data)

    def get_evens(self):
        """짝수만 골라냅니다."""
        return [num for num in self.data if num % 2 == 0]
    
    def get_odds(self):
        """홀수만 골라냅니다."""
        return [num for num in self.data if num % 2 == 1]

    def get_MaxMin(self):
        """요약 정보를 딕셔너리로 반환합니다."""
        return {
            "max": max(self.data),
            "min": min(self.data)}