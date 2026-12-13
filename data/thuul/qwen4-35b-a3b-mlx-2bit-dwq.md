# Thuul/Qwen4-35B-A3B-mlx-2bit-dwq

## Resumen

Qwen4-35B-A3B-mlx-2bit-dwq es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Thuul para su ejecucion en Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una compilacion optimizada para memoria: los expertos enrutados del bloque MoE se almacenan a 2 bits con un cuantizador que minimiza el error, el resto de las partes cuantizadas a 6 bits y las tablas de busqueda n-gram a 4 bits, con escalas de cuantizacion ajustadas por destilacion desde la compilacion de 8 bits (tecnica DWQ).

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 55.964.573.296 parametros totales segun los safetensors del repositorio, aunque el nombre comercial indica 35B, lo que sugiere que la cifra de parametros activos es menor. La compilacion ocupa 12,37 GiB de pesos mas 10,73 GiB de tablas n-gram, es decir, 23,10 GiB en disco (24,80 GB), lo que la hace 9,40 GiB mas pequena que la build de 4 bits de Unsloth y 6,85 GiB mas pequena que la build estandar de 4 bits.

La relevancia de esta ficha es doble: por un lado, demuestra hasta donde se puede comprimir un MoE de gran tamano para que quepa en un MacBook con memoria unificada; por otro, documenta de forma transparente el coste en calidad de esa compresion, con benchmarks propios del autor sobre conocimiento, Python, TypeScript, tareas frontend, tool calls, matematicas y coding agentico. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tag qwen4_moe del modelo base |
| Parametros totales | 55.964.573.296 (safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados a 2 bits, resto de partes cuantizadas a 6 bits, tablas n-gram a 4 bits; escalas ajustadas por destilacion (DWQ) desde la build de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: el router selecciona un subconjunto de expertos por token, y los bloques feed-forward de esos expertos son los que se almacenan a 2 bits en esta compilacion. El resto de los pesos cuantizados se guarda a 6 bits, y las tablas de busqueda n-gram (mecanismo de prediccion de tokens) a 4 bits. Esta distribucion concentra la compresion agresiva en la parte con mayor numero de parametros, que es la que domina el tamano del modelo, y preserva mas precision en las capas densas.

El proceso de construccion no es una cuantizacion post-entrenamiento convencional: las escalas de cuantizacion se ajustaron por destilacion desde la build de 8 bits del mismo autor (DWQ, distillation-based weight quantization), de modo que la compilacion de 2 bits imita el comportamiento del modelo de mayor precision. Segun la model card, este ajuste produce un cambio de comportamiento medible en tool calls, que el autor interpreta como un efecto de la destilacion y no como una mejora real del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y conocimiento general, evaluado con MMLU en la model card.
- Generacion de codigo en Python (MBPP) y TypeScript (HumanEval-TS).
- Tareas de frontend, evaluadas con un conjunto propio de 56 tareas.
- Tool calling y function calling, evaluado con una muestra de BFCL v3 de 300 casos.
- Razonamiento matematico, evaluado con GSM8K.
- Coding agentico multi-paso, evaluado con 22 tareas ejecutadas 5 veces cada una.
- Capacidad de prediccion mediante tablas n-gram, que anaden 10,73 GiB adicionales en disco.
- Modo thinking: la model card indica que las mediciones se hicieron con "thinking off", lo que implica que el modelo base dispone de un modo de razonamiento activable (etiquetas think), aunque esta compilacion no documenta su comportamiento con el activado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: la compilacion mantiene el 89,3 % en HumanEval-TS, practicamente a la par de la build de 8 bits (89,9 %), por lo que es adecuada para autocompletado y generacion de TypeScript en un MacBook sin GPU dedicada.
- Agentes con tool calling en estaciones de trabajo macOS: con un 84,0 % en la muestra de BFCL v3, superior a la build de 8 bits (78,3 %) y a Unsloth 4-bit (79,0 %), puede integrarse en flujos de agentes que invocan APIs y funciones, siempre que el comportamiento observado se valide en el caso concreto.
- Coding agentico de varios pasos: mantiene el 81,8 % en la bateria de 22 tareas, igual que la build de 8 bits y por encima de las builds de 4 bits (78,2 %), lo que permite usarlo en pipelines de edicion y refactorizacion autonoma con supervision.
- Razonamiento matematico y resolucion de problemas: el 94,8 % en GSM8K lo hace util para tutoria, verificacion de calculos y generacion de explicaciones paso a paso, con una perdida de 2,2 puntos frente a la build de 8 bits.
- Despliegue en equipos con memoria limitada: con un pico medido de 15,6 GB en el motor Splash y 26,9 GB en mlx-lm, cabe en Macs de 32 GB o mas y permite ejecutar un MoE de 56.000 millones de parametros donde otras builds no entrarian.
- Prototipado e investigacion de cuantizacion: sirve como referencia reproducible para estudiar el trade-off entre compresion extrema (2 bits en expertos) y calidad, con benchmarks publicados y procedimiento de destilacion documentado.
- Procesamiento por lotes en local con throughput moderado: el motor Splash alcanza 167,3 tok/s en decodificacion, suficiente para tareas de generacion masiva en una sola maquina sin coste de API.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (MacBook Pro M4 Max, 128 GB, thinking off; conocimiento medido en mlx-lm y el resto en Splash; una ejecucion por test y build):

| Test | 8-bit | Unsloth 4-bit | Estandar 4-bit | Quality (3-bit) | Compact (esta build) |
|---|---:|---:|---:|---:|---:|
| Conocimiento, MMLU (2.000) | 82,7 % | 82,8 % | 79,0 % | 81,6 % | 77,3 % |
| Python, MBPP (427) | 81,5 % | 83,1 % | 82,0 % | 83,6 % | 76,1 % |
| TypeScript, HumanEval-TS (159) | 89,9 % | 88,1 % | 88,1 % | 88,1 % | 89,3 % |
| Tareas frontend (56) | 82,1 % | 80,4 % | 67,9 % | 85,7 % | 62,5 % |
| Tool calls, BFCL v3 (300) | 78,3 % | 79,0 % | 80,3 % | 83,7 % | 84,0 % |
| Matematicas, GSM8K (500) | 97,0 % | 96,4 % | 95,2 % | 97,0 % | 94,8 % |
| Coding agentico (110) | 81,8 % | 78,2 % | 78,2 % | 92,7 % | 81,8 % |
| Memoria pico, Splash (GB) | 40,5 | 25,7 | 23,0 | 19,7 | 15,6 |
| Memoria pico, mlx-lm (GB) | 70,8 | 41,5 | 34,3 | 30,9 | 26,9 |
| Decodificacion, Splash (tok/s) | 137,3 / 143,2 | 177,3 / 177,0 | 169,9 / 177,0 | 163,3 / 163,0 | 167,3 / 167,1 |
| Decodificacion, mlx-lm (tok/s) | 49,9 | 64,4 | 72,3 | 67,3 | 68,6 |

El autor advierte que, tras corregir por el numero de comparaciones, solo persisten los efectos mayores: Quality por encima de la build estandar de 4 bits en conocimiento y coding agentico, y Compact por debajo de Unsloth 4-bit en conocimiento y Python. Las diferencias en tool calls y en el resto de tests no se consideran significativas. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: pico medido de 15,6 GB con el motor Splash (tablas n-gram transmitidas desde el SSD) y 26,9 GB con mlx-lm (tablas en memoria), medidos en un Mac con 128 GB.
- Espacio en disco: 23,10 GiB (24,80 GB) para los pesos mas las tablas n-gram.
- GPU recomendadas: Apple Silicon; el autor midio en un MacBook Pro M4 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090, y el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o mas; en el limite de 32 GB conviene usar Splash para mantener el pico en torno a 15-16 GB.
- Opciones de despliegue: motor Splash (requiere macOS 26.4 o superior; decodifica unas 2,4 veces mas rapido que mlx-lm, 167 frente a 68,6 tok/s) y mlx-lm (requiere un pull request no fusionado para cargar Qwen4). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 167,3 tok/s en Splash y 68,6 tok/s en mlx-lm en decodificacion, segun las mediciones del autor.

## Comparativa con modelos similares

Comparativa con las otras builds del mismo modelo base publicadas por el autor:

| Build | Tamano del modelo (GiB) | En disco (GiB) | Memoria pico Splash (GB) | Decodificacion Splash (tok/s) | Licencia |
|---|---:|---:|---:|---:|---|
| 8-bit | 35,50 | 55,77 | 40,5 | 137,3 / 143,2 | Apache 2.0 |
| Unsloth 4-bit | 21,77 | 32,50 | 25,7 | 177,3 / 177,0 | Apache 2.0 |
| Estandar 4-bit | 19,22 | 29,95 | 23,0 | 169,9 / 177,0 | Apache 2.0 |
| Quality (3-bit DWQ) | 16,12 | 26,85 | 19,7 | 163,3 / 163,0 | Apache 2.0 |
| Compact 2-bit DWQ (esta build) | 12,37 | 23,10 | 15,6 | 167,3 / 167,1 | Apache 2.0 |

No se dispone de datos para comparar con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: frente a Unsloth 4-bit, esta build queda por detras en conocimiento (77,3 % frente a 82,8 % en MMLU), Python (76,1 % frente a 83,1 % en MBPP) y tareas frontend (62,5 % frente a 80,4 %).
- Frente a la build estandar de 4 bits solo pierde de forma clara en Python (76,1 % frente a 82,0 %), pero la diferencia en frontend (62,5 % frente a 67,9 %) tambien es apreciable.
- El cambio de comportamiento en tool calls (84,0 % frente a 78,3 % del 8-bit) es interpretado por el autor como un efecto de la destilacion, no como una mejora real; no debe tomarse como garantia de mejor rendimiento en produccion.
- Benchmarks propios del autor, con una sola ejecucion por test y build y sin evaluacion independiente; el propio autor invita a abrir discusiones con evaluaciones neutrales.
- La correccion por comparaciones multiples reduce la significancia de la mayoria de las diferencias observadas.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- mlx-lm requiere un pull request no fusionado para cargar Qwen4, lo que anade friccion de integracion.
- El motor Splash necesita macOS 26.4 o superior.
- Las tablas n-gram anaden 10,73 GiB en disco a cualquier build y deben transmitirse desde el SSD en Splash o mantenerse en memoria en mlx-lm, lo que afecta a la latencia y al consumo de memoria.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perdida de conocimiento en MMLU sugiere mayor propension a errores facticos que las builds de mayor precision.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thuul/Qwen4-35B-A3B-mlx-2bit-dwq
- Build Quality (3-bit DWQ): https://huggingface.co/Thuul/Qwen4-35B-A3B-mlx-3bit-dwq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
