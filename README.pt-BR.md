<p align="center">
  <img src="assets/banner.svg" alt="Rail Fence Cipher" width="100%">
</p>

<p align="center">
  <a href="README.md">🇺🇸 English</a> &nbsp;·&nbsp; <b>🇧🇷 Português</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://github.com/NONATO-03/rail-fence-cipher/actions/workflows/tests.yml/badge.svg" alt="Tests">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="Licença: MIT">
</p>

Uma implementação em Python da [Cifra Rail Fence](https://en.wikipedia.org/wiki/Rail_fence_cipher) (cifra de "cerca de trilhos"), uma cifra de transposição que codifica uma mensagem escrevendo seus caracteres em zigue-zague ao longo de um número de "trilhos" (rails) e depois lendo cada trilho da esquerda para a direita.

## Como funciona

### Codificação

Os caracteres são colocados na diagonal e descendo, ao chegar ao trilho de baixo, a direção se inverte e os caracteres sobem na diagonal até o trilho de cima, e assim por diante até o fim da string. A string codificada é obtida lendo cada trilho da esquerda para a direita:

<p align="center">
  <img src="assets/encode-diagram.svg" alt="Codificação: o texto é escrito em zigue-zague em 3 trilhos e cada trilho é lido da esquerda para a direita" width="100%">
</p>

Assim, `"WEAREDISCOVEREDFLEEATONCE"` em 3 trilhos vira `"WECRLTEERDSOEEFEAOCAIVDEN"`.

### Decodificação

A decodificação inverte esse processo, o comprimento do texto cifrado determina o padrão do zigue-zague, entao sabemos quantos caracteres pertencem a cada trilho. O texto cifrado é dividido nesses segmentos, e a mensagem é recuperada lendo a grade de volta na ordem do zigue-zague:

<p align="center">
  <img src="assets/decode-diagram.svg" alt="Decodificação: o texto cifrado é dividido em segmentos por trilho e lido de volta na ordem do zigue-zague" width="100%">
</p>

## Começando

Sem dependências, apenas Python 3.10+.

```bash
git clone https://github.com/NONATO-03/rail-fence-cipher.git
cd rail-fence-cipher
```

## Uso

### Como biblioteca

```python
from rail_fence_cipher import encode_rail_fence_cipher, decode_rail_fence_cipher

encode_rail_fence_cipher("WEAREDISCOVEREDFLEEATONCE", 3)
# 'WECRLTEERDSOEEFEAOCAIVDEN'

decode_rail_fence_cipher("WECRLTEERDSOEEFEAOCAIVDEN", 3)
# 'WEAREDISCOVEREDFLEEATONCE'
```

### Pela linha de comando

```bash
python3 -m rail_fence_cipher encode "Hello, World!" 3
# Hoo!el,Wrdl l

python3 -m rail_fence_cipher decode "Hoo!el,Wrdl l" 3
# Hello, World!
```

### Modo interativo

Execute o script sem argumentos e ele solicitará a ação, o texto e o número de trilhos:

```bash
python3 rail_fence_cipher.py
# Action (encode/decode): encode
# Text: Hello, World!
# Number of rails (>= 2): 3
# Hoo!el,Wrdl l
```

Respostas inválidas (uma ação desconhecida, um valor que não é número ou menos de dois trilhos) são solicitadas novamente até que um valor válido seja informado.

### Comportamento

- Assume-se que o número de trilhos é **>= 2**.
- Uma string vazia codifica/decodifica para uma string vazia.
- **Todos os caracteres são preservados** espaços e pontuação fazem parte da mensagem e não são filtrados.

## Testes

```bash
python3 -m unittest -v
```

A suíte cobre o exemplo clássico nas duas direções, strings vazias, dois trilhos, mais trilhos que caracteres, pontuação/espaços, ida e volta (encode→decode) para 2–11 trilhos e a CLI. Os testes também rodam a cada push via [GitHub Actions](.github/workflows/tests.yml).

## Estrutura do projeto

```
rail-fence-cipher/
├── assets/                    # diagramas SVG usados nos READMEs
│   ├── banner.svg
│   ├── encode-diagram.svg
│   └── decode-diagram.svg
├── .github/workflows/
│   └── tests.yml              # CI: roda a suíte de testes no Python 3.10–3.13
├── rail_fence_cipher.py       # funções de encode/decode + CLI
├── test_rail_fence_cipher.py  # testes unitários
├── README.md                  # versão em inglês
├── README.pt-BR.md            # este arquivo
└── LICENSE                    # MIT
```

## Licença

Distribuído sob a [Licença MIT](LICENSE).
