# nel020513/word2energy

## Resumen

Word2Energy es un modelo de embeddings de palabras para 5.000 términos en inglés, desarrollado por el usuario nel020513 y publicado en Hugging Face. No es un modelo de lenguaje generativo: es una representación de embeddings de tipo energy-based model que responde a la tarea clásica de skip-gram con negative sampling (SGNS), es decir, decidir si un par de palabras es real o aleatorio. La particularidad es que la respuesta se obtiene mediante un modelo de Ising disperso cuyos campos (sesgos) se entrenan a partir de muestras de espines acoplados.

El modelo se entrenó sin vectores preentrenados ni modelo profesor, partiendo de números aleatorios, y el muestreo se realizó en el simulador THRML (nada se ejecutó en un chip físico). Cuenta con 480.000 parámetros enteros entrenados (1,92 MB) y una dimensión de embedding de 48 por palabra (48 como palabra y 48 como contexto). Es relevante como prueba de concepto de entrenamiento de embeddings con modelos de Ising y como referencia académica, no como herramienta de producción: el propio autor indica que Word2Vec obtiene puntuaciones medias superiores en todas las medidas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de Ising disperso con 16 ruedas en cadena; cada rueda tiene un hub (real/aleatorio) y 3 dimensiones por palabra; embeddings de 48 números por palabra y contexto |
| Parametros totales | 480.000 enteros entrenados (1,92 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; ventana de 5 palabras en el entrenamiento) |
| Tipos de cuantizacion | No aplica; pesos almacenados como int32 que se multiplican por 2⁻¹⁴ |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible (el autor no declara licencia específica para los pesos) |
| Formato de pesos | safetensors (model.safetensors), con vocab.json, graph.json, config.json y w2e.py |

## Arquitectura y entrenamiento

Cada palabra dispone de 48 números entrenados como palabra y 48 como contexto, donde cada número es el campo (sesgo) de un espín. Cada tres dimensiones forman una rueda alrededor de un espín hub; el hub significa "real" (+1) o "aleatorio" (−1) y conmuta el acoplamiento entre los espines de las dos palabras. Las 16 ruedas se enlazan en cadena para que los hubs compartan evidencia a través de los espines. Por cada par de palabras hay 271 espines y 414 acoplamientos, con un máximo de 8 acoplamientos por espín; solo se entrenan los campos, mientras que los acoplamientos son fijos y compartidos por todas las palabras.

El entrenamiento compara los recuentos de espines con los hubs fijados en +1 y en −1; sin el acoplamiento entre las dos palabras no se aprende nada (control con ganancia de 0,0006). Se usaron 12.000 artículos de WikiText-103 (texto de Wikipedia bajo CC BY-SA): 4,8 millones de pares reales y cinco pares aleatorios por cada uno, con ventana de cinco palabras. Los pesos publicados corresponden a la semilla 0, elegida como primera semilla y no como la mejor. El muestreo se hizo en el simulador THRML de extropic-ai; no se ejecutó nada en un chip físico. Los conjuntos de evaluación y el texto de entrenamiento no están incluidos en el repositorio.

## Capacidades

- Embeddings de palabras para un vocabulario de 5.000 términos en inglés, con 48 dimensiones por palabra.
- Búsqueda de vecinos más cercanos (`nearest`) sobre el vocabulario entrenado.
- Comparación de similitud entre dos palabras (`compare`).
- Cálculo exacto de la probabilidad de que un par sea real (`pair`), mediante fórmula exacta.
- Estimación de la misma probabilidad a partir de muestras de espines por hub (`sample`), con un pequeño muestreador en NumPy incluido para demostración.
- Evaluación de pares palabra-contexto según la tarea SGNS (real frente a aleatorio).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación sobre modelos de Ising y energía: el modelo sirve como banco de pruebas reproducible para estudiar cómo un modelo de Ising disperso puede sustituir la capa de puntuación de Word2Vec en SGNS, comparando muestras de espines frente a gradiente exacto.
- Docencia y divulgación de energy-based models: permite ilustrar el funcionamiento de campos, hubs y acoplamientos con un modelo de 480.000 parámetros que se carga en segundos y requiere poco espacio (1,92 MB).
- Experimentos de cuantización o mapeo a hardware: `graph.json` incluye posiciones sobre una rejilla ideal Extropic Z1, útil para estudiar la colocación de espines y acoplamientos antes de portar el modelo a hardware.
- Evaluación de técnicas de entrenamiento sin profesor: el repo permite reproducir el flujo (`verify`, `nearest`, `pair`, `sample`) y comparar el efecto de eliminar enlaces entre ruedas o acoplamientos.
- Análisis de similitud léxica en un subconjunto reducido de inglés: para palabras con vecinos sensatos (por ejemplo `music`, `team`, `red`), se puede usar `nearest` o `compare` en ejercicios exploratorios de similitud.
- Base para prototipos académicos de embeddings con hardware neuromórfico: el modelo y su grafo son un punto de partida para investigar despliegues en chips de espines, aunque el autor advierte de que no se ha medido ni velocidad ni energía.

## Benchmarks y rendimiento

| Modelo | Ganancia (AUC − 0,5) en 300 artículos no vistos |
|---|---:|
| Word2Vec, mismos pares y tamaño | 0,0981 |
| Mismo modelo de espines, gradiente exacto | 0,0913 |
| Word2Energy, muestras de espines | 0,0850 (semilla 0: 0,0852) |
| Sin enlaces entre ruedas, muestras de espines | 0,0579 |
| Acoplamiento eliminado (una semilla) | 0,0006 |

Word2Energy conserva el 87 % de la ganancia de Word2Vec (intervalo del 95 %: 86–88 %).

| Medida de similitud (pares cubiertos) | Word2Vec | Word2Energy |
|---|---:|---:|
| Uso similar en otros artículos (12,5 millones) | 0,692 | 0,674 (0,674) |
| MEN, relatedness (899) | 0,539 | 0,508 (0,518) |
| WordSim-353 (178) | 0,492 | 0,405 (0,426) |
| SimLex-999, similitud estricta (398) | 0,182 | 0,176 (0,186) |

Estas puntuaciones usan el subconjunto cubierto de cada conjunto y una corrección por frecuencia, por lo que no son comparables con puntuaciones publicadas. La diferencia en SimLex-999 no es concluyente. Las tablas dan la media de tres semillas con la semilla 0 entre paréntesis.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB; los pesos ocupan 1,92 MB en int32 y el vocabulario y el grafo son ficheros JSON pequeños.
- GPU recomendadas: no se requiere GPU; el modelo cabe en CPU, Raspberry Pi o cualquier entorno con Python y NumPy.
- Cabe en GPU de consumo: sí, en cualquier GPU (incluso integradas); no supone una restricción de memoria.
- Opciones de despliegue: el repositorio incluye `w2e.py` como cargador y línea de comandos; requiere instalar `requirements.txt`. No hay integración declarada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles. El autor declara explícitamente que no se midió ni velocidad ni energía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ganancia SGNS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Word2Energy | 480.000 enteros | No aplica | 0,0850 | No disponible | Hugging Face (nel020513/word2energy) |
| Word2Vec (mismos pares y tamaño) | No disponible | No aplica | 0,0981 | No disponible | Referencia del propio autor |
| Mismo modelo de espines con gradiente exacto | No disponible | No aplica | 0,0913 | No disponible | Referencia del propio autor |
| Word2Vec clásico de Google | No disponible | No aplica | No disponible | No disponible | Disponible ampliamente fuera del repositorio |

Fuera de los controles incluidos en la model card no se han publicado comparaciones con otros modelos de embeddings en la información disponible.

## Limitaciones y advertencias

- Vocabulario pequeño (5.000 palabras) y vecinos desiguales: `music`, `team` y `red` tienen vecinos sensatos, mientras que `car`, `money` y `happy` no.
- Un único significado por palabra: no se usa el contexto oracional.
- Un ordenador convencional sigue haciendo parte del trabajo: durante el entrenamiento eligió los pares, escribió los campos, almacenó la tabla y sumó los recuentos; además, las puntuaciones de similitud y `pair` usan fórmulas exactas, no muestras.
- No se ha medido velocidad ni energía; el autor no hace afirmaciones al respecto.
- Sesgo de texto: el modelo refleja artículos de Wikipedia y puede reproducir sus sesgos.
- Es un modelo de investigación: en todas las medidas evaluadas, Word2Vec entrenado con los mismos pares obtiene puntuaciones medias superiores. El autor recomienda Word2Vec u otro embedding más nuevo para uso práctico.
- Restricciones de licencia: el autor no declara una licencia específica para los pesos; el texto de entrenamiento proviene de WikiText-103 bajo CC BY-SA. Conviene verificar las condiciones antes de un uso comercial.
- La colocación en la rejilla Extropic Z1 se comprobó solo geométricamente, no en precisión, rango de acoplamiento ni comportamiento sobre dispositivo.
- El muestreador `sample` en NumPy es una demostración y es distinto del código THRML usado en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nel020513/word2energy
- Repositorio THRML: https://github.com/extropic-ai/thrml
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
