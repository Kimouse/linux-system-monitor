import subprocess
class inf_gath():
    def __init__(self):  
        result = subprocess.run(
            ["bash", "collect.sh"],
            capture_output = True,
            text = True
        )
        self.lines = result.stdout.splitlines()
        self.debuglines = result.stdout
    
    def collect_hostname(self):
        for index, names in enumerate(self.lines):
            if 'HOSTNAME:' in names:
                self.hostname = self.lines[index + 1]
    
    def collect_uptime(self):
        for index, name in enumerate(self.lines):
            if 'UPTIME:' == name:
                uptime = self.lines[index + 1]
                self.uptime = uptime.replace('up ', '')

    def collect_mem(self):
        for index, name in enumerate(self.lines):
            if 'MEMORY:' == name:
                mem_index = self.lines[index + 2]
                for indexc, namec in enumerate(mem_index.split()):
                    if indexc == 1:
                        self.total_mem = namec
                    if indexc == 2:
                        self.used_mem = namec
                    if indexc == 6:
                        self.av_mem = namec

    def collect_swap(self):
        for index, name in enumerate(self.lines):
            if 'Swap:' in name:
                for indexс, nameс in enumerate(name.split()):
                    if indexс == 1:
                        self.total_swap = nameс
                    if indexс == 2:
                        self.used_swap = nameс
                    if indexс == 3:
                        self.free_swap = nameс

    def collect_disk(self):
        for index, name in enumerate(self.lines):
            if 'DISK:' in name:
                disk_index = self.lines[index + 2]
                for indexc, namec in enumerate(disk_index.split()):
                    if indexc == 1:
                        self.sizedisk = namec
                    if indexc == 2:
                        self.usedisk = namec
                    if indexc == 3:
                        self.avdisk = namec
                    if indexc == 4:
                        self.percusdisk = namec

    def collect_cpu(self):
        for index, name in enumerate(self.lines):
            if 'Thread(s) per core:' in name:
                for indexc, namec in enumerate(name.split()):
                    if indexc == 3:
                        self.threads_per_core = namec
            if 'Core(s) per socket:' in name:
                for indexb, nameb in enumerate(name.split()):
                    if indexb == 3:
                        self.cores = nameb
            if 'Model name:' in name:
                self.model_name = name.replace('Model name:','')
                self.model_name = ' '.join(self.model_name.split())  
        self.threads = int(self.threads_per_core) * int(self.cores)

    def collect_all(self):
        self.collect_hostname()
        self.collect_uptime()
        self.collect_mem()
        self.collect_swap()
        self.collect_disk()
        self.collect_cpu()

v = inf_gath()
v.collect_all()

#self.hostname - название пк
#self.uptime - время работы
#self.total_mem - общее количество оперативной памяти
#self.used_mem - использованное количество оперативной памяти
#self.av_mem - доступная память
#self.total_swap - сколько всего свап
#self.used_swap - используемый свап
#self.free_swap - свободно свапа
#self.sizedisk - размер диска
#self.usedisk - сколько использовано диска
#self.avdisk - сколько доступна места на диске
#self.percusdisk - сколько использованно диска в процентах
#self.cores - количество ядер
#self.threads - количество потоков
#self.model_name - имя процессора