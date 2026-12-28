# NeuralNotwerk/decider-0.8b-Glint-d1q

## Resumen

decider-0.8b-Glint-d1q es una version cuantizada a enteros de 8 bits del modelo Mapika/decider-0.8b, publicada por NeuralNotwerk el 28 de diciembre de 2026. No es un modelo de generacion de texto al uso: es un "decision model" que responde preguntas tipadas (`noul`, `choice` y `score`) sobre un estado, y esta empaquetado exclusivamente para el Glint Decision Server (gds), un servidor escrito en Rust que ejecuta el modelo sobre matrices enteras en GPU Intel, AMD, NVIDIA o CPU.

La relevancia de esta ficha es sobre todo practica: el autor documenta de forma inusualmente detallada los efectos de la cuantizacion sobre la calidad de decision, y los resultados son un aviso. Las dos variantes publicadas (`w8a8` y `w8a8e`, esta ultima con ecualizacion de canales) incumplen los limites de tolerancia por defecto de `gds check` en media, percentil 99 y porcentaje de decisiones cambiadas. Ademas, el formato `d1q` no es cargable por herramientas convencionales, por lo que el modelo solo es util si se despliega junto al servidor Glint.

El repositorio ocupa 2,0 GB e incluye dos ficheros de pesos de 1,0 GB cada uno (8 bits en pesos y activaciones), mas el tokenizador y las configuraciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red hibrida con gated-delta-net y atencion, 24 capas (segun describe la model card: proyecciones de gated-delta-net, atencion y feed-forward por capa) |
| Parametros totales | 0,8b segun el nombre del modelo; numero exacto no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | Mediciones realizadas hasta 9.802 tokens; limite oficial no disponible |
| Tipos de cuantizacion | Enteros de 8 bits en pesos y activaciones (w8a8) con GPTQ por codigo; variante w8a8e con ecualizacion de canales de entrada. Capas en coma flotante: embedding (tambien matriz de salida), normas, convolucion, puertas, recurrencia y productos de atencion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | d1q safetensors (`decider-0.8b-w8a8.d1q.safetensors`, `decider-0.8b-w8a8e.d1q.safetensors`), ejecutable solo en Glint Decision Server |

## Arquitectura y entrenamiento

El modelo base Mapika/decider-0.8b combina capas gated-delta-net con atencion en una pila de 24 capas. Sobre el modelo original (revision `a0a01d6f8135298f400a8c856b355793012ae971`), esta conversion re-codifica 150 matrices del tronco (almacenadas como 156 lineales enteras) como codigos enteros de 8 bits. Segun el autor, ningun peso se redondeo: cada codigo se resolvio mediante GPTQ frente a estadisticas de activacion obtenidas de 248 peticiones reales de decision (711 preguntas, 321.350 tokens). El resto del modelo (embedding, normas, recurrencia, convolucion y productos de atencion) permanece en coma flotante.

La variante `w8a8e` aplica antes de la resolucion una ecualizacion por canales de entrada (`eq.py`) que escala cada matriz entera frente a sus pesos para que los canales pequenos pierdan menos precision en el paso a 8 bits; segun el autor, la funcion computada es la misma. No se documenta en la informacion disponible ninguna fase de RLHF, DPO ni entrenamiento adicional en esta version: es una cuantizacion de un modelo ya entrenado. La model card tampoco detalla el dataset, el numero de tokens de preentrenamiento ni innovaciones como decodificacion especulativa.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul`, `choice` (hasta 255 opciones) y `score` (cada nivel se evalua con su propia fila, igual que en el original).
- Clasificacion de texto: `pipeline_tag` declarado como `text-classification`.
- Proceso de contexto largo: se han medido peticiones de hasta 9.802 tokens; un estado se corta a 32.7 (unidad no especificada en la informacion disponible).
- Ejecucion sobre matrices enteras en backends CPU, SYCL, HIP, CUDA y Vulkan mediante Glint Decision Server.
- API HTTP `POST /v1/systemone` expuesta por `gds`.
- Generacion de texto libre, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes y capacidades multilingues: no disponibles segun la informacion publicada.

## Casos de uso

- Clasificacion binaria o de opciones en flujos de negocio: con preguntas `choice` de hasta 255 opciones, el modelo puede puntuar un estado y elegir la opcion mas probable; encaja en enrutadores internos de tickets o categorizacion operativa donde la latencia es critica (mediana de 43 ms).
- Puntuacion de niveles con `score`: cuando hay que asignar un grado ordinal (por ejemplo, urgencia de 0 a N) evaluando cada nivel con su propia fila, como hace el original. Advertencia: el autor solo ha probado este tipo de pregunta con 40 peticiones inventadas, no con trafico real.
- Servicio de decisiones de baja latencia en produccion: 82 peticiones en 14,5 s (15.145 tokens/s) en una Radeon AI PRO R9700, lo que permite integrarlo como microservicio HTTP detras de la API `POST /v1/systemone`.
- Despliegue en CPU sin GPU: el backend CPU esta verificado bit a bit frente a la simulacion en Python (156 de 156 productos en una peticion dorada), lo que abre la puerta a entornos donde no hay acelerador dedicado.
- Evaluacion controlada de perdida de precision: el repositorio incluye `RECIPE.md` y las tablas de deriva frente al modelo float32, utiles para equipos que quieran medir el impacto de cuantizar modelos de decision con GPTQ.
- Replicacion en servidor de mesa con GPU de consumo: el backend Vulkan esta compilado para B70 y RTX 4090, aunque el autor indica explicitamente que la precision en estos backends no se ha medido.

## Benchmarks y rendimiento

La model card no reporta benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son de deriva del cuantizado frente al modelo original en float32, sobre 82 peticiones (251 respuestas: 197 `noul`, 54 `choice`; 219.829 tokens) reservadas fuera de la calibracion.

| Ejecucion | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas | Veredicto |
|---|---|---|---|---|---|
| HIP (Radeon AI PRO R9700), w8a8 | 0,0139 | 0,070 | 0,082 | 4 (1,6%) | Fuera de limites |
| Simulacion entera exacta, w8a8 (39 peticiones, 130 respuestas) | 0,0151 | 0,064 | 0,065 | 3 (2,3%) | Fuera de limites |
| HIP, w8a8e | 0,0111 | 0,076 | 0,123 | 5 (2,0%) | Fuera de limites |
| Simulacion entera exacta, w8a8e | 0,0117 | 0,053 | 0,100 | 4 (3,1%) | Fuera de limites |

Limites por defecto de `gds check`: media 0,01; percentil 99, 0,06; maxima 0,15; 1,5% de decisiones cambiadas.

Distribucion de decisiones cambiadas segun el margen entre las dos mejores opciones del original (ejecucion HIP, w8a8):

| Margen del original | Respuestas | Cambiadas |
|---|---|---|
| Menos de 0,03 | 7 | 3 |
| 0,03 a 0,05 | 6 | 1 |
| 0,05 a 0,10 | 9 | 0 |
| 0,10 o mas | 229 | 0 |

Concordancia con el original (w8a8): `noul` 99,0% y `choice` 96,3%. Para w8a8e: `noul` 98,0% y `choice` 98,1%.

Preguntas `score` (40 peticiones inventadas, 120 respuestas): media 0,0168, maxima 0,056 y 4 cambios con w8a8; media 0,0157, maxima 0,060 y 3 cambios con w8a8e.

Rendimiento (una peticion a la vez, Radeon AI PRO R9700): 82 peticiones en 14,5 s, 15.145 tokens/s, mediana de 43 ms para peticiones de menos de 1.500 tokens y 664 ms para la mas larga (9.802 tokens). No se han medido SYCL (Arc Pro B70), CUDA (RTX 4090), Vulkan en B70, R9700 o RTX 4090, ni Metal.

## Requisitos de hardware

- VRAM estimada: 1,0 GB por fichero de pesos en 8 bits; el embedding, normas y demas componentes en coma flotante anaden consumo no cuantificado en la model card (repositorio total de 2,0 GB para ambos ficheros).
- GPU verificada: Radeon AI PRO R9700 con backend HIP.
- Backends compilados pero no medidos: SYCL (Arc Pro B70), CUDA (RTX 4090), Vulkan (B70, R9700, RTX 4090) y Metal.
- Cabe en tarjetas de consumo como RTX 4090 por tamano de pesos, aunque el autor no ha medido precision ni velocidad en ella.
- Despliegue: exclusivamente Glint Decision Server (`cargo build --release && make -C kernels/cpu`, `gds serve --model ... --release release --backend cpu`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido: 15.145 tokens/s y mediana de 43 ms por peticion bajo 1.500 tokens en Radeon AI PRO R9700; latencia y throughput en CPU y en el resto de backends no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto medido | Deriva frente al original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decider-0.8b-Glint-d1q (w8a8) | 0,8b | hasta 9.802 tokens | Media 0,0139; 1,6% decisiones cambiadas; fuera de limites | Apache 2.0 | Solo Glint Decision Server |
| decider-0.8b-Glint-d1q (w8a8e) | 0,8b | hasta 9.802 tokens | Media 0,0111; 2,0% decisiones cambiadas; fuera de limites | Apache 2.0 | Solo Glint Decision Server |
| Mapika/decider-0.8b (original float32) | 0,8b | no disponible | Referencia | no disponible | Hugging Face |
| Otros clasificadores de texto cuantizados del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al original y a sus dos conversiones porque la informacion disponible no incluye modelos de decision con el mismo formato ni benchmarks externos.

## Limitaciones y advertencias

- Ambas variantes incumplen los limites por defecto de `gds check` en media, percentil 99 y porcentaje de decisiones cambiadas; el autor lo marca explicitamente como "outside limits".
- La deriva se concentra en decisiones con margen pequeno: con el margen original por debajo de 0,03 se cambiaron 3 de 7 respuestas en w8a8 y 2 de 7 en w8a8e. Cualquier respuesta cercana a un empate debe tratarse como indecisa.
- El modelo solo funciona en Glint Decision Server; no hay soporte en vLLM, llama.cpp, Ollama, TGI ni transformadores.
- No se ha medido la precision en SYCL, CUDA, Vulkan ni Metal, ni sobre preguntas con respuesta correcta conocida, ni en contextos de mas de 9.802 tokens, ni fuera del trafico propio del autor.
- El tipo `score` no aparece en el trafico real del autor; los datos de deriva para `score` provienen de 40 peticiones inventadas.
- Dos ejecuciones correctas del mismo fichero (HIP frente a simulacion) difieren entre si en una media de 0,018 con w8a8 y 0,012 con w8a8e, con 2 y 3 decisiones distintas respectivamente.
- Idiomas soportados no disponibles; sesgos conocidos no disponibles.
- Licencia Apache 2.0, sin restricciones comerciales declaradas en la informacion disponible, pero la licencia del modelo base Mapika/decider-0.8b no esta documentada.
- Recomendacion operativa del autor: tratar como indecisa cualquier respuesta con margen pequeno, con cualquiera de las dos variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/decider-0.8b-Glint-d1q
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revision del modelo base: `Mapika/decider-0.8b@a0a01d6f8135298f400a8c856b355793012ae971`
