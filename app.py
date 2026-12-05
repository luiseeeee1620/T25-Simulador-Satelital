import csv
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from physics import compare_orbits


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('T25 - Retardo GEO y LEO')
        self.geometry('690x400')
        self.resizable(False, False)
        self.elevation = tk.StringVar(value='90')
        self.height = tk.StringVar(value='1200')
        self.extra = tk.BooleanVar(value=False)
        self.results = []
        self.create_widgets()
        self.calculate()

    def create_widgets(self):
        frame = ttk.Frame(self, padding=14)
        frame.pack(fill='both', expand=True)

        ttk.Label(frame, text='Retardo de propagación GEO y LEO',
                  font=('Arial', 12, 'bold')).pack(anchor='w', pady=(0, 12))

        options = ttk.Frame(frame)
        options.pack(fill='x')
        ttk.Label(options, text='Elevación (°):').grid(row=0, column=0, sticky='w')
        ttk.Entry(options, textvariable=self.elevation, width=8).grid(row=0, column=1, padx=(6, 18))
        ttk.Checkbutton(options, text='Altura adicional (km)', variable=self.extra,
                        command=self.toggle_height).grid(row=0, column=2)
        self.height_entry = ttk.Entry(options, textvariable=self.height, width=9)
        self.height_entry.grid(row=0, column=3, padx=(6, 12))
        ttk.Button(options, text='Calcular', command=self.calculate).grid(row=0, column=4)
        self.toggle_height()

        columns = ('orbit', 'alt', 'distance', 'delay', 'rtt')
        self.table = ttk.Treeview(frame, columns=columns, show='headings', height=4)
        widths = (145, 95, 140, 130, 100)
        for key, title, size in zip(columns,
            ('Órbita', 'Altura (km)', 'Distancia (km)', 'Salto (ms)', 'RTT (ms)'), widths):
            self.table.heading(key, text=title)
            self.table.column(key, width=size, anchor='center')
        self.table.column('orbit', anchor='w')
        self.table.pack(fill='x', pady=(16, 10))

        ttk.Label(frame, text='RTT aproximado (ms)').pack(anchor='w')
        self.chart = tk.Canvas(frame, bg='white', height=125, highlightthickness=1,
                               highlightbackground='#d0d0d0')
        self.chart.pack(fill='x', pady=(5, 9))

        footer = ttk.Frame(frame)
        footer.pack(fill='x')
        ttk.Label(footer, text='Valores ideales de propagación; no incluyen retardo de red.',
                  font=('Arial', 8)).pack(side='left')
        ttk.Button(footer, text='Exportar CSV', command=self.export).pack(side='right')

    def toggle_height(self):
        self.height_entry.configure(state='normal' if self.extra.get() else 'disabled')

    def calculate(self):
        try:
            elevation = float(self.elevation.get().replace(',', '.'))
            custom = float(self.height.get().replace(',', '.')) if self.extra.get() else None
            self.results = compare_orbits(elevation, custom)
        except ValueError as exc:
            messagebox.showerror('Datos incorrectos', str(exc))
            return
        for item in self.table.get_children():
            self.table.delete(item)
        for name, result in self.results:
            label = name.split(' · ')[0] if ' · ' in name else name
            if name.startswith('LEO · Polar'):
                label = 'LEO polar'
            elif name.startswith('LEO · Comercial'):
                label = 'LEO comercial'
            self.table.insert('', 'end', values=(label, f'{result.altitude_km:.0f}',
                f'{result.slant_distance_km:.1f}', f'{result.one_way_ms:.2f}',
                f'{result.round_trip_ms:.2f}'))
        self.draw_chart()

    def draw_chart(self):
        c = self.chart
        c.delete('all')
        if not self.results:
            return
        max_value = max(result.round_trip_ms for _, result in self.results)
        available = 440
        row_height = 114 / len(self.results)
        for index, (name, result) in enumerate(self.results):
            y = 7 + row_height * (index + 0.5)
            label = 'LEO polar' if name.startswith('LEO · Polar') else (
                'LEO comercial' if name.startswith('LEO · Comercial') else name.split(' · ')[0])
            c.create_text(100, y, text=label, anchor='e', font=('Arial', 9))
            end = 110 + available * result.round_trip_ms / max_value
            c.create_rectangle(110, y - 8, end, y + 8, fill='#9db5d1', outline='#849bb6')
            c.create_text(end + 7, y, text=f'{result.round_trip_ms:.1f}', anchor='w',
                          font=('Arial', 9))

    def export(self):
        if not self.results:
            return
        path = filedialog.asksaveasfilename(defaultextension='.csv',
            initialfile=f'retardos_{datetime.now():%Y%m%d}.csv',
            filetypes=[('CSV', '*.csv')])
        if not path:
            return
        try:
            with open(path, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Orbita', 'Altura_km', 'Elevacion_grados',
                                 'Distancia_km', 'Salto_ms', 'RTT_ms'])
                for name, result in self.results:
                    writer.writerow([name, result.altitude_km, result.elevation_deg,
                        f'{result.slant_distance_km:.6f}', f'{result.one_way_ms:.6f}',
                        f'{result.round_trip_ms:.6f}'])
        except OSError as exc:
            messagebox.showerror('Error al guardar', str(exc))


if __name__ == '__main__':
    App().mainloop()
