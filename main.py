import mysql.connector

conexao = mysql.connector.connect(
    host='localhost',
    user='root',
    password='85280741Et$',
    database='crud'
)

cursor = conexao.cursor()
#CREATE
def criar_usuario(nome,email):
    sql = "INSERT INTO usuarios (nome,email) VALUES (%s,%s)"
    cursor.execute(sql, (nome,email))
    conexao.commit()
    print('Usuário criado com sucesso!')

#READ
def listar_usuarios():
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    print('Lista de usuários')
    for usuario in usuarios:
        print(f'{usuario[0]} - {usuario[1]} - {usuario[2]}')

#UPDATE
def atualizar_usuario(id,nome,email):
    sql = "UPDATE usuarios SET nome=%s,email=%s WHERE id=%s"
    cursor.execute(sql, (nome,email,id))
    conexao.commit()
    print('Usuário atualizado com sucesso!')

#DELETE
def deletar_usuario(id):
    sql = "DELETE FROM usuarios WHERE id = %s"
    cursor.execute(sql, (id,))
    conexao.commit()
    print('Usuário deletado com sucesso!')

#MENU
while True:
    print('CRUD dde usuarios')
    print('1 - Criar usuario')
    print('2 - Listar usuarios')
    print('3 - Atualizar usuario')
    print('4 - Deletar usuario')
    print('5 - Sair')

    opcao = int(input('Escolha uma opcao: '))

    if opcao == 1:
        nome = input('Nome: ')
        email = input('Email: ')
        criar_usuario(nome,email)

    elif opcao == 2:
        listar_usuarios()

    elif opcao == 3:
        id = int(input('ID: '))
        nome = input('Nome: ')
        email = input('Email: ')
        atualizar_usuario(id,nome,email)

    elif opcao == 4:
        id = int(input('ID: '))
        deletar_usuario(id)

    elif opcao == 5:
        print('SAINDO...')
        break

    else:
        print('Opcao invalida!')


cursor.close()
conexao.close()
