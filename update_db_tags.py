import sqlite3

def update_mood_tags():
    conn = sqlite3.connect('db/first_db.sqlite3')
    cursor = conn.cursor()
    
    cursor.execute("SELECT ID, TAGS FROM PRODUCT")
    products = cursor.fetchall()
    
    mood_mapping = {
        'pizza': 'comforting,social',
        'shakes_smoothies': 'refreshing,energetic',
        'bakery': 'comforting,warm',
        'pastry': 'sweet,rewarding',
        'drinks': 'refreshing,light',
        'sandwich': 'quick,balanced',
        'hamburger': 'filling,comforting',
        'fruit_salad': 'healthy,fresh',
        'veggie_salad': 'healthy,light',
        'sushi': 'focused,clean',
        'italian_pasta': 'filling,comforting',
        'middle_east_food': 'aromatic,hearty',
        'asian_dishes': 'adventurous,spicy',
        'ice_cream': 'happy,rewarding',
        'coffee': 'energetic,focused',
        'bbq': 'social,filling',
        'roast_food': 'hearty,comforting',
        'fruits': 'fresh,natural'
    }
    
    for pid, tags in products:
        tag_list = [t.strip() for t in tags.split(',')]
        mood_tags_list = []
        for tag in tag_list:
            if tag in mood_mapping:
                mood_tags_list.extend(mood_mapping[tag].split(','))
        
        # Deduplicate and merge
        all_tags = set(tag_list + mood_tags_list)
        new_tags = ','.join(all_tags)
        
        cursor.execute("UPDATE PRODUCT SET TAGS = ? WHERE ID = ?", (new_tags, pid))
    
    conn.commit()
    conn.close()
    print("Database updated with mood tags successfully.")

if __name__ == "__main__":
    update_mood_tags()
