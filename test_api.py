import requests
import time

# 测试 API 服务
def test_api():
    print("测试 API 服务...")
    
    # 测试健康检查端点
    health_url = "http://localhost:8000/health"
    response = requests.get(health_url)
    print(f"健康检查: {response.status_code} - {response.json()}")
    
    # 测试根端点
    root_url = "http://localhost:8000/"
    response = requests.get(root_url)
    print(f"根端点: {response.status_code} - {response.json()}")

if __name__ == "__main__":
    test_api()
