import itertools as it
import json
import sys
from pathlib import Path

import networkx as nx

DATA = json.loads((Path(__file__).resolve().parents[1] /
                   "results/input.json").read_text())


def flow(rows, priced):
    g = nx.DiGraph()
    for u, v, cap, *cost in rows:
        g.add_edge(u, v, capacity=cap, weight=cost[0] if cost else 0)
    if priced:
        f = nx.max_flow_min_cost(g, "s", "t")
    else:
        _, f = nx.maximum_flow(g, "s", "t",
                               flow_func=nx.algorithms.flow.edmonds_karp)
    value = sum(f["s"].values())
    for v in g:
        balance = sum(f[v].values()) - sum(f[u][v] for u in g.predecessors(v))
        assert balance == {"s": value, "t": -value}.get(v, 0)
    assert all(0 <= f[u][v] <= cap for u, v, cap, *_ in rows)
    # Check every source-side subset, independently of the solver.
    nodes = sorted(set(g) - {"s", "t"})
    cuts = []
    for bits in it.product((0, 1), repeat=len(nodes)):
        side = {"s", *it.compress(nodes, bits)}
        cuts.append((sum(c for u, v, c, *_ in rows
                         if u in side and v not in side), sorted(side)))
    cut, side = min(cuts)
    assert value == cut
    print("max flow:", value, "| min cut:", cut, "| source side:", *side)
    print("flows:", " ".join(f"{u}>{v}:{f[u][v]}" for u, v, *_ in rows))
    if priced:
        cost = nx.cost_of_flow(g, f)
        # Four free arc flows determine the other three by conservation.
        caps = [r[2] for r in rows]
        prices = [r[3] for r in rows]
        best = None
        for a, b, c, d in it.product(*(range(caps[i] + 1)
                                       for i in (0, 1, 2, 4))):
            x = (a, b, c, a+c-d, d, b-c, d+b-c)
            if all(0 <= z <= k for z, k in zip(x, caps)):
                key = (-(a+b), sum(z*p for z, p in zip(x, prices)))
                best = key if best is None else min(best, key)
        assert best == (-value, cost)
        print("min cost:", cost, "| exhaustive check: PASS")
    print("capacity, conservation and all cuts: PASS")


def schedule(jobs):
    g = nx.DiGraph()
    g.add_nodes_from(jobs)
    for j, (_, pred) in jobs.items():
        g.add_edges_from((p, j) for p in pred)
    order = list(nx.topological_sort(g))
    es, ls = {}, {}
    for j in order:
        es[j] = max((es[p]+jobs[p][0] for p in g.predecessors(j)), default=0)
    end = max(es[j]+jobs[j][0] for j in jobs)
    for j in reversed(order):
        ls[j] = min((ls[k] for k in g[j]), default=end) - jobs[j][0]
    paths = [p for a in g if not g.in_degree(a) for b in g if not g[b]
             for p in nx.all_simple_paths(g, a, b)]
    length = lambda p: sum(jobs[j][0] for j in p)
    assert max(map(length, paths)) == end
    for j in jobs:
        via = [p for p in paths if j in p]
        assert es[j] == max(length(p[:p.index(j)]) for p in via)
        assert ls[j] == end - max(length(p[p.index(j):]) for p in via)
    for times in (es, ls):
        assert all(times[j]+jobs[j][0] <= times[k] for j, k in g.edges)
    print("job  ES  LS  slack")
    for j in sorted(jobs):
        print(f"{j:3} {es[j]:3} {ls[j]:3} {ls[j]-es[j]:5}")
    print("duration:", end, "| critical:",
          ", ".join("-".join(p) for p in paths if length(p) == end))
    print(f"all {len(paths)} paths and precedence constraints: PASS")


if __name__ == "__main__":
    q, = sys.argv[1:]
    if q == "1":
        flow(DATA["network1"], False)
    elif q == "2":
        rows = DATA["network2"]
        flow(rows, True)
        print("Reversed label interpretation:")
        flow([(u, v, p, c) for u, v, c, p in rows], True)
    elif q == "3":
        schedule(DATA["jobs"])
    else:
        raise SystemExit("choose 1, 2 or 3")
