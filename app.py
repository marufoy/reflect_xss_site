from flask import Flask, request, render_template_string

app = Flask(__name__)

# Reflected XSS用のテンプレート
# 検索ワードをそのまま画面に表示（反射）させる仕組み
REFLECTED_TEMPLATE = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>商品検索</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <main class="container">
        <h1>商品検索</h1>
        <p class="lead">気になるキーワードを入力してください。</p>
        <form class="search-form" method="GET" action="/search">
            <input type="text" name="q" placeholder="検索ワードを入力" value="{{ query }}">
            <button type="submit">検索</button>
        </form>
        {% if query %}
            <section class="result">
                {# ここでエスケープせずに表示（反射）させるのが脆弱性 #}
                <h2>「{{ query | safe }}」の検索結果：0件</h2>
                <p>お探しのワードは見つかりませんでした。</p>
            </section>
        {% endif %}
    </main>
</body>
</html>
"""

@app.route('/search')
def search():
    query = request.args.get('q', '')
    return render_template_string(REFLECTED_TEMPLATE, query=query)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)