# 1. 导入Flask框架（固定写法）
from flask import Flask

# 2. 初始化网站程序（固定写法）
app = Flask(__name__)

# 3. 定义网站首页（访问http://127.0.0.1:5000 看到的内容）
@app.route('/')
def home():
    # 返回HTML格式内容，实现标题、段落（替换成你的博客内容）
    return """
    <h1>束周宁的个人博客</h1>
    <p>欢迎来到我的个人网站，这是我的第一篇博客内容～</p>
    <p><a href="/about">点击查看「关于我」页面</a></p>
    """

# 4. 新增「关于我」页面（访问http://127.0.0.1:5000/about 看到的内容）
@app.route('/about')
def about():
    return """
    <h2>关于我</h2>
    <p>大家好，这是我的个人介绍页面～</p>
    <p><a href="/">返回首页</a></p>
    """

# 5. 启动网站服务（必须放在if __name__里，无副作用）
if __name__ == "__main__":
    app.run()  # 运行后终端会显示网站地址
