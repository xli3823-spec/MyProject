import cv2
import numpy as np

# 读取图像
image = cv2.imread('img_2.png')
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 二值化处理
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# 查找轮廓
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# 存储筛选后的轮廓
filtered_contours = []

for contour in contours:
    # 计算轮廓面积，去除小面积轮廓
    area = cv2.contourArea(contour)
    if area < 100:  # 面积阈值，根据实际情况调整
        continue

    # 多边形拟合
    epsilon = 0.03 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)

    # 如果近似后是六边形，则保留
    if len(approx) == 6:
        filtered_contours.append(contour)

# 绘制框选
for contour in filtered_contours:
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)  # 红色框

# 显示结果
cv2.imshow('Result', image)
cv2.waitKey(0)
cv2.destroyAllWindows()