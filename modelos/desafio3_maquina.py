"""Desafio 3 - Máquina de estados finitos (FSM) da EDROM Behaviour."""


class MaquinaEstados:
    def __init__(self):
        self.estado = 'parado'
        self.tempo_parado_ate = 0.0

    def passo(self, t, bola_vista, lado, perto, queda):
        """Decide a ação do robô em cada passo (10 vezes por segundo)."""

        # 1. Uma queda tem prioridade sobre os outros comportamentos.
        if queda == 'caido_frente':
            self.estado = 'levantar_frente'
            return 'levantar_frente'

        if queda == 'caido_costas':
            self.estado = 'levantar_costas'
            return 'levantar_costas'

        # 2. Ao voltar a ficar em pé, inicia a pausa de 1,5 segundo.
        if self.estado in ['levantar_frente', 'levantar_costas']:
            self.tempo_parado_ate = t + 1.5
            self.estado = 'parado'

        # 3. Durante a pausa, o robô não executa outro comportamento.
        if t < self.tempo_parado_ate:
            self.estado = 'parado'
            return 'parar'

        # 4. Sem enxergar a bola, o robô procura por ela.
        if not bola_vista:
            self.estado = 'procurando'
            return 'procurar'

        # 5. Se a bola está perto, o robô para.
        if perto:
            self.estado = 'parado'
            return 'parar'

        # 6. Se vê a bola e ela está longe, caminha até ela.
        self.estado = 'andando'
        return 'andar'
