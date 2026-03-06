def fetch_parallel(self):
    self.completed = 0
    start = time.time()

    for city in CITIES:
        t = threading.Thread(
            target=weather_worker,
            args=(city, API_KEY, BASE_URL, self.result_queue)
        )
        t.start()

    self.root.after(100, lambda: self.process_queue(start))

def process_queue(self, start_time):
    while not self.result_queue.empty():
        result = self.result_queue.get()
        self.tree.insert("", "end", values=result)
        self.completed += 1

    if self.completed < len(CITIES):
        self.root.after(100, lambda: self.process_queue(start_time))
    else:
        elapsed = round(time.time() - start_time, 2)
        self.par_label.config(text=f"Parallel Time: {elapsed} sec")
        self.draw_chart(self.sequential_time, elapsed)
        self.status_label.config(text="Done!", fg="green")
        self.fetch_btn.config(state="normal")