from calculator import add, multiply

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    # 验证 add(-1,1) 结果等于 0
    assert add(-1, 1) == 0

# 再加乘法的测试，题目说另外两个测试
def test_multiply_positive():
    assert multiply(3, 4) == 12

def test_multiply_zero():
    assert multiply(2, 0) == 0
