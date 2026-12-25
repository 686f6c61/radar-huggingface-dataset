# RikkaBotan/NexteraBERTv2-JaEn-base-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-base-jsts-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-base-jsts, un encoder bilingue japones-ingles afinado por el investigador independiente RikkaBotan. El paquete incluye seis ficheros autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) en tipos F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, con tamanos que van de 633,5 MiB a 112,4 MiB.

El detalle tecnico mas relevante es que, aunque el contenedor es GGUF y la cuantizacion usa los formatos de ggml, la arquitectura no es conocida por llama.cpp: los ficheros no se cargan en `llama-server` ni en `llama-embedding`. Se ejecutan en CPU mediante el runtime en C++ de NexteraBERTv2.cpp (linea de comandos o binding de Python), sin necesidad de PyTorch, y los tipos cuantizados se apoyan en un kernel int8.

Su interes practico radica en la relacion entre tamano y fidelidad: el propio autor reporta que Q8_0 se mantiene a menos de 0,4 puntos del modelo fp32 y Q4_K_M a menos de 1,3 puntos, con una latencia en CPU de 2,3x a 5,0x menor que PyTorch fp32. Es, por tanto, una alternativa para inferencia de clasificacion en entornos sin GPU y con dependencias minimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer para clasificacion de secuencias (NexteraBERTv2), con cabeza de clasificacion incluida en el fichero |
| Parametros totales | No disponible de forma explicita; el fichero F32 ocupa 633,5 MiB, coherente con un tamano base en el rango de cientos de millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M (proyecciones de salida en 6 bits), Q4_K_M (proyecciones de salida en 6 bits) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml) |

Ficheros publicados en el repositorio (1,6 GB en total):

| Fichero | Tipo | Peso | Tamano |
|---|---|---:|---:|
| NexteraBERTv2-JaEn-base-jsts-F32.gguf | F32 | sin cuantizar | 633,5 MiB |
| NexteraBERTv2-JaEn-base-jsts-F16.gguf | F16 | media precision | 320,8 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q8_0.gguf | Q8_0 | 8 bits | 174,2 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q6_K.gguf | Q6_K | 6 bits | 142,5 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 127,0 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 112,4 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias, bilingue japon-ingles, y cuantizado posteriormente mediante NexteraBERTv2.cpp. La cuantizacion se aplica unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. En los tipos K, el autor aplica la regla de llama.cpp: se requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen se asignan al tipo uniforme mas cercano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO en la model card. En cuanto a la evaluacion de fidelidad de la cuantizacion, el autor dequantiza cada fichero y lo ejecuta en el mismo modelo de PyTorch con los pesos originales, de modo que la unica diferencia es la cuantizacion; el runtime en C++ anade ademas una cuantizacion de activaciones a 8 bits para los tipos cuantizados. La medicion se hizo sobre 500 ejemplos de validacion con posiciones enmascaradas.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), con la cabeza de clasificacion incluida en cada fichero GGUF.
- Procesamiento bilingue japones-ingles en un mismo modelo.
- Inferencia pura en CPU mediante el runtime en C++, sin dependencias de PyTorch.
- Ejecucion de todos los tipos cuantizados a la misma velocidad, al compartir el kernel int8.
- API de Python mediante el binding `nexterabertv2_cpp`, con metodo `logits` para obtener las puntuaciones de salida.
- Conversor alternativo que carga el fichero GGUF en el modelo de PyTorch (modo dequantizado, mas compacto en disco pero no mas rapido).
- No hay informacion disponible sobre generacion de texto, tool calling, capacidad de agentes o modo de razonamiento por pasos; el modelo es un encoder de clasificacion, no un modelo generativo.

## Casos de uso

- Clasificacion de textos en japones e ingles en entornos sin GPU: el modelo se carga con `nexterabertv2-cli` o el binding de Python sobre CPU y, segun el autor, el tipo Q4_K_M en C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 en una sola secuencia.
- Servicios de clasificacion embebidos con huella minima: el fichero Q4_K_M ocupa 112,4 MiB, lo que permite distribuirlo dentro de contenedores o aplicaciones de escritorio sin traer las dependencias de PyTorch.
- Filtrado o etiquetado masivo por lotes en CPU: con un batch de 8, el autor reporta una mejora de 2,0x a 3,5x frente a PyTorch fp32, adecuado para prerprocesar corpus antes de otros pipelines.
- Evaluacion de calidad y comparacion de configuraciones: la tabla de fidelidad del autor (Spearman 89,57 para Q4_K_M frente a 89,71 para fp32, con coseno 0,9997) permite elegir cuantizacion segun la restriccion de tamano.
- Clasificacion de pares de frases o tareas de similitud: la API `logits` acepta dos frases o una sola, lo que cubre tareas de pares de sentencias y clasificacion individual.
- Prototipado con Python sin stack de ML: el binding de Python del runtime C++ permite obtener logits desde scripts sencillos en maquinas con CPU y sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor unicamente reporta metricas internas de fidelidad de la cuantizacion frente al modelo fp32 original, sobre 500 ejemplos de validacion con posiciones enmascaradas; los valores distintos del coseno estan multiplicados por 100:

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 89,71 | - |
| F32 | 89,71 | 1,0000 |
| F16 | 89,71 | 1,0000 |
| Q8_0 | 89,70 | 1,0000 |
| Q6_K | 89,70 | 1,0000 |
| Q5_K_M | 89,79 | 0,9999 |
| Q4_K_M | 89,57 | 0,9997 |

Rendimiento declarado: con Q4_K_M en el runtime C++, 2,3x a 5,0x mas rapido que PyTorch fp32 para una secuencia y 2,0x a 3,5x para un batch de 8, medido sobre los encoders English extratiny/small/base en un Core Ultra 7 265K con 18 hilos. Todos los tipos cuantizados rinden a la misma velocidad porque comparten kernel int8; el tipo solo afecta a tamano y precision. En los modelos comprobados, Q8_0 se queda a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3 puntos.

## Requisitos de hardware

- VRAM: no aplica para el runtime C++, que ejecuta en CPU. En el modo dequantizado en PyTorch, el fichero F32 (633,5 MiB de pesos) es el que marca el consumo base, mas las activaciones.
- GPU recomendadas: no disponible; el autor no documenta ejecucion en GPU.
- Ejecucion en CPU: funciona en cualquier CPU moderna con el runtime de NexteraBERTv2.cpp; la medicion de referencia usa un Core Ultra 7 265K con 18 hilos.
- Almacenamiento: de 633,5 MiB (F32) a 112,4 MiB (Q4_K_M) por fichero.
- Opciones de despliegue: NexteraBERTv2.cpp (linea de comandos `nexterabertv2-cli` o binding de Python `nexterabertv2_cpp`), construido con `cmake -B build && cmake --build build --config Release -j`; tambien `python/nexterabert_v2_gguf.py` para cargar en PyTorch dequantizado. No funciona en vLLM, llama.cpp, `llama-server`, `llama-embedding`, Ollama ni TGI, porque esas herramientas no conocen la arquitectura.
- Latencia: no se publican valores absolutos en milisegundos, solo los factores de mejora frente a PyTorch fp32 citados arriba.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otros encoders de clasificacion bilingues (por ejemplo, variantes de BERT base o modelos multilingues de tamano similar). Los unicos datos de referencia disponibles son internos al propio proyecto:

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsts-gguf | No disponible (F32 633,5 MiB) | No disponible | Spearman 89,57 en Q4_K_M segun metrica propia del autor | CC-BY-SA-4.0 | Hugging Face, ficheros GGUF |
| NexteraBERTv2-JaEn-base-jsts (original) | Base del modelo | No disponible | Spearman 89,71 en fp32 segun el autor | CC-BY-SA-4.0 | Hugging Face |
| Otros encoders de clasificacion Ja/En | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los ficheros no cargan en llama.cpp ni en sus servidores (`llama-server`, `llama-embedding`), pese a usar el contenedor GGUF y los tipos de ggml: requieren el runtime de NexteraBERTv2.cpp.
- Licencia CC-BY-SA-4.0: cualquier uso, incluido el comercial, obliga a atribuir al autor y a compartir los derivados bajo la misma licencia, con la clausula share-alike correspondiente.
- La cuantizacion introduce una degradacion pequena pero medible: en el modo C++ las activaciones se cuantizan a 8 bits, y en los modelos comprobados Q8_0 puede perder hasta 0,4 puntos y Q4_K_M hasta 1,3 puntos frente a fp32.
- Los datos de evaluacion se limitan a 500 ejemplos de validacion con posiciones enmascaradas y a la metrica Spearman del propio autor; no hay benchmarks estandar ni evaluacion independiente.
- La cobertura linguistica se limita a japones e ingles; no hay informacion sobre otros idiomas.
- No se han publicado datos sobre sesgos, tasa de alucinacion, longitudes maximas de secuencia ni contexto soportado.
- El modelo es un encoder de clasificacion: no es adecuado para tareas generativas, tool calling o agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsts-gguf
- Modelo base (no cuantizado): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsts
- Runtime y repositorio del proyecto: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime C++ frente a PyTorch: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
