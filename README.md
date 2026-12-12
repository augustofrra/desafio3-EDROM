# EDROM Behaviour — Desafio 3: Máquina de Estados

Implementação do **Desafio 3 – Máquina de Estados**, do processo seletivo da equipe EDROM Behaviour.

## Objetivo
Decidir a ação do robô a cada passo, usando as informações interpretadas sobre a bola e sobre uma possível queda.

## Comportamentos implementados
- `levantar_frente`: quando o robô está caído de frente.
- `levantar_costas`: quando o robô está caído de costas.
- `parar`: quando a bola está perto ou durante os 1,5 s após levantar.
- `procurar`: quando a bola não está visível.
- `andar`: quando a bola está visível e ainda está longe.

A queda tem prioridade sobre os demais comportamentos. Depois que o robô volta a ficar em pé, permanece parado por 1,5 segundo antes de retomar a busca ou o deslocamento.

## Estrutura
```text
.
├── README.md
├── conferir.py
├── requirements.txt
├── preparar_dados.py
├── dados/
│   └── cenarios_maquina.csv.gz
├── modelos/
│   └── desafio3_maquina.py
└── resultados/
    └── teste_cenarios.txt
```

## Como baixar e preparar

É necessário ter Python 3 e Git instalados. No terminal, execute:

```powershell
git clone https://github.com/augustofrra/desafio3-EDROM.git
cd desafio3-EDROM
```

(Opcional, recomendado) crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

## Como executar o Desafio 3

O arquivo de cenários está compactado para reduzir o tamanho do repositório. Primeiro, extraia o CSV:

```powershell
python preparar_dados.py
```

Depois, execute o avaliador:

```powershell
python conferir.py 3
```

O comando deve ser executado na raiz do repositório, isto é, na pasta `desafio3-EDROM`. O avaliador carrega automaticamente `modelos/desafio3_maquina.py` e lê os cenários em `dados/cenarios_maquina.csv`.

### Outros comandos úteis

Atualizar o repositório local com as alterações mais recentes:

```powershell
git pull
```

Executar o avaliador novamente após alterar o modelo:

```powershell
python conferir.py 3
```

## Resultado registrado
Nos cinco cenários fornecidos, a solução obteve **100,0% dos passos corretos**. Todos os cenários foram marcados como `OK`. O registro está em `resultados/teste_cenarios.txt`.

## Limitações conhecidas
- O campo `lado` é recebido, mas não muda a ação: a saída solicitada pelo desafio não diferencia virar para a esquerda ou para a direita.
- A lógica considera as entradas interpretadas como corretas; não trata ruído ou falhas dos sensores.
- O teste cobre os cinco cenários fornecidos, não todas as situações possíveis de um robô real.
