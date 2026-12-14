import mysql.connector

def get_connection():
    return mysql.connector.connect(host="localhost",user="root",password="kodkod",database="books")

def create_table_books():
    query = """CREATE TABLE books(
                           id INT AUTO_INCREMENT PRIMARY KEY,
                           title VARCHAR(50) NOT NULL,
                           author VARCHAR(50) NOT NULL,
                           price DECIMAL(10,2) NOT NULL,
                           stock INT NOT NULL,
                           category VARCHAR(50) NOT NULL);"""
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(query)
        connection.commit()

    except Exception as e:
        print("Eroor: ",e)
    finally:
        connection.close()

def is_empty():
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM books")
        result = cursor.fetchall()
        if len(result)==0:
            return True
        return False
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()

def add_books():
    chek_books = is_empty()
    if chek_books == False:
        return {"status":"have books"}
    
    try:
        query = """INSERT INTO books(title,author,price,stock,category) VALUES
                                     ('Hobit','Jon',55.0,50,'children'),
                                     ('animols','Klara',59.0,60,'children'),
                                     ('How to be strong','Amos',68.0,100,'olders'),
                                     ('Home','Denial',89.0,90,'tinagere'),
                                     ('Read pepole','David',99.0,60,'Psicholgy');"""
        
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(query)
        connection.commit()
        return "hi"
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()



def show_booksi(query):
    try:

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query)
        return cursor.fetchall()
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()


def show_booki(booki_id):
    try:
        query = "SELECT * FROM books WHERE id = %s"
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query,(booki_id,))
        return cursor.fetchone()
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()

def chek_book(id_book):
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM books")
        all_books = cursor.fetchall()
        for dicti in all_books:
            if int(dicti["id"]) == int(id_book):
                return dicti
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()





def add_booki(booki):
    try:
        query = """ INSERT INTO books(title,author,price,stock,category)
                    VALUES (%s,%s,%s,%s,%s)"""
        values = (booki["title"],booki["author"],booki["price"],booki["stock"],booki["category"])
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(query,values)
        connection.commit()
        
        send = chek_book(cursor.lastrowid)
        return send
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()


def update_booki(bookti,bookti_id):
    try:
        query = "UPDATE books SET title = %s, author = %s, price=%s , stock = %s,category = %s WHERE id = %s"
        values =  (bookti["title"],bookti["author"],bookti["price"],bookti["stock"],bookti["category"],bookti_id)
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query,values)
        connection.commit()
        return 
        # send = chek_book(bookti_id)
        # return chek_book(bookti_id)
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()

def delete_booki(booki_id):
    try:
        query = "DELETE FROM books WHERE id = %s"
        connection= get_connection()
        cursor = connection.cursor()
        cursor.execute(query,(booki_id,))
        connection.commit()
        return 
    except Exception as e:
        print("Error: ",e)
    finally:
        connection.close()








