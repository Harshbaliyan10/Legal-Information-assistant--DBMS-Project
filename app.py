from flask import Flask, request, jsonify, send_from_directory
import pymysql

app = Flask(__name__)

# Database Configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  
    'database': 'Nyaay'
}

# Serve the frontend
@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

# View all laws
@app.route('/laws', methods=['GET'])
def get_laws():
    try:
        conn = pymysql.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Law")
        laws = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(laws)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# View all fines/penalties
@app.route('/penalties', methods=['GET'])
def get_penalties():
    try:
        conn = pymysql.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Fine")
        penalties = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(penalties)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# View rights for a specific law
@app.route('/rights/<int:law_id>', methods=['GET'])
def get_rights(law_id):
    try:
        conn = pymysql.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Rights WHERE law_id = %s", (law_id,))
        rights = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(rights)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
#search function
@app.route('/search-laws', methods=['GET'])
def search_laws():
    keyword = request.args.get('q')
    if not keyword:
        return jsonify({'error': 'No search term provided'}), 400
    try:
        conn = pymysql.connect(**db_config)
        cursor = conn.cursor(pymysql.cursors.DictCursor)

        # Search law by keyword
        query = "SELECT * FROM Law WHERE category LIKE %s OR description LIKE %s"
        like_keyword = f"%{keyword}%"
        cursor.execute(query, (like_keyword, like_keyword))
        laws = cursor.fetchall()

        results = []
        for law in laws:
            law_id = law['law_id']

            # Fetch Fine
            cursor.execute("SELECT amount FROM Fine WHERE law_id = %s", (law_id,))
            fine = cursor.fetchone()

            # Fetch Rights
            cursor.execute("SELECT description FROM Rights WHERE law_id = %s", (law_id,))
            right = cursor.fetchone()

            results.append({
                'law_id': law_id,
                'category': law['category'],
                'law_description': law['description'],
                'fine': fine['amount'] if fine else 'Not Available',
                'right': right['description'] if right else 'Not Available'
            })

        cursor.close()
        conn.close()

        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
    

