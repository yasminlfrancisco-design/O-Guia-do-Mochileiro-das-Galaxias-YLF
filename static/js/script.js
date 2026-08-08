function alternarAba(abaId) {
    // Esconde todas as seções
    const conteudos = document.querySelectorAll('.tab-content');
    conteudos.forEach(c => c.classList.remove('active'));

    // Desativa todos os botões
    const botoes = document.querySelectorAll('.tab-btn');
    botoes.forEach(b => b.classList.remove('active'));

    // Ativa a aba e o botão clicado
    document.getElementById(abaId).classList.add('active');
    event.currentTarget.classList.add('active');
}

function abrirModal(srcImagem) {
    const modal = document.getElementById('modalImagem');
    const img = document.getElementById('imgModal');
    img.src = srcImagem;
    modal.style.display = 'flex';
}

function fecharModal() {
    const modal = document.getElementById('modalImagem');
    modal.style.display = 'none';
}