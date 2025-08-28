import streamlit as st
import database as db

st.set_page_config(page_title="Loja Virtual", page_icon="🛒", layout="wide")
db.criar_tabela()

produtos = [
    {"nome": "Celular", "preco": 1500, "imagem": "imagem/imagem1.jpg"},
    {"nome": "Notebook", "preco": 3500, "imagem": "imagem/notebook.jpg"},
    {"nome": "Fone de ouvido", "preco": 200, "imagem": "imagem/fone.jpg"},
    {"nome": "Tablet", "preco": 500, "imagem": "imagem/tablet.jpg"},
] 

st.title("🛒 Loja Virtual")
st.write("Escolha se produto:")

cols = st.columns(4)

for index, produto in enumerate(produtos):
    with cols[index % 4]:
        st.image(produto["imagem"], use_container_width=True)
        st.subheader(produto["nome"])
        st.write(f" $ {produto['preco']:.2f}")
        if st.button(f"Comprar {produto['nome']}", key=produto["nome"]):
            db.adicionar_item(produto["nome"], produto["preco"])
            st.success(f"{produto['nome']} adicionado ao carrinho!")
            
st.markdown("## Carrinho")
itens = db.listar_itens()
            
if itens:
    total = 0
    for item in itens:
        item_id, nome, preco = item
        st.write(f"{nome} - $ {preco:.2f}")
        total += preco
        if st.button(f"Remover {nome}", key=f"remover_{item_id}"):
            db.remover_item(item_id)
            st.rerun()
                        
    st.markdown(f"### Total: $ {total:.2f}")
else:
    st.write("Carrinho vazio.")