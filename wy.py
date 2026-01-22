# 导入requests库
import requests

# 设置url
url = 'https://api.yaohud.cn/api/music/wy?key=PzFxoJvFWNdZ4TvzHG7'

# 发送get请求，使用正确的参数名msg
response = requests.get(url, params={'msg': '绅士'})

# 获取响应内容
result = response.json()

# 打印结果
print(result)