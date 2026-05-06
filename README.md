📄 Leitor de PDF - Separador automático de páginas

------------------------------------------------------------------------

1. O que é este programa?

O Leitor de PDF é um programa simples feito em Python que lê um arquivo
PDF com várias páginas e o separa automaticamente, gerando um arquivo
individual para cada página.

------------------------------------------------------------------------

2. Estrutura de pastas

Após a instalação, sua pasta deverá estar organizada dessa maneira:

📁 Leitor de PDF/
├── split_pdf.py ← o executável principal
├── LEIA-ME.md ← este guia
├── 📁 PDF lidos/ ← coloque o PDF aqui
└── 📁 PDF gerados/ ← os resultados saem aqui

Importante:
- A pasta “PDF gerados” é criada automaticamente pelo programa caso não exista.
- A pasta “PDF lidos” deve ser criada manualmente (uma única vez) antes de executar o programa.

------------------------------------------------------------------------

3. Pré-requisitos

3.1 Python

O Python é necessário para rodar o programa.

1.  Acesse: https://www.python.org/downloads
2.  Clique em Download Python
3.  Abra o instalador

IMPORTANTE: marque a opção “Add Python to PATH”

4.  Clique em Install Now

------------------------------------------------------------------------

3.2 Biblioteca pypdf

Abra o cmd e execute:

pip install pypdf

------------------------------------------------------------------------

4. Como usar o programa

4.1 Prepare o PDF
	1.  Coloque o PDF na pasta "PDF lidos"
	2.  Certifique-se de que há apenas um arquivo

4.2 Execute o programa - split_pdf.py

4.3 Pegue os resultados - Indicados na pasta "PDF gerados"

------------------------------------------------------------------------

5. Dúvidas comuns

O programa não abre / aparece erro 'python não reconhecido'
→ O Python não está instalado corretamente ou a opção "Add Python to PATH" não foi marcada durante a instalação. Reinstale o Python seguindo o passo 3.1 com atenção.

Aparece erro 'No module named pypdf'
→ A biblioteca pypdf não foi instalada. Abra o terminal e rode novamente: pip install pypdf

Nenhum arquivo foi gerado na pasta 'PDF gerados'
→ Verifique se o arquivo PDF está dentro da pasta "PDF lidos" e se há apenas um PDF nessa pasta.
