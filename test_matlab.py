import matlab.engine

# 启动 MATLAB 引擎
eng = matlab.engine.start_matlab()

# 执行计算测试
result = eng.eval("sqrt(16) + 10")
print("MATLAB 运行结果：", result)

# 关闭引擎
eng.quit()