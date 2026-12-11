#!/usr/bin/env python3
"""Berechnet die Ausfallrisiken für FERT-47. Benötigt nur Python und die Modelldatei."""
import argparse
from fractions import Fraction
from graphlib import TopologicalSorter
from itertools import product
import json
from math import prod
from pathlib import Path


DEFAULT = Path(__file__).resolve().parent / 'f47-netz.json'


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f'Doppelter Schlüssel: {key}')
        obj[key] = value
    return obj


def fail_number(s):
    raise ValueError(f'Keine endliche Zahl: {s}')


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'), parse_float=Fraction,
                      parse_constant=fail_number, object_pairs_hook=unique)


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Network:
    def __init__(self, model):
        self.model = model
        require((model['schema_version'], model['profile']) == ('1.0.0', 'conditional_discrete_bn'), 'Unbekanntes Format')
        ns = self.nodes = model['nodes']
        require(bool(ns), 'Keine Knoten')
        self.states, self.parents, self.tables = {}, {}, {}
        self.settings = set()
        for n, data in ns.items():
            s, p, k = data['states'], data['parents'], data['kind']
            require(len(s) >= 2 and len(s) == len(set(s)) and set(s) == set(data['state_labels']), f'{n}: Zustände')
            require(len(p) == len(set(p)) and set(p) <= ns.keys(), f'{n}: Eltern')
            require(k in {'setting', 'chance'}, f'{n}: Knotentyp')
            self.states[n], self.parents[n] = s, p
            if k == 'setting':
                require(not p and 'cpd' not in data, f'{n}: gesetzter Knoten darf weder Eltern noch CPD haben')
                self.settings.add(n)
        require(self.settings == set(model['semantics']['setting_nodes']), 'Liste gesetzter Knoten weicht ab')
        self.order = [n for n in TopologicalSorter(self.parents).static_order() if n not in self.settings]
        for n in self.order:
            table = self.tables[n] = {}
            for row in ns[n]['cpd']:
                g, p = row['given'], row['p']
                require(set(g) == set(self.parents[n]) and all(v in self.states[key] for key, v in g.items()), f'{n}: Belegung')
                key = tuple(g[k] for k in self.parents[n])
                require(key not in table, f'{n}: doppelte Belegung')
                require(set(p) == set(self.states[n]), f'{n}: fehlender Kindzustand')
                require(all(type(v) in (Fraction, int) and 0 <= v <= 1 for v in p.values()) and sum(p.values()) == 1, f'{n}: ungültige Zeilensumme/Wahrscheinlichkeit')
                table[key] = p
            require(len(table) == prod(len(self.states[p]) for p in self.parents[n]), f'{n}: unvollständige CPD')

    def _values(self, values, domain):
        require(set(values) <= domain and all(v in self.states[k] for k, v in values.items()), 'Unzulässiger Knoten/Zustand')

    def worlds(self, settings):
        require(set(settings) == self.settings, 'Alle gesetzten Knoten (A, C) genau einmal angeben')
        self._values(settings, self.settings)
        for values in product(*(self.states[n] for n in self.order)):
            obs = settings | dict(zip(self.order, values))
            mass = prod(self.tables[n][tuple(obs[p] for p in self.parents[n])][obs[n]] for n in self.order)
            yield obs, mass

    def query(self, settings, target, evidence):
        self._values(evidence, set(self.order))
        self._values(target, set(self.order))
        require(bool(target), 'Leeres Ziel')
        numerator = denominator = Fraction(0)
        for assignment, mass in self.worlds(settings):
            if all(assignment[k] == v for k, v in evidence.items()):
                denominator += mass
                if all(assignment[k] == v for k, v in target.items()):
                    numerator += mass
        require(denominator > 0, 'Befund hat Masse null; Posterior ist undefiniert')
        return numerator / denominator, denominator

    def comparison(self, evidence):
        decision = self.model['decision_rule']
        threshold = decision['maximum_probability']
        result = {}
        for c in self.states['C']:
            options = []
            for a in self.states['A']:
                p, mass = self.query({'A': a, 'C': c}, decision['target'], evidence)
                cents = self.model['options'][a]['incremental_cost_eur_cent']
                options.append({'option': a, 'risk': p, 'evidence_mass': mass,
                                'eligible': p <= threshold, 'cost_eur_cent': cents})
            best_cost = min((o['cost_eur_cent'] for o in options if o['eligible']), default=None)
            result[c] = {'options': options, 'cheapest': [o['option'] for o in options
                         if o['eligible'] and o['cost_eur_cent'] == best_cost]}
        return result


def output(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2, default=str))


def de(value, places):
    return f'{float(value):,.{places}f}'.translate(str.maketrans(',.', '.,'))


def show_table(net):
    decision = net.model['decision_rule']
    for key, title in [('primary_evidence', 'Nach der Übung: Ziel verfehlt'),
                       ('control_evidence', 'Ohne Übungsbefund')]:
        results = net.comparison(decision[key])
        print(f'\n{title} | Erster Ausfall über 24 Stunden in drei Jahren')
        print('Option   Mehrkosten       Hauptfall     Stressfall')
        for a, b in zip(results['haupt']['options'], results['stress']['options']):
            cents = a['cost_eur_cent']
            print(f"{a['option']:<6} {de(Fraction(cents, 100), 2):>12} €"
                  f" {de(a['risk'] * 100, 1):>11} % {de(b['risk'] * 100, 1):>12} %")
        print('Günstigste Option bei höchstens ' + de(100 * decision['maximum_probability'], 2) + ' % (vor Rundung):')
        for case, values in results.items():
            print('  ' + net.nodes['C']['state_labels'][case] + ': ' + (', '.join(values['cheapest']) or 'keine'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', type=Path, default=DEFAULT)
    sub = parser.add_subparsers(dest='command', required=True)
    q = sub.add_parser('query')
    q.add_argument('A', help='O0 bis O5')
    q.add_argument('C', help='haupt oder stress')
    q.add_argument('target', help='z. B. Z=schwach; mehrere Zielzustände mit Komma trennen')
    q.add_argument('evidence', nargs='*', help='z. B. B=verfehlt E=ja')
    sub.add_parser('tabelle', help='Dreijahresrisiken mit und ohne Übungsbefund')
    sub.add_parser('report', help='Vollständiger Vergleich als JSON mit exakten Brüchen')
    args = parser.parse_args()
    try:
        model = load(args.model)
        net = Network(model)
        if args.command == 'tabelle':
            show_table(net)
        elif args.command == 'query':
            target = unique(item.split('=', 1) for item in args.target.split(','))
            evidence = unique(item.split('=', 1) for item in args.evidence)
            p, mass = net.query({'A': args.A, 'C': args.C}, target, evidence)
            output({'probability_exact': p, 'probability': float(p), 'evidence_mass_exact': mass})
        else:
            examples = {}
            for q in model['example_queries']:
                p, mass = net.query(q['settings'], q['target'], q['evidence'])
                examples[q['id']] = {'probability_exact': p, 'evidence_mass_exact': mass}
            output({'examples': examples, 'after_failed_drill': net.comparison(model['decision_rule']['primary_evidence']),
                    'without_drill_evidence': net.comparison(model['decision_rule']['control_evidence'])})
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f'Ungültiges Modell oder Abfrage: {exc}\n')


if __name__ == '__main__':
    main()