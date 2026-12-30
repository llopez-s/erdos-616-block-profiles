# Qué se ha demostrado

El [problema 616 de Erdős](https://erdosproblemaday.com/problem/616) pregunta cuántos puntos hacen falta, en el peor caso, para tocar todas las aristas de un hipergrafo. Cada arista tiene $r$ puntos. La condición local exige que cada grupo no vacío de aristas que reúna a lo sumo $3r-3$ puntos comparta un punto.

La construcción clásica utiliza un conjunto de $3t+1$ puntos. Se toma una arista por cada manera de omitir $t$ de ellos y se completa hasta tamaño $r$ con puntos privados. Para $r=\lceil16t/3\rceil$ cumple la condición local y exige exactamente $t+1$ puntos para tocar todas las aristas.

## Cota para cualquier familia

El [artículo general](general/general.pdf) demuestra que siempre bastan $\lceil 1300r/6501\rceil$ puntos. Por ejemplo, con aristas de 13 002 puntos se necesitan a lo sumo 2600. El [borrador del 29 de diciembre](https://github.com/elcontemplador/erdos-616-two-supports/blob/4bf37b0969c364eca7a314bd4b02ae064a8c8ba2/PROOF.md) daba 2601. Queda una diferencia de orden lineal con la construcción clásica.

La demostración parte de una familia hipotética que obligaría a usar demasiados puntos. Primero se buscan intersecciones grandes entre dos aristas. Con dos de ellas se aproximan dos conjuntos que comparten un bloque central. Al dividir cada conjunto en dos partes del mismo tamaño, la prueba estima de forma distinta cuántos puntos se pueden perder en cada parte. Un intercambio de puntos obliga a que las dos divisiones sean compatibles. Al final se obtienen cuatro aristas sin punto común y con una unión demasiado pequeña. El [programa](general/check_616.py) contrasta las constantes con aritmética exacta.

## Qué permite el modelo de bloques

Dividimos parte del universo en bloques disjuntos. El perfil de una arista indica cuántos puntos toma de cada bloque. Si aparece un perfil, deben aparecer todas las maneras de elegir simultáneamente esas cantidades de puntos. Cada punto exterior pertenece como máximo a una arista.

Por ejemplo, si un perfil toma dos puntos de un bloque de cinco y tres de otro de siete, deben existir las $\binom52\binom73=350$ elecciones. Pueden coexistir otros perfiles.

Una cantidad es relevante si, sumada a la máxima que se toma alguna vez en ese bloque, supera su tamaño. Solo entonces el solapamiento puede ser inevitable. Sea $h$ el máximo número de cantidades relevantes de una arista.

## El resultado para bloques

Si ningún conjunto de $t$ puntos toca todas las aristas, demostramos

$$
3r\ge16t-8(h-1).
$$

Obtenemos el umbral óptimo $3r\ge16t$ bajo cualquiera de estas dos condiciones independientes.

* Se cumple $t\ge10^9h$. Esto admite bloques de un solo punto y perfiles que cambian con $t$.
* Cada cantidad relevante es de al menos 60 puntos. En este caso no se exige la desigualdad anterior entre $t$ y $h$.

La primera condición se acaba cumpliendo cuando $h/t$ tiende a cero. Resuelve en particular la [pregunta que dejó abierta Daniel Seijo](https://github.com/palmentropyc/erdos-616/blob/0247f2d866548203c6d65310c6eb5cccfad2b7d4/PROOF.md) sobre bloques grandes y todas las colocaciones. Incluso se recupera el redondeo exacto para parámetros suficientemente grandes.

## Cómo funciona la prueba para bloques

Si $t$ puntos no bastan, podemos elegir una arista que los evite. El argumento controla qué ocurre al repetir esta elección. Una función auxiliar mide tanto la cantidad de puntos elegidos como la manera en que se reparten entre los bloques.

Si fallara el umbral, aparecerían bloques grandes donde una arista ocupa cerca de dos tercios de cada bloque. El primer argumento permite ir descartando algunos de esos bloques y acota el coste total. La nueva arista tendría un error entero no negativo inferior a seis séptimos del anterior. Esa sucesión no puede prolongarse indefinidamente.

La otra prueba sigue un ciclo de perfiles. Ajusta las cuotas para que casi todos los redondeos se compensen al sumar alrededor del ciclo.

## Qué queda pendiente

En una familia arbitraria pueden faltar precisamente las colocaciones que usa la prueba para construir cuatro aristas sin punto común. Siempre es posible usar un bloque por vértice, pero entonces $h=r$ y las dos condiciones suficientes dejan de servir. La determinación de la mejor cota general sigue abierta.

El [artículo sobre bloques](profiles.pdf) contiene la demostración. Las [pruebas numéricas](checks.py) permiten buscar fallos concretos de cálculo de manera reproducible.
