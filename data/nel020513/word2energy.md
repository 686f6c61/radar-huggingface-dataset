# nel020513/word2energy

## Resumen

Word2Energy es un conjunto de vectores de palabras (word embeddings) para 5.000 palabras en ingles, entrenado desde numeros aleatorios mediante muestras de espines acoplados, sin usar vectores preentrenados ni modelos profesor. Lo desarrolla el usuario nel020513 y es un modelo de investigacion que reformula la tarea skip-gram con negative sampling (SGNS) de Word2Vec como un problema de energia: un modelo de Ising disperso responde si un par de palabras es real o aleatorio, y la senal de aprendizaje se obtiene contando muestras de espines.

Cada palabra dispone de 48 numeros entrenados como palabra y 48 como contexto, interpretados como campos (sesgos) de espines individuales. Los 96 campos se agrupan en 16 "ruedas" de tres dimensiones alrededor de un espin central (hub) cuyo estado (+1 real / -1 aleatorio) activa o desactiva el acoplamiento entre los espines de ambas palabras. El muestreo se realizo en el simulador THRML; nada se ejecuto en un chip fisico.

El modelo usa solo 480.000 parametros enteros entrenados (1,92 MB) y tiene relevancia como prueba de concepto de aprendizaje por muestreo en hardware de tipo Ising: el autor documenta que retiene el 87 % de la ganancia de Word2Vec en la tarea de entrenamiento, pero recomienda Word2Vec u otros embeddings para uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de Ising disperso con 16 ruedas en cadena; cada palabra tiene 48 campos como palabra y 48 como contexto; 271 espines y 414 acoplamientos por par de palabras |
| Parametros totales | 480.000 enteros entrenados (1,92 MB); solo se entrenan los campos, los acoplamientos son fijos y compartidos por todas las palabras |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (embedding de palabras de 48 dimensiones por rol; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (los pesos son enteros de campos; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors, acompanado de graph.json y energy_landscape.html |

## Arquitectura y entrenamiento

El modelo implementa la tarea de skip-gram con negative sampling como un modelo de Ising: para cada par (palabra, contexto) existe un grafo de 271 espines y 414 acoplamientos, donde cada espin central ("hub") representa si el par es real (+1) o aleatorio (-1) y conmuta el acoplamiento entre los espines de ambas palabras. Las 16 ruedas estan enlazadas en cadena, de modo que los hubs comparten evidencia a traves de los espines. El entrenamiento compara los recuentos de espines con los hubs fijados a +1 y a -1; los campos son los unicos parametros entrenados.

Se entrenaron 5.000 palabras en ingles sobre el dataset Salesforce/wikitext. El autor incluye controles: sin los enlaces entre ruedas la ganancia cae a .0579 y eliminando el acoplamiento entre palabras la ganancia es .0006 (una semilla), lo que demuestra que el acoplamiento es necesario para el aprendizaje. El grafo esta mapeado en posiciones de una rejilla ideal Extropic Z1, verificada solo geometricamente (no en precision, rango de acoplamiento ni comportamiento en dispositivo). Las muestras las genero el simulador THRML; el componente `sample` del codigo de inferencia es un muestreador NumPy independiente para demostracion.

## Capacidades

- Representacion de palabras: embedding de 48 dimensiones por palabra y por contexto; `m["music"]` devuelve el vector de 48 numeros.
- Similitud entre palabras: `nearest` (vecinos mas cercanos) y `compare` (comparacion de pares), calculados con vectores ordinarios h + g.
- Puntuacion de pares: `pair` devuelve P(par real) mediante formula exacta; `sample` la estima a partir de muestras de espines por hub.
- Funciones de energia: `energy` calcula la energia de un patron de 48 espines de contexto; `landscape` situa las 5.000 palabras en el paisaje de energia de una palabra dada.
- Visualizacion interactiva offline: `energy_landscape.html` muestra la rejilla Z1 con los 271 espines y 414 acoplamientos y muestreo en vivo en el navegador (no es una ejecucion en chip); interfaz en ingles con boton para malayo.
- Deteccion de relaciones por coocurrencia en texto: los valles profundos indican pares esperables en texto, no sinonimos (los valles de `river` incluyen `highway` y `road`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni razonamiento multi-paso.

## Casos de uso

- Experimento de aprendizaje por muestreo en hardware Ising: el modelo permite validar si una red de espines con hubs conmutables puede aprender relaciones entre palabras contando muestras, usando `verify`, `pair` y `sample` como banco de pruebas.
- Investigacion sobre paisajes de energia y coocurrencia: `landscape("river")` coloca las 5.000 palabras en el paisaje de energia de una palabra y permite estudiar que palabras caen en valles profundos (contexto esperado), utilizarse como herramienta exploratoria en estudios de semantica distribucional.
- Docencia y demostraciones de modelos de Ising: el HTML interactivo con la rejilla Z1 y muestreo en navegador sirve para explicar acoplamientos, campos y muestreo boltzmanniano en un curso de fisica estadistica o IA, sin necesidad de GPU.
- Baseline de referencia en articulos de SGNS alternativos: cualquier nuevo metodo de entrenamiento por muestreo puede compararse contra los numeros publicados (ganancia .0850 con muestras, .0913 con gradiente exacto, .0981 de Word2Vec) usando los mismos 300 articulos no vistos.
- Estudio de ablaciones de arquitectura de grafos: el codigo permite reproducir los controles del autor (sin enlaces entre ruedas, sin acoplamiento) para medir el efecto de cada componente en la senal de aprendizaje.
- Prototipado de estimacion de probabilidad de pares de palabras: `pair` y `sample` ofrecen dos estimadores de P(pair real) (formula exacta y muestreo) utiles para comparar estimadores exactos frente a Monte Carlo en modelos de energia de juguete.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la media de tres semillas, con la semilla 0 (pesos publicados) entre parentesis.

Tarea de entrenamiento sobre 300 articulos no vistos (ganancia = AUC - 0,5):

| Modelo | Ganancia |
|---|---:|
| Word2Vec, mismos pares y tamano | .0981 |
| Mismo modelo de espines, gradiente exacto | .0913 |
| Word2Energy, muestras de espines | .0850 (.0852) |
| Sin enlaces entre ruedas, muestras de espines | .0579 |
| Acoplamiento eliminado (una semilla) | .0006 |

Word2Energy conserva el 87 % de la ganancia de Word2Vec (intervalo del 95 %: 86–88 %).

Similitud entre palabras (correlacion de Spearman tras eliminar el efecto de frecuencia; subconjunto cubierto de cada conjunto, no comparable con puntuaciones publicadas):

| Medida (pares cubiertos) | Word2Vec | Word2Energy |
|---|---:|---:|
| Similitud de uso en otros articulos (12,5 millones) | .692 | .674 (.674) |
| MEN, relacion semantica (899) | .539 | .508 (.518) |
| WordSim-353 (178) | .492 | .405 (.426) |
| SimLex-999, similitud estricta (398) | .182 | .176 (.186) |

La diferencia en SimLex-999 no es concluyente. No hay datos de MMLU, HumanEval ni GSM8K por tratarse de un modelo de embeddings, no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo; los pesos entrenados ocupan 1,92 MB (480.000 enteros) y la tabla de 5.000 palabras son 96 numeros por palabra, por lo que cabe en CPU.
- GPU recomendadas: no se requiere GPU; el muestreo de demostracion es NumPy y corre en CPU.
- GPU de consumo: cabe en cualquier CPU o GPU, incluido un portatil sin GPU dedicada.
- Opciones de despliegue: script Python propio (`w2e.py`, dependencias en requirements.txt) y HTML interactivo offline (`energy_landscape.html`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara que no se han medido velocidad ni consumo energetico.
- Entrenamiento: el muestreo se realizo en el simulador THRML, no en chip fisico; no se publican requisitos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Representacion | Ganancia (tarea SGNS, 300 articulos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Word2Energy | 480.000 enteros (1,92 MB) | 48 dim. palabra + 48 dim. contexto | .0850 | No disponible | Hugging Face |
| Word2Vec (mismos pares y tamano) | Referencia del autor | Embeddings clasicos | .0981 | No disponible | Libreria estandar |
| Mismo modelo de espines, gradiente exacto | Referencia del autor | Igual que Word2Energy | .0913 | No disponible | No disponible como pesos publicados |

Frente a Word2Vec y al gradiente exacto, Word2Energy queda por detras en todas las medidas de la model card: ganancia .0850 frente a .0981 y .0913, y correlaciones de Spearman inferiores en las cuatro medidas de similitud.

## Limitaciones y advertencias

- Vocabulario pequeno (5.000 palabras) y vecinos desiguales: `music`, `team` y `red` tienen vecinos razonables; `car`, `money` y `happy` no.
- Un solo significado por palabra; no se usa el contexto oracional (bolsa de palabras).
- Un ordenador convencional hace parte del trabajo: durante el entrenamiento eligio los pares, escribio los campos, almaceno la tabla y sumo los recuentos; las puntuaciones de similitud y `pair` usan formulas exactas, no muestras.
- No hay afirmaciones de velocidad ni de energia porque no se midieron.
- Sesgo de texto: el modelo refleja los articulos de Wikipedia y puede repetir sus sesgos (el texto de la model card aparece cortado en este punto).
- El paisaje de energia (`energy` y `landscape`) no se ha evaluado como medida de similitud para este modelo; los valles indican coocurrencia esperada, no sinonimos.
- El mapeo en la rejilla ideal Extropic Z1 se verifico solo en geometria, no en precision, rango de acoplamiento ni comportamiento sobre dispositivo.
- Los pesos publicados corresponden a la semilla 0, elegida por ser la primera, no la mejor.
- Licencia no disponible: no se puede confirmar el regimen de uso comercial; conviene consultarla antes de cualquier uso en produccion.
- Es un modelo de investigacion: el propio autor recomienda Word2Vec o un embedding mas reciente para uso practico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nel020513/word2energy
- Simulador THRML: https://github.com/extropic-ai/thrml
- Dataset Salesforce/wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Visualizacion interactiva: energy_landscape.html (incluido en el repositorio del modelo, uso offline)
