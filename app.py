from flask import Flask, jsonify,request

app = Flask(__name__)
app.json.ensure_ascii = False

directions = {
    "backend": {"name": "后端开发", "core": "逻辑与排错"},
    "embedded": {"name": "嵌入式", "core": "硬件与时序"}
}

@app.route('/api/directions')
def get_all():
    return jsonify(directions)

@app.route('/api/directions/<name>')
def get_one(name):
    if name in directions:
        return jsonify(directions[name])
    return jsonify({"error": "找不到这个方向，触发404了"}), 404

@app.route('/api/search')
def search():
    # 获取url上的查询参数 q
    q = request.args.get("q", "")
    result = {}
    # 遍历字典
    for key, item in directions.items():
        if q in item["name"] or q in item["core"]:
            result[key] = item
    return jsonify(result)

if __name__ == '__main__':
    if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)