from flask import Flask, render_template

app = Flask(__name__)

LIVROS = [
    {
        "id": 1,
        "titulo": "O Guia do Mochileiro das Galáxias",
        "ano": 1979,
        "sinopse": "Arthur Dent tem sua casa prestes a ser demolida para a construção de uma via expressa. Para piorar, a própria Terra está prestes a ser destruída pelos Vogons.",
        "imagem": "https://m.media-amazon.com/images/I/81MandRgHRL.jpg"
    },
    {
        "id": 2,
        "titulo": "O Restaurante no Fim do Universo",
        "ano": 1980,
        "sinopse": "Se você já cumpriu seis coisas impossíveis antes do café da manhã, por que não fechar o dia com um almoço no Restaurante no Fim do Universo?",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSrxL6qrqnugfopyE-2mEnkduz53cEo9viz0j2b9WLpj9_YMg2gO5_kfFPO&s=10"
    },
    {
        "id": 3,
        "titulo": "A Vida, o Universo e Tudo Mais",
        "ano": 1982,
        "sinopse": "Os passageiros do Coração de Ouro tentam impedir uma guerra galáctica iniciada pelos robôs assassinos do planeta Krikkit.",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQG9Q23aKV9YLdgy1wl_FdJeBQb9Eq9kSBCXVMcMk5jQIb7mMO2ckiH2W8&s=10"
    },
    {
        "id": 4,
        "titulo": "Até Mais, e Obrigado pelos Peixes!",
        "ano": 1984,
        "sinopse": "Arthur Dent retorna à Terra após anos viajando pelo espaço. A Terra parece intacta, mas todos os golfinhos desapareceram com uma estranha mensagem.",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT5mKiYfKntXhZNLIkgKFLnAzSLjYDcb0dAAgtNGjjzWuwi-YXYmYiKJZo&s=10"
    },
    {
        "id": 5,
        "titulo": "Praticamente Inofensiva",
        "ano": 1992,
        "sinopse": "Arthur, Ford, Trillian e a filha de Trillian se veem envolvidos em complicações em múltiplas dimensões paralelas.",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT5cFbkqHMhbHau9xmDb_Aaq3LbqH5dMAawYoMztP5sgg&s"
    }
]

PERSONAGENS = [
    {
        "nome": "Arthur Dent",
        "origem": "Planeta Terra (Inglaterra)",
        "personalidade": "Neurótico, rabugento, tenta entender o absurdo do universo enquanto busca uma xícara de chá descente.",
        "imagem": "https://i.pinimg.com/736x/9e/08/52/9e0852d17903dcc3c977271730bcdd97.jpg"
    },
    {
        "nome": "Ford Prefect",
        "origem": "Um pequeno planeta nas proximidades de Betelgeuse",
        "personalidade": "Excêntrico, despreocupado, curioso e apaixonado por bebidas alcoólicas intergalácticas.",
        "imagem": "https://preview.redd.it/and-a-ford-prefect-for-good-measure-v0-7re1k7773vif1.jpeg?width=1080&crop=smart&auto=webp&s=c6e03e25f695fef22a9ce789057d07cf1c7121cf"
    },
    {
        "nome": "Zaphod Beeblebrox",
        "origem": "Betelgeuse 5",
        "personalidade": "Egocêntrico, narcisista, extravagante e irresponsável. Possui duas cabeças e três braços.",
        "imagem": "https://i.pinimg.com/736x/f5/1a/a3/f51aa355436e9f6d317efe526cd6016d.jpg"
    },
    {
        "nome": "Trillian (Tricia McMillan)",
        "origem": "Planeta Terra",
        "personalidade": "Inteligente, pragmática, destemida e altamente educada. Formada em matemática e astrofísica.",
        "imagem": "https://static.wikia.nocookie.net/p__/images/3/3c/Trillian2.jpg/revision/latest/scale-to-width/360?cb=20210623104214&path-prefix=protagonist"
    },
    {
        "nome": "Marvin, o Androide Paranoide",
        "origem": "Laboratórios da Companhia Cibernética de Sirius",
        "personalidade": "Depressivo, sarcástico, genial e profundamente pessimista. Possui um cérebro do tamanho de um planeta.",
        "imagem": "https://i.pinimg.com/736x/7b/ca/c8/7bcac8345f04a153784db996878c43c8.jpg"
    }
]

CURIOSIDADES = [
    {"titulo": "A Resposta para Tudo", "desc": "O supercomputador Pensador Profundo levou 7,5 milhões de anos para calcular a resposta para a Vida, o Universo e Tudo Mais: 42."},
    {"titulo": "A Toalha é Fundamental", "desc": "Segundo o Guia, a toalha é um dos objetos mais úteis para um mochileiro galáctico."},
    {"titulo": "Poesia Vogon", "desc": "A poesia dos Vogons é considerada a terceira pior do universo."},
    {"titulo": "Trilogia de Cinco", "desc": "Douglas Adams costumava brincar chamando a saga de 'uma trilogia em cinco partes'."}
]

@app.route('/')
def index():
    return render_template('index.html', livros=LIVROS, personagens=PERSONAGENS, curiosidades=CURIOSIDADES)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)