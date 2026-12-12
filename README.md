# EDROM Behaviour — Desafio 3: Máquina de Estados

Implementação do **Desafio 3 – Máquina de Estados**, do processo seletivo da equipe EDROM Behaviour.

## Objetivo
Decidir a ação do robô a cada passo, usando as informações interpretadas sobre a bola e sobre uma possível queda.

## Tipo de máquina escolhido
Foi utilizada uma **máquina de estados finitos (FSM)**. A decisão é organizada por prioridades e mantém o estado e o tempo de espera após a recuperação.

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

## Como executar
No terminal, dentro desta pasta:

```powershell
python -m pip install -r requirements.txt
python preparar_dados.py
python conferir.py 3
```

O arquivo de cenários está compactado para reduzir o tamanho do repositório. O script `preparar_dados.py` o extrai para o CSV esperado pelo avaliador.

## Resultado
Nos cinco cenários fornecidos, a solução obteve **100,0% dos passos corretos**. Todos os cenários foram marcados como `OK`. O registro está em `resultados/teste_cenarios.txt`.

## Limitações conhecidas
- O campo `lado` é recebido, mas não muda a ação: a saída solicitada pelo desafio não diferencia virar para a esquerda ou para a direita.
- A lógica considera as entradas interpretadas como corretas; não trata ruído ou falhas dos sensores.
- O teste cobre os cinco cenários fornecidos, não todas as situações possíveis de um robô real.
