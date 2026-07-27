import sqlite3
import math
import webbrowser
from threading import Timer
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def conectar_banco():
    conexao = sqlite3.connect('banco.db')
    conexao.row_factory = sqlite3.Row
    return conexao

@app.route('/')
def catalogo():
    conexao = conectar_banco()
    
    termo_busca = request.args.get('busca', '').strip()
    filtro_estoque = request.args.get('status', 'todos')
    pagina = request.args.get('pagina', 1, type=int)
    
    itens_por_pagina = 50
    
    where_sql = " WHERE 1=1"
    parametros = []
    
    if termo_busca:
        where_sql += " AND (nome_padronizado LIKE ? OR codigo_protheus LIKE ?)"
        termo_sql = f"%{termo_busca}%"
        parametros.extend([termo_sql, termo_sql])
        
    if filtro_estoque == 'disponivel':
        where_sql += " AND estoque_atual > 0"
    elif filtro_estoque == 'zerado':
        where_sql += " AND (estoque_atual <= 0 OR estoque_atual IS NULL)"
        
    sql_count = f"SELECT COUNT(*) as total FROM produtos{where_sql}"
    total_itens = conexao.execute(sql_count, parametros).fetchone()['total']
    total_paginas = math.ceil(total_itens / itens_por_pagina) if total_itens > 0 else 1
    
    if pagina > total_paginas:
        pagina = total_paginas
    if pagina < 1:
        pagina = 1
        
    offset = (pagina - 1) * itens_por_pagina
    
    sql_produtos = f"SELECT rowid as id_reg, * FROM produtos{where_sql} ORDER BY nome_padronizado ASC LIMIT ? OFFSET ?"
    parametros_paginados = parametros + [itens_por_pagina, offset]
    produtos = conexao.execute(sql_produtos, parametros_paginados).fetchall()
    
    conexao.close()
    
    return render_template(
        'index.html', 
        produtos=produtos, 
        busca=termo_busca, 
        status=filtro_estoque,
        pagina=pagina,
        total_paginas=total_paginas,
        total_itens=total_itens
    )

@app.route('/atualizar_estoque/<int:id_reg>', methods=['POST'])
def atualizar_estoque(id_reg):
    nova_quantidade = request.form.get('quantidade', 0, type=float)
    
    conexao = conectar_banco()
    conexao.execute("UPDATE produtos SET estoque_atual = ? WHERE rowid = ?", (nova_quantidade, id_reg))
    conexao.commit()
    conexao.close()
    
    return redirect(request.referrer or url_for('catalogo'))

if __name__ == '__main__':
    def abrir_navegador():
        webbrowser.open('http://127.0.0.1:5000/')

    Timer(1, abrir_navegador).start()
    app.run(debug=False, port=5000)