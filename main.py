from multiprocessing import Process, Queue

def square_segment(numbers, queue):
    result = [x ** 2 for x in numbers]
    queue.put(result)

def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    mid = len(numbers) // 2
    first_part = numbers[:mid]
    second_part = numbers[mid:]
    
    queue = Queue()
    
    process1 = Process(target=square_segment, args=(first_part, queue))
    process2 = Process(target=square_segment, args=(second_part, queue))
    
    process1.start()
    process2.start()
    
    result1 = queue.get()
    result2 = queue.get()
    
    process1.join()
    process2.join()
    
    final_result = result1 + result2
    print(final_result)

if __name__ == "__main__":
    main()