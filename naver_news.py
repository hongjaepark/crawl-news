import requests
from bs4 import BeautifulSoup
import urllib3
import csv

# SSL 인증서 검증 비활성화로 인한 경고 메시지를 숨깁니다.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 1. URL과 헤더를 상수로 정의하여 가독성 및 유지보수성을 높입니다.
URL = "https://news.naver.com/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
FILENAME = "naver_news.csv"

try:
    # 2. User-Agent를 포함하여 웹사이트의 차단을 피하고, 요청의 안정성을 높입니다.
    # SSL 인증서 검증을 비활성화하여 SSLError를 우회합니다.
    response = requests.get(URL, headers=HEADERS, verify=False)
    # HTTP 오류(4xx, 5xx) 발생 시 예외를 발생시킵니다.
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'lxml')

    # 3. 더 구체적인 CSS 선택자를 사용하여 메인 콘텐츠 영역의 뉴스 제목만 선택합니다.
    title_elements = soup.select("#main_content a[href*='/main/read.naver']")

    # 4. 변수명을 더 명확하게 하고(t -> title_element), 비어있는 텍스트는 출력하지 않도록 처리합니다.
    for title_element in title_elements[:10]:   # 상위 10개만 출력
        title_text = title_element.text.strip()
        if title_text:
            print(title_text)

except requests.exceptions.RequestException as e:
    # 5. 네트워크 오류 등 요청 중에 발생할 수 있는 예외를 처리합니다.
    print(f"뉴스 데이터를 가져오는 중 오류가 발생했습니다: {e}")
    