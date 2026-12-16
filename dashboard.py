import customtkinter as ctk

from collections import deque
from queue import Queue, Empty
from threading import Thread, Event

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg
)

from monitor_service import monitor_worker


class Dashboard(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Linux System Monitor")
        self.geometry("1100x850")
        self.minsize(900, 750)

        self.queue = Queue()
        self.stop_event = Event()
        self.closing = False

        self.cpu_history = deque(maxlen=60)
        self.ram_history = deque(maxlen=60)
        self.disk_history = deque(maxlen=60)
        self.upload_history = deque(maxlen=60)
        self.download_history = deque(maxlen=60)

        self.create_interface()

        self.worker = Thread(
            target=monitor_worker,
            args=(self.queue, self.stop_event)
        )

        self.worker.start()

        self.protocol(
            "WM_DELETE_WINDOW",
            self.close_application
        )

        self.after(200, self.poll_queue)


    def create_interface(self):

        title = ctk.CTkLabel(
            self,
            text="LINUX SYSTEM MONITOR",
            font=("Arial", 26, "bold")
        )

        title.pack(pady=12)

        self.status_label = ctk.CTkLabel(
            self,
            text="Waiting for system measurements..."
        )

        self.status_label.pack(pady=3)

        cards = ctk.CTkFrame(self)
        cards.pack(fill="x", padx=20, pady=10)

        self.labels = {}

        for name in (
            "CPU", "RAM", "DISK",
            "UPLOAD", "DOWNLOAD"
        ):

            card = ctk.CTkFrame(cards)
            card.pack(
                side="left",
                expand=True,
                fill="x",
                padx=5,
                pady=8
            )

            ctk.CTkLabel(
                card,
                text=name,
                font=("Arial", 14, "bold")
            ).pack(pady=5)

            label = ctk.CTkLabel(
                card,
                text="--",
                font=("Arial", 22, "bold")
            )

            label.pack(pady=8)

            self.labels[name] = label

        graph_frame = ctk.CTkFrame(self)

        graph_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        self.figure = Figure(
            figsize=(10, 3.5),
            dpi=100,
            facecolor="#202020",
            layout="constrained"
        )

        self.resource_ax, self.network_ax = (
            self.figure.subplots(1, 2)
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=graph_frame
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        ctk.CTkLabel(
            self,
            text="TOP PROCESSES",
            font=("Arial", 18, "bold")
        ).pack(pady=5)

        self.process_box = ctk.CTkTextbox(
            self,
            height=170,
            font=("DejaVu Sans Mono", 13)
        )

        self.process_box.pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.process_box.configure(
            state="disabled"
        )

        self.alert_label = ctk.CTkLabel(
            self,
            text="No active alerts",
            text_color="#4ADE80",
            wraplength=850
        )

        self.alert_label.pack(pady=10)


    def update_dashboard(self, sample):

        self.labels["CPU"].configure(
            text=f"{sample['cpu']:.1f}%"
        )

        self.labels["RAM"].configure(
            text=f"{sample['ram']:.1f}%"
        )

        self.labels["DISK"].configure(
            text=f"{sample['disk']:.1f}%"
        )

        self.labels["UPLOAD"].configure(
            text=f"{sample['upload']:.1f} KiB/s"
        )

        self.labels["DOWNLOAD"].configure(
            text=f"{sample['download']:.1f} KiB/s"
        )

        self.status_label.configure(
            text=f"Last update (UTC): {sample['timestamp']}"
        )

        self.cpu_history.append(sample["cpu"])
        self.ram_history.append(sample["ram"])
        self.disk_history.append(sample["disk"])
        self.upload_history.append(sample["upload"])
        self.download_history.append(sample["download"])

        self.update_graphs()
        self.update_processes(sample["processes"])

        if sample["alerts"]:

            self.alert_label.configure(
                text="\n".join(sample["alerts"]),
                text_color="#EF4444"
            )

        else:

            self.alert_label.configure(
                text="No active alerts",
                text_color="#4ADE80"
            )


    def style_axis(self, axis, title, ylabel):

        axis.set_facecolor("#262626")

        axis.set_title(
            title,
            color="white"
        )

        axis.set_xlabel(
            "Recent samples",
            color="white"
        )

        axis.set_ylabel(
            ylabel,
            color="white"
        )

        axis.tick_params(colors="white")

        axis.grid(
            True,
            alpha=0.2
        )

        for spine in axis.spines.values():
            spine.set_color("#555555")


    def update_graphs(self):

        self.resource_ax.clear()
        self.network_ax.clear()

        self.resource_ax.plot(
            list(self.cpu_history),
            label="CPU",
            color="#38BDF8"
        )

        self.resource_ax.plot(
            list(self.ram_history),
            label="RAM",
            color="#C084FC"
        )

        self.resource_ax.plot(
            list(self.disk_history),
            label="Disk",
            color="#4ADE80"
        )

        self.resource_ax.set_ylim(0, 100)

        self.style_axis(
            self.resource_ax,
            "Resource Usage",
            "Usage (%)"
        )

        self.resource_ax.legend(
            loc="upper left"
        )

        self.network_ax.plot(
            list(self.upload_history),
            label="Upload",
            color="#F59E0B"
        )

        self.network_ax.plot(
            list(self.download_history),
            label="Download",
            color="#38BDF8"
        )

        self.style_axis(
            self.network_ax,
            "Network Activity",
            "KiB/s"
        )

        self.network_ax.legend(
            loc="upper left"
        )

        self.canvas.draw_idle()


    def update_processes(self, processes):

        self.process_box.configure(
            state="normal"
        )

        self.process_box.delete("1.0", "end")

        header = (
            f"{'PID':<8}"
            f"{'NAME':<25}"
            f"{'CPU %':>10}"
            f"{'RAM MiB':>12}"
            f"{'THREADS':>10}\n"
        )

        self.process_box.insert(
            "end",
            header
        )

        self.process_box.insert(
            "end",
            "-" * 65 + "\n"
        )

        for process in processes:

            row = (
                f"{process['pid']:<8}"
                f"{process['name'][:24]:<25}"
                f"{process['cpu_percent']:>10.1f}"
                f"{process['memory_mib']:>12.2f}"
                f"{process['threads']:>10}\n"
            )

            self.process_box.insert(
                "end",
                row
            )

        self.process_box.configure(
            state="disabled"
        )


    def poll_queue(self):

        if self.closing:
            return

        while True:

            try:
                kind, payload = self.queue.get_nowait()

            except Empty:
                break

            if kind == "sample":

                self.update_dashboard(payload)

            elif kind == "error":

                self.status_label.configure(
                    text=f"Monitoring error: {payload}",
                    text_color="#EF4444"
                )

        self.after(
            200,
            self.poll_queue
        )


    def close_application(self):

        if self.closing:
            return

        self.closing = True
        self.stop_event.set()

        self.status_label.configure(
            text="Stopping monitoring service..."
        )

        self.wait_for_worker()


    def wait_for_worker(self):

        if self.worker.is_alive():

            self.after(
                100,
                self.wait_for_worker
            )

        else:

            self.destroy()


def run_dashboard():

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = Dashboard()
    app.mainloop()
