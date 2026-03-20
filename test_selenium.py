from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# 경로설정
chrome_driver_path = "C:\\selenium\\chromedriver.exe"

# Service 객체 생성
service = Service(executable_path=chrome_driver_path)

# Chrome 열기
driver = webdriver.Chrome(service=service)

# -----------------------------
# 테스트할 사이트 열기 (로그인 페이지 예제)
driver.get("https://example.com/login")  # 실제 테스트 사이트 URL로 변경하기
time.sleep(3)

try:
    username_input = driver.find_element(By.ID, "username")
    username_input.send_keys("test_user")  # 테스트용 아이디 입력

    password_input = driver.find_element(By.ID, "password")
    password_input.send_keys("test_pass")  # 테스트용 비밀번호 입력

    # 로그인 버튼 클릭
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()
    time.sleep(3)

    # 로그인 성공 확인 (예시)
    if "Dashboard" in driver.title:
        print("로그인 성공")
    else:
        print("로그인 실패")

except Exception as e:
    print("테스트 중 오류", e)

finally:
    driver.quit()