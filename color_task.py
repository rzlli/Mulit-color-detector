import cv2
import numpy as np

# فتح كاميرا اللابتوب الأساسية
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("خطأ: لا يمكن فتح الكاميرا")
    exit()

print("في الكيبورد q تم تشغيل الكاميرا بنجاح! لإنهاء البرنامج اضغطي على حرف")

# تعريف نطاقات الألوان في نظام HSV (الستة كاملة) مع تحديد لون المربع (BGR) لكل لون
colors_directory = {
    "Blue": {
        "lower": np.array([90, 50, 50]),
        "upper": np.array([130, 255, 255]),
        "bgr_color": (255, 0, 0)  # أزرق
    },
    "Green": {
        "lower": np.array([40, 50, 50]),
        "upper": np.array([80, 255, 255]),
        "bgr_color": (0, 255, 0)  # أخضر
    },
    "Yellow": {
        "lower": np.array([20, 100, 100]),
        "upper": np.array([30, 255, 255]),
        "bgr_color": (0, 255, 255)  # أصفر
    },
    "Red": {
        # الأحمر نحتاج نطاقين لأنه يقع في بداية ونهاية مقياس الـ Hue
        "lower1": np.array([0, 100, 100]),
        "upper1": np.array([10, 255, 255]),
        "lower2": np.array([160, 100, 100]),
        "upper2": np.array([179, 255, 255]),
        "bgr_color": (0, 0, 255)  # أحمر
    },
    "Black": {
        "lower": np.array([0, 0, 0]),
        "upper": np.array([180, 255, 50]),  # تركيز على شدة الإضاءة المنخفضة
        "bgr_color": (50, 50, 50)  # رمادي غامق لرسم المربع ليظهر على الخلفية السوداء
    },
    "White": {
        "lower": np.array([0, 0, 200]),    # تركيز على الإضاءة العالية والتشبع المنخفض
        "upper": np.array([180, 40, 255]),
        "bgr_color": (255, 255, 255)  # أبيض
    }
}

while True:
    ret, frame = cap.read()
    if not ret:
        print("خطأ: تعذر استقبال البث من الكاميرا")
        break

    # تحويل البث من نظام BGR إلى نظام HSV لتسهيل التعرف على الألوان
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # المرور على كل لون في القاموس وتطبيق الفلتر عليه
    for color_name, color_data in colors_directory.items():
        
        # معاملة خاصة للون الأحمر لأنه يمتلك نطاقين
        if color_name == "Red":
            mask1 = cv2.inRange(hsv, color_data["lower1"], color_data["upper1"])
            mask2 = cv2.inRange(hsv, color_data["lower2"], color_data["upper2"])
            mask = cv2.bitwise_or(mask1, mask2)
        else:
            # إنشاء القناع (Mask) العادي للألوان الأخرى
            mask = cv2.inRange(hsv, color_data["lower"], color_data["upper"])
        
        # البحث عن الحدود (Contours) للأجسام الملونة
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            # رفعنا الرقم قليلاً لتجنب لقط ظلال الخلفية كأجسام سوداء أو بيضاء
            if area > 1000:
                # حساب أبعاد المربع المحيط بالجسم
                x, y, w, h = cv2.boundingRect(contour)
                
                # رسم المربع حول الجسم بلونه المخصص
                cv2.rectangle(frame, (x, y), (x + w, y + h), color_data["bgr_color"], 2)
                
                # كتابة اسم اللون فوق المربع
                cv2.putText(frame, color_name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_data["bgr_color"], 2)

    # عرض النتيجة في نافذة الكاميرا
    cv2.imshow('Multi-Color Detection Task', frame)

    # إغلاق الكاميرا عند الضغط على حرف q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
cv2.waitKey(1)