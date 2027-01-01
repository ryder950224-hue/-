import numpy as np
import pandas as pd

def f(x, state):
    y1, y2, y3 = state
    dy1 = y2
    dy2 = y3
    dy3 = -0.5 * y1 * y3
    return np.array([dy1, dy2, dy3])

x_start = 0.0
x_end = 10.0
h_list = [1.0, 0.5, 0.1]
output_file = "blasius_rk4_results.xlsx"

with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    for h in h_list:
        steps = int(round((x_end - x_start) / h))
        x = x_start
        state = np.array([0.0, 0.0, 0.33206])
        results = [[round(x, 4), state[0], state[1], state[2]]]

        for _ in range(steps):
            k1 = f(x, state)
            k2 = f(x + 0.5 * h, state + 0.5 * h * k1)
            k3 = f(x + 0.5 * h, state + 0.5 * h * k2)
            k4 = f(x + h, state + h * k3)

            state = state + (h / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
            x = x + h

            results.append([round(x, 4), state[0], state[1], state[2]])

        df = pd.DataFrame(results, columns=['x', 'y', "y'", "y''"])
        sheet_name = f"h={h}"
        df.to_excel(writer, sheet_name=sheet_name, index=False)

        last = df.iloc[-1]
        y_end = last["y"]
        y1_end = last["y'"]
        y2_end = last["y''"]

        print(f"=== 計算結果 (步長 h = {h}) ===")
        print(f"x = {last['x']}")
        print(f"y(10)   = {y_end:.6f}")
        print(f"y'(10)  = {y1_end:.6f}")
        print(f"y''(10) = {y2_end:.6e}\n")

        print("前 5 筆數據：")
        print(df.head(5).to_string(index=False))
        print("\n後 5 筆數據：")
        print(df.tail(5).to_string(index=False))
        print("\n" + "-" * 40 + "\n")

print(f"已產生 Excel 檔案：{output_file}")
input("\n按 Enter 鍵結束程式...")
