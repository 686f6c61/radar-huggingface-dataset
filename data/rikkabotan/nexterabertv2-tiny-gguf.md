# RikkaBotan/NexteraBERTv2-tiny-gguf

## Resumen

NexteraBERTv2-tiny-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-tiny, un encoder preentrenado con cabecera de masked language modeling (MLM) desarrollado por el investigador independiente japones RikkaBotan. El modelo tarea es `fill-mask` en ingles y cuenta con unos 34,2 millones de parametros de pesos completos, lo que lo situa en la categoria de encoders "tiny" para tareas de comprension del lenguaje y generacion de embeddings.

Su relevancia practica reside en el runtime: los ficheros se generan con NexteraBERTv2.cpp, un runtime en C++ con enlace en Python que ejecuta el modelo en CPU sin necesidad de PyTorch y con un kernel int8 compartido por todos los tipos cuantizados. Segun el autor, Q4_K_M resulta entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch para una secuencia en un Core Ultra 7 265K (18 hilos). El repositorio completo ocupa 0,4 GB y el fichero mas pequeno pesa 29,0 MiB, lo que facilita el despliegue en entornos con recursos limitados.

Es importante senalar que, aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura es desconocida para llama.cpp, por lo que no cargan en `llama-server` ni en `llama-embedding`: requieren el runtime propio de NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT con cabecera de MLM (arquitectura `nexterabert_v2`) |
| Parametros totales | 34.239.954 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); en el repo base, formato no disponible |

## Arquitectura y entrenamiento

El modelo base es NexteraBERTv2-tiny, un encoder preentrenado con cabecera de masked language modeling. La model card de esta variante cuantizada no detalla la arquitectura interna (numero de capas, dimension oculta, cabezas de atencion ni funcion de activacion), ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se indica la longitud de contexto soportada.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento, sino en la cuantizacion y el runtime. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, convoluciones, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos y, cuando no se cumple, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp. Cada fichero es autocontenido: incluye pesos, hiperparametros, tokenizador y cabecera. El runtime C++ cuantiza ademas las activaciones a 8 bits, y todos los tipos cuantizados comparten el mismo kernel int8, de modo que el tipo elegido solo afecta al tamano y a la precision, no a la velocidad.

## Capacidades

- Relleno de mascaras (`fill-mask`): predice los tokens mas probables para posiciones enmascaradas, con soporte para multiples mascaras en una misma frase.
- Generacion de embeddings: la API del runtime expone `encode`, que devuelve representaciones con mean-pooling y normalizacion L2.
- Comprension del lenguaje en ingles: el modelo esta entrenado exclusivamente para ese idioma.
- Inferencia en CPU sin dependencias de PyTorch, mediante el CLI `nexterabertv2-cli` o el binding de Python.
- Carga alternativa en PyTorch: el script `python/nexterabert_v2_gguf.py` descomprime los ficheros GGUF a un modelo PyTorch (menor en disco, pero sin ganancia de velocidad).
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Relleno de mascaras en pipelines de NLP: completar palabras omitidas en ingles con `fill_mask`, util en prototipado rapido y en tareas de clozing o correccion asistida.
- Busqueda semantica y recuperacion de documentos: generar embeddings mean-pooled y normalizados L2 con `encode` para indexar y consultar colecciones de textos cortos en ingles.
- Clasificacion de texto por embeddings: usar los vectores del modelo como entrada de clasificadores sencillos (regresion logistica, SVM) en entornos sin GPU.
- Deduplicacion y agrupamiento de textos: comparar similitudes coseno entre embeddings para detectar duplicados o agrupar documentos similares en procesos por lotes.
- Despliegue embebido o en servidores sin GPU: con 29,0 MiB en Q4_K_M y un runtime C++ sin PyTorch, encaja en dispositivos de borde, contenedores pequenos o entornos de CI donde instalar el stack de PyTorch no es viable.
- Filtros previos en pipelines de datos: disponer de un encoder ligero en CPU permite clasificar, filtrar o marcar textos antes de pasarlos a modelos mayores, reduciendo el coste del pipeline.

## Benchmarks y rendimiento

La model card publica unicamente evaluaciones de fidelidad de la cuantizacion frente al modelo fp32, medidas sobre 1370 ejemplos de validacion. Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Fichero | MLM top-1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 39.34 | - | - |
| F32 | 39.34 | 100.00 | 1.0000 |
| F16 | 39.34 | 99.93 | 1.0000 |
| Q8_0 | 39.71 | 98.03 | 0.9999 |
| Q6_K | 39.71 | 98.03 | 0.9999 |
| Q5_K_M | 40.29 | 92.85 | 0.9992 |
| Q4_K_M | 39.85 | 92.41 | 0.9988 |

En rendimiento, el autor indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch para una secuencia, y entre 2,0 y 3,5 veces para un lote de 8, medido en un Core Ultra 7 265K con 18 hilos. Esos datos corresponden a los encoder extratiny, small y base, no especificamente al tiny. No se publican resultados de benchmarks estandar como MMLU, GLUE o SQuAD en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el runtime C++ no requiere GPU ni PyTorch.
- Memoria: el fichero mas pequeno (Q4_K_M) ocupa 29,0 MiB en disco y Q8_0/Q6_K 38,8 MiB; el F32 completo suma 134,0 MiB, por lo que cabe en cualquier equipo, incluida una Raspberry Pi o un contenedor pequeno.
- GPU: no aplicable con el runtime C++. La carga en PyTorch mediante descompresion puede ejecutarse en GPU, pero el autor no recomienda esa ruta por velocidad.
- Despliegue: `nexterabertv2-cli` o el binding Python `nexterabertv2_cpp` del repositorio NexteraBERTv2.cpp. No es compatible con llama.cpp (`llama-server`, `llama-embedding`), vLLM, Ollama ni TGI.
- Latencia y throughput: la model card muestra una grafica de latencia en el repositorio de GitHub (Core Ultra 7 265K, 18 hilos) con una mejora de 2,3x a 5,0x frente a PyTorch fp32, pero no se detallan valores absolutos en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Runtime |
|---|---|---|---|---|---|---|
| NexteraBERTv2-tiny-gguf | 34,2 M | No disponible | Ingles | MIT | GGUF | NexteraBERTv2.cpp (CPU) |
| NexteraBERTv2-tiny (base) | 34,2 M | No disponible | Ingles | MIT | No disponible | PyTorch |
| Otros encoders tiny (p. ej. BERT-tiny, DistilBERT) | ~4 M-66 M | 512 tokens en la familia BERT | Ingles o multilingue | Apache-2.0 / MIT segun variante | safetensors, GGUF via llama.cpp en algunos casos | PyTorch, ONNX, llama.cpp |

La comparativa detallada con resultados de rendimiento frente a alternativas no esta disponible en la informacion proporcionada: no se han publicado benchmark estandar del modelo. La ventaja diferencial de esta publicacion es el runtime C++ sin dependencias frente a la ruta PyTorch convencional de los encoders BERT, a cambio de no ser compatible con el ecosistema llama.cpp.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas, ni siquiera el castellano.
- Riesgo de alucinacion y sesgos: al ser un encoder de 34,2 M de parametros entrenado sobre datos no documentados en la ficha, sus predicciones pueden reflejar sesgos del corpus de entrenamiento y no hay informacion sobre mitigaciones.
- Incompatibilidad con llama.cpp: aunque los ficheros son GGUF, no cargan en `llama-server`, `llama-embedding`, Ollama ni otras herramientas basadas en llama.cpp; requieren el runtime NexteraBERTv2.cpp compilado.
- No es un modelo generativo de texto libre: la tarea es `fill-mask` y generacion de embeddings, no chat ni razonamiento de multiples pasos.
- Precisión limitada: Q4_K_M y Q5_K_M reducen la concordancia con fp32 por debajo del 93 % en la metrica de concordancia, aunque la similitud coseno se mantiene por encima de 0,998; para maximizar fidelidad conviene Q8_0 o F16.
- Longitud de contexto no documentada: no hay datos oficiales sobre la ventana maxima, por lo que en produccion conviene validar el comportamiento con textos largos.
- Proyecto de autor individual: el mantenimiento depende de un unico investigador, con implicaciones para soporte y garantias a largo plazo.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de copyright.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
