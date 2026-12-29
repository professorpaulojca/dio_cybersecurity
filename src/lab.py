"""Simulador offline de decisões de autenticação. Não acessa redes ou senhas."""
from collections import Counter
from dataclasses import dataclass
import csv
from pathlib import Path

@dataclass(frozen=True)
class Event:
    account: str
    source: str
    valid: bool = False  # resultado sintético predefinido, não uma senha

# Eventos fixos e fictícios. O último evento legítimo usa outra origem.
SCENARIOS = {
    'FTP / brute force': [Event('lab-a', 'origem-a') for _ in range(4)] + [Event('lab-a', 'origem-a', True)],
    'Web / DVWA': [Event('lab-b', 'origem-b') for _ in range(4)] + [Event('lab-b', 'origem-b', True)],
    'SMB / password spraying': [Event(f'lab-{n}', 'origem-c') for n in range(1, 5)] + [Event('lab-5', 'origem-c', True)],
    'Web / credential stuffing': [Event(f'lab-{n}', 'origem-d') for n in range(1, 5)] + [Event('lab-5', 'origem-d', True)],
}

class Policy:
    def __init__(self, enabled: bool):
        self.enabled = enabled
        self.accounts = Counter()
        self.sources = Counter()

    def evaluate(self, event: Event) -> str:
        # Janela única fictícia; limites ilustrativos, não recomendações de produção.
        if self.enabled and (self.accounts[event.account] >= 3 or self.sources[event.source] >= 4):
            return 'rate_limited'
        if event.valid:
            return 'mfa_required' if self.enabled else 'accepted'
        self.accounts[event.account] += 1
        self.sources[event.source] += 1
        return 'denied'

def run():
    rows = []
    for scenario, events in SCENARIOS.items():
        for mode in ('baseline', 'protected'):
            policy = Policy(mode == 'protected')
            for i, event in enumerate(events, 1):
                rows.append((scenario, mode, i, event.account, event.source, policy.evaluate(event)))
            # Controle positivo: credencial sinteticamente válida em origem/conta não bloqueada.
            rows.append((scenario, mode, 6, 'lab-control', 'origem-controle', policy.evaluate(Event('lab-control', 'origem-controle', True))))
    return rows

def main():
    root = Path(__file__).resolve().parents[1]
    path = root / 'evidence' / 'simulation.csv'
    path.parent.mkdir(exist_ok=True)
    rows = run()
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(('scenario', 'mode', 'sequence', 'account', 'source', 'decision'))
        writer.writerows(rows)
    for mode in ('baseline', 'protected'):
        counts = Counter(r[-1] for r in rows if r[1] == mode and r[2] != 6)
        print(mode, dict(sorted(counts.items())))
    print(f'{len(rows)} eventos sintéticos; relatório: evidence/simulation.csv')

if __name__ == '__main__':
    main()
