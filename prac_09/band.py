class Band: 
    
    def __init__(self, name):
        self.name = name
        self.musicians = []

    def __str__(self):
        musician_strs = []
        for musician in self.musicians:
            if musician.instruments:
                instruments_formatted = ", ".join(str(instr) for instr in musician.instruments)
            else:
                instruments_formatted = ""
            musician_strs.append(f"{musician.name} ([{instruments_formatted}])")
        return f"{self.name} ({', '.join(musician_strs)})"

    def add(self, musician):
        self.musicians.append(musician)

    def play(self):
        results = []
        for musician in self.musicians:
            results.append(musician.play())
        return "\n".join(results)