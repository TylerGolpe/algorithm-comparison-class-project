import time
import importlib

pt1 = importlib.import_module("011589529_D795_PT1")
pt2 = importlib.import_module("011589529_D795_PT2")

def evaluate_algorithm(routing_func, graph, ambulances, sorted_calls):
    total_pathfinding_time = 0.0
    
    for c in sorted_calls:
        call_loc = c['Location']
        best_time = float('inf')
        
        for a in ambulances:
            start_loc = a['Staging Location']
            
            t0 = time.perf_counter()
            route_time, path = routing_func(graph, start_loc, call_loc)
            t1 = time.perf_counter()
            
            total_pathfinding_time += (t1 - t0)
            
            if route_time < best_time:
                best_time = route_time
                
    return total_pathfinding_time

def run_performance_test():
    print("Initializing test environment...")
    
    ambulances, priorities, calls, network = pt1.load_data()
    graph = pt1.build_graph(network)
    
    for c in calls:
        c['Priority'] = priorities.get(c['Call Type'], 99)
        c['Call ID'] = int(c['Call ID'])
    sorted_calls = sorted(calls, key=lambda x: (x['Priority'], x['Call ID']))
    
    num_runs = 10
    dijkstra_times = []
    bellman_ford_times = []
    
    print("\nExecuting Prototype One (Dijkstra)...")
    for i in range(num_runs):
        run_time = evaluate_algorithm(pt1.dijkstra, graph, ambulances, sorted_calls)
        dijkstra_times.append(run_time)
        print(f"  Run {i+1:02d}: {run_time:.6f} seconds")
        
    print("\nExecuting Prototype Two (Bellman-Ford)...")
    for i in range(num_runs):
        run_time = evaluate_algorithm(pt2.bellman_ford, graph, ambulances, sorted_calls)
        bellman_ford_times.append(run_time)
        print(f"  Run {i+1:02d}: {run_time:.6f} seconds")
        
    avg_dijkstra = sum(dijkstra_times) / num_runs
    avg_bellman = sum(bellman_ford_times) / num_runs
    
    print("\n" + "="*50)
    print("FINAL PERFORMANCE METRICS")
    print("="*50)
    print(f"Avg Dijkstra (Prototype 1):      {avg_dijkstra:.6f} seconds")
    print(f"Avg Bellman-Ford (Prototype 2):  {avg_bellman:.6f} seconds")
    print("="*50)

if __name__ == "__main__":
    run_performance_test()