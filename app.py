from flask import Flask , request , render_template , jsonify

app = Flask(__name__)
given_word = ''

@app.route('/', methods=['GET'])
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    print(f"Username received by the server: {username}")
    password = request.form.get('password')
    return render_template('result.html', username=username)

@app.route('/case_change/<word>', methods = ['GET','POST'])
def cc(word):
    global given_word
    given_word = word
    changed = word.swapcase()
    return jsonify({'Your word' : word, 'Changed to' : changed}) 

@app.route('/get_word', methods =['GET'])
def last_word_used():
    return jsonify({'given_word' : given_word})

@app.route('/delete' , methods =['Delete'])
def remove_word():
    global given_word
    d=given_word
    given_word = 'NILL'
    return f'Your word : {d} is successfully deleted!'


if __name__ == '__main__':
    app.run(debug=True)
