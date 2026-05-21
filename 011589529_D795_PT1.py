import csv
import time
import heapq
from collections import defaultdict

def load_data():
    with open('ambulance.csv', 'r') as f:
        ambulances = list(csv.DictReader(f))
    with open('call_priority.csv', 'r') as f:
        priorities = {row['Call Type']: int(row['Priority']) for row in csv.DictReader(f)}
    with open('calls.csv', 'r') as f:
        calls = list(csv.DictReader(f))
    with open('location_network.csv', 'r') as f:
        network = list(csv.DictReader(f))
    return ambulances, priorities, calls, network

def build_graph(network):
    graph = defaultdict(dict)
    for row in network:
        u, v = row['Start'], row['End']
        weight = float(row['Travel Time']) + float(row['Traffic Delay'])
        graph[u][v] = weight
    return graph

def dijkstra(graph, start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    previous = {node: None for node in graph}
    
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        if current_node == end:
            break
        if current_dist > distances[current_node]:
            continue
            
        for neighbor, weight in graph[current_node].items():
            dist = current_dist + weight
            if dist < distances.get(neighbor, float('inf')):
                distances[neighbor] = dist
                previous[neighbor] = current_node
                heapq.heappush(pq, (dist, neighbor))
                
    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = previous.get(curr)
    path.reverse()
    return distances.get(end, float('inf')), path

def run_simulation_pt1():
    ambulances, priorities, calls, network = load_data()
    graph = build_graph(network)
    
    for c in calls:
        c['Priority'] = priorities.get(c['Call Type'], 99)
        c['Call ID'] = int(c['Call ID'])
        
    sorted_calls = sorted(calls, key=lambda x: (x['Priority'], x['Call ID']))
    
    total_algo_time = 0
    
    with open('/var/log/ambulance_call_log.csv', 'a') as log_file:
        for c in sorted_calls:
            call_loc = c['Location']
            best_amb, best_time, best_path = None, float('inf'), []
            
            for a in ambulances:
                start_loc = a['Staging Location']
                
                t0 = time.perf_counter()
                route_time, path = dijkstra(graph, start_loc, call_loc)
                t1 = time.perf_counter()
                total_algo_time += (t1 - t0)
                
                if route_time < best_time:
                    best_time = route_time
                    best_amb = a['Ambulance Number']
                    best_path = path
                    
            log_entry = f"Call ID={c['Call ID']},Call Type={c['Call Type']},Call Location={call_loc},Selected Ambulance={best_amb},Route to Call Location={' -> '.join(best_path)},Time to the Call Location={best_time:.2f}\n"
            log_file.write(log_entry)
            
    return total_algo_time

if __name__ == "__main__":
    # times = [run_simulation_pt1() for _ in range(10)]
    # avg_time = sum(times) / len(times)
    # print(f"Prototype 1 (Dijkstra) Avg Execution Time over 10 runs: {avg_time:.6f} seconds")
    pass