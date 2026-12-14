from flask import Flask, jsonify,request

app = Flask(__name__)
app.json.ensure_ascii = False
app.config['JSON_SORT_KEYS'] = False
directions = {
    "backend": {"name": "后端开发", "core": "逻辑与排错"},
    "embedded": {"name": "嵌入式", "core": "硬件与时序"},
    "somebody1":{"name":"韩信小朋友","core":"喜欢挨电"},
    "somebody2":{"name":"小唐","core":"有点糖"},
    "somebody3":{"name":"南岛主","core":"比小唐糖"},
    "somebody4":{"name":"游乐王子","core":"骚"},
    "somebody5":{"name":"mc","core":"喜欢mc,现在好像移情别恋了"},
    "somebody6":{"name":"脑哥","core":"很有脑"},
    "somebody7":{"name":"郑要加颗星","core":"网瘾少年"}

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