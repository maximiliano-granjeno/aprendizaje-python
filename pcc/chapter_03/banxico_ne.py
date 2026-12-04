fechas  = ['26/11/2026', '27/11/2026', '28/11/2026', '29/11/2026', '30/11/2026']
valores = ['18.2031', '18.1877', 'N/E', 'N/E', '18.2204']   # made-up values
 
# Get it's index
ne_index = valores.index('N/E')

# Remove the N/E observation in both lists
del valores[ne_index]
del fechas[ne_index]

# Get it's index
ne_index = valores.index('N/E')

# Remove N/E observation in both lists
del valores[ne_index]
del fechas[ne_index]

last_obs = fechas[-1].split('/')
last_obs.reverse()
last_obs = '-'.join(last_obs)

print(f'Observaciones válidas: {len(fechas)}')
print(f'Última observación: {last_obs} → {valores[-1]}')

# Review: I'd skip fechas.sort(). The dates are 'DD/MM/YYYY' strings, so
# sorted(['29/11/2026', '30/11/2026', '01/12/2026']) puts '01/12/2026' first:
# strings compare character by character, and the day comes before the year.
# It would also sort only fechas, so valores[i] would no longer match fechas[i].
# mxdata should store ('YYYY-MM-DD') format, where text
# order equals chronological order.

# Bonus: ¿Qué tendrías que cambiar si no supieras cuántas N/E vienen?
# Un loop y una flag usando una operacion del tipo "x in s"; repetir .index y del 

    


