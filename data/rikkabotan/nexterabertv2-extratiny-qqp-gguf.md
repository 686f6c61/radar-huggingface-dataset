# RikkaBotan/NexteraBERTv2-extratiny-qqp-gguf

## Resumen

NexteraBERTv2-extratiny-qqp-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-extratiny-qqp, un encoder afinado para la tarea QQP (Quora Question Pairs, deteccion de preguntas duplicadas). Lo desarrolla RikkaBotan, investigador independiente japones, y se distribuye bajo licencia MIT con identificador de pipeline `text-classification` y soporte exclusivo para ingles.

El modelo cuenta con 19.558.420 parametros totales y un tamano de repositorio de 0,2 GB. Se ofrece en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 78,0 MiB a 15,5 MiB, lo que permite ejecutarlo en CPU con el runtime C++ propio NexteraBERTv2.cpp sin dependencias de PyTorch. Su relevancia actual radica en que demuestra un flujo de cuantizacion extremo a extremo para encoders BERT con un impacto medido en precision de apenas 1,3 puntos entre fp32 y Q4_K_M.

La ficha se centra en el artefacto GGUF publicado; los detalles de entrenamiento del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), disenado para clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), pesos 2D cuantizados; normas, sesgos y tensores pequenos en float32 |

Tamano por variante:

| Fichero | Tipo | Peso | Tamano |
|---|---|---|---|
| NexteraBERTv2-extratiny-qqp-F32.gguf | F32 | sin cuantizar | 78,0 MiB |
| NexteraBERTv2-extratiny-qqp-F16.gguf | F16 | media precision | 40,9 MiB |
| NexteraBERTv2-extratiny-qqp-Q8_0.gguf | Q8_0 | 8 bits | 23,6 MiB |
| NexteraBERTv2-extratiny-qqp-Q6_K.gguf | Q6_K | 6 bits | 19,5 MiB |
| NexteraBERTv2-extratiny-qqp-Q5_K_M.gguf | Q5_K_M | 5 bits (proyecciones de salida a 6 bits) | 17,4 MiB |
| NexteraBERTv2-extratiny-qqp-Q4_K_M.gguf | Q4_K_M | 4 bits (proyecciones de salida a 6 bits) | 15,5 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder tipo BERT de la familia NexteraBERTv2, afinado para clasificacion de secuencias (tarea QQP). La model card no detalla la arquitectura interna del encoder (numero de capas, dimensiones ocultas, numero de cabezas) ni la longitud maxima de secuencia; solo se indica que la cabeza y el tokenizador van embebidos en cada fichero GGUF junto a los pesos y los hiperparametros.

El proceso de cuantizacion se realizo con la herramienta NexteraBERTv2.cpp, aplicando los formatos de cuantizacion de ggml (los mismos que usa llama.cpp, aunque llama.cpp no reconoce esta arquitectura). Solo se cuantizan las matrices 2D de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas multiplos de 256 pesos; en caso contrario se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano. El runtime C++ cuantiza ademas las activaciones a 8 bits en los tipos cuantizados, lo que explica que todos los tipos cuantizados corran a la misma velocidad con un kernel int8. No se indica si el modelo base uso RLHF, DPO ni otros metodos de alineacion, ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion de secuencias: emite logits para una o dos frases, orientado a tareas de emparejamiento de frases como QQP.
- Deteccion de preguntas duplicadas o semanticamente equivalentes en ingles.
- Ejecucion en CPU sin PyTorch mediante el runtime C++ (CLI o binding Python).
- Inferencia con activaciones int8 en tipos cuantizados.
- Tokenizador y cabeza embebidos en el propio fichero GGUF: un unico fichero es autocontenido.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Deduplicacion de FAQs y bases de conocimiento: clasificar si dos preguntas de una misma empresa son equivalentes, con los logits del modelo como senal de similitud; el modelo cabe en 15,5 MiB y corre en CPU.
- Moderacion de foros de preguntas y respuestas: detectar preguntas repetidas antes de publicarlas, integrado en un servicio backend en C++ o como binding Python.
- Enrutado de tickets de soporte: comparar la pregunta del usuario con un catalogo de intents para asignar el ticket al departamento correcto.
- Motores de busqueda interna: puntuar pares consulta-documento para reranking ligero en servidor sin GPU.
- Normalizacion de datasets de entrenamiento: agrupar preguntas equivalentes antes de construir datasets de QA.
- Inferencia en entornos embebidos o sin GPU: despliegue en dispositivos con poca memoria reiniciando el proceso C++ sin dependencias pesadas, gracias a los 15,5 MiB de Q4_K_M.

## Benchmarks y rendimiento

Datos de precision frente al modelo fp32 (500 ejemplos de validacion; las puntuaciones salvo el coseno estan multiplicadas por 100):

| Tipo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 89,60 | - | - |
| F32 | 89,60 | 100,00 | 1,0000 |
| F16 | 89,60 | 100,00 | 1,0000 |
| Q8_0 | 89,60 | 100,00 | 0,9998 |
| Q6_K | 89,80 | 99,80 | 0,9989 |
| Q5_K_M | 90,20 | 99,40 | 0,9934 |
| Q4_K_M | 90,20 | 98,60 | 0,9817 |

Rendimiento: con una CPU Core Ultra 7 265K a 18 hilos, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 para una secuencia (2,0 a 3,5 veces para un batch de 8). Todos los tipos cuantizados corren a la misma velocidad porque comparten kernel int8; el tipo solo cambia el tamano en disco y la precision.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GLUE, etc.) en la informacion disponible; solo la metrica de precision del propio autor para la tarea QQP.

## Requisitos de hardware

- VRAM estimada: no disponible como GPU; el runtime solo soporta CPU (con kernel int8 en los tipos cuantizados).
- Consumo de memoria por variante: 78,0 MiB (F32), 40,9 MiB (F16), 23,6 MiB (Q8_0), 19,5 MiB (Q6_K), 17,4 MiB (Q5_K_M), 15,5 MiB (Q4_K_M).
- GPUs recomendadas: no aplica; el modelo se ejecuta en CPU. Cabe en cualquier CPU consumer, incluida la referencia Core Ultra 7 265K del autor.
- Opciones de despliegue: NexteraBERTv2.cpp (binario `nexterabertv2-cli` o binding Python `nexterabertv2_cpp`); tambien `python/nexterabert_v2_gguf.py` para cargar los ficheros en el modelo PyTorch de forma de-cuantizada. No es compatible con llama-server ni llama-embedding.
- Latencia y throughput: el autor publica un grafico de latencia para los encoders extratiny, small y base en ingles; no se dan valores numericos concretos en la informacion disponible. Los tipos cuantizados son entre 2,3 y 5,0 veces mas rapidos que PyTorch fp32 en una secuencia.

## Comparativa con modelos similares

No se han incluido en la informacion disponible modelos comparables de la misma categoria (encoders diminutos para QQP). Comparativa con el unico modelo referenciado, su base no cuantizada:

| Modelo | Parametros | Formato | Licencia | Ejecucion |
|---|---|---|---|---|
| NexteraBERTv2-extratiny-qqp | 19.558.420 | safetensors / PyTorch (presumible) | MIT | PyTorch (CPU/GPU) |
| NexteraBERTv2-extratiny-qqp-gguf (este) | 19.558.420 | GGUF (6 tipos) | MIT | CPU con NexteraBERTv2.cpp |

El resto de alternativas como modelos BERT tiny o distilados para QQP no se ha documentado en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- El modelo solo entiende ingles; no hay evaluacion para otros idiomas.
- Es un encoder de clasificacion, no generativo: no puede responder preguntas ni mantener conversaciones, solo emitir logits para pares de frases.
- Riesgo de alucinacion no aplica como tal, pero si hay que tratar la salida como puntuacion probabilistica sujeta a sesgos del dataset QQP (sesgos de temas y estilo de Quora).
- No se documentan sesgos, filtros de seguridad ni evaluaciones demograficas.
- Los ficheros GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) porque la arquitectura NexteraBERTv2 no esta soportada; requieren el runtime C++ del autor.
- La licencia MIT permite uso comercial, pero la documentacion de la model card advierte de que no hay garantias ni soporte del autor.
- La cuantizacion usa un kernel int8 para las activaciones; conviene validar con los propios datos de dominio, ya que la precision reportada es sobre 500 ejemplos de validacion del autor y no de un benchmark publico.
- Los tamaños de fichero y la longitud de contexto no constan: la longitud de contexto no esta disponible.
- Repositorio con 200 descargas y 0 likes: bajo numero de usuarios, lo que reduce la probabilidad de encontrar problemas resueltos en la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qqp
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor: https://twitter.com/peony__snow
