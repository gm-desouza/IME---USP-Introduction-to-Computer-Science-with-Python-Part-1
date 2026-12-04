segundos_str = input("Por favor, digite o tempo em segundos: ")
total_segundos = int(segundos_str)
decadas = total_segundos // 315360000
anos = total_segundos // 31536000
meses = total_segundos // 2592000
semanas = total_segundos // 604800
dias = total_segundos // 86400
horas = total_segundos // 3600
minutos = (total_segundos % 3600) // 60
segundos = total_segundos % 60

print(decadas, "decadas", anos, "anos", meses, "meses", semanas, "semanas", dias, "dias", horas, "horas,", minutos, "minutos e", segundos, "segundos.")