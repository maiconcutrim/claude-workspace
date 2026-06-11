# Pomodoro Terminal

Timer Pomodoro para o terminal, feito em Python puro — sem dependências externas.

## Como usar

```bash
python pomodoro.py
```

## Teclas

| Tecla | Ação |
|-------|------|
| `Enter` | Iniciar |
| `p` | Pausar / continuar |
| `s` | Pular sessão |
| `q` | Sair |
| `e` | Ver estatísticas |

## Configuração

Edite as constantes no topo do arquivo `pomodoro.py`:

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `WORK_MIN` | 25 | Duração do foco (minutos) |
| `SHORT_BREAK_MIN` | 5 | Pausa curta (minutos) |
| `LONG_BREAK_MIN` | 15 | Pausa longa (minutos) |
| `SESSIONS_BEFORE_LONG` | 4 | Sessões antes da pausa longa |

## Histórico

As sessões são salvas em `history.json` na mesma pasta do script.
