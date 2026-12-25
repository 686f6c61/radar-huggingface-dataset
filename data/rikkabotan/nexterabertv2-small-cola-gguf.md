# RikkaBotan/NexteraBERTv2-small-cola-gguf

## Resumen

NexteraBERTv2-small-cola-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small-cola, un modelo encoder de classificacion de secuencias (pipeline text-classification) afinado por el investigador independiente RikkaBotan. El modelo base cuenta con 62.002.200 parametros y esta orientado a tareas de clasificacion de texto en ingles, probablemente en el ambito de deteccion de texto generado por IA o atribucion (el sufijo "cola" sugiere un corpus tipo COLING/CoLA, aunque el autor no lo detalla en la model card).

La relevancia de esta publicacion radica en el formato: los pesos se empaquetan en contenedores GGUF con cuantizaciones ggml (de F32 a Q4_K_M), pero la arquitectura NexteraBERTv2 no es compatible con llama.cpp. En su lugar, el autor proporciona un runtime C++ propio, NexteraBERTv2.cpp, que ejecuta la inferencia en CPU sobre kernels int8 sin necesidad de PyTorch, lo que permite desplegar un clasificador de 62 M de parametros en ~44 MiB de disco con una perdida de precision inferior a 1,3 puntos de MCC.

Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y cabeza de clasificacion. El repo ocupa 0,6 GB en total y acumula 215 descargas en la fecha de actualizacion (24 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 62.002.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; runtime propio NexteraBERTv2.cpp, incompatible con llama.cpp) |

Tamano de cada fichero segun la model card:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| NexteraBERTv2-small-cola-F32.gguf | F32 | sin cuantizar | 240,0 MiB |
| NexteraBERTv2-small-cola-F16.gguf | F16 | media precision | 122,3 MiB |
| NexteraBERTv2-small-cola-Q8_0.gguf | Q8_0 | 8 bits | 67,1 MiB |
| NexteraBERTv2-small-cola-Q6_K.gguf | Q6_K | 6 bits | 55,3 MiB |
| NexteraBERTv2-small-cola-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 49,6 MiB |
| NexteraBERTv2-small-cola-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 44,2 MiB |

## Arquitectura y entrenamiento

El modelo base es NexteraBERTv2-small-cola, una arquitectura encoder tipo BERT (familia NexteraBERTv2) con cabeza de clasificacion de secuencias, afinada para text-classification. La model card no especifica numero de capas, dimension oculta, cabezas de atencion ni longitud maxima de secuencia; estos datos deberian consultarse en la ficha del modelo base. La cuantizacion afecta unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas de un multiplo de 256 pesos y, en caso contrario, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp.

El autor no detalla en esta ficha el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habitual en un encoder de clasificacion). El proceso de cuantizacion se realizo con NexteraBERTv2.cpp y la validacion de precision se hizo descuantizando cada fichero y ejecutandolo en el mismo modelo PyTorch que los pesos originales, de modo que la unica variable es la cuantizacion. El runtime C++ cuantiza ademas las activaciones a 8 bits. Segun el autor, sobre los modelos comprobados Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3.

## Capacidades

- Clasificacion de secuencias en ingles (pipeline text-classification), con soporte de pares de oraciones ("first sentence", "second sentence (or omit)").
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python); todos los tipos cuantizados comparten kernel int8 y corren a la misma velocidad.
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` (descuantizado: menor en disco, no mas rapido).
- No dispone de generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un encoder discriminativo.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan modos especiales (thinking mode u otros).

## Casos de uso

- Moderacion y filtrado de contenido en ingles: clasificador de 62 M de parametros ejecutable en CPU en ~44 MiB (Q4_K_M) permite desplegar un filtro de aceptacion/rechazo en un servicio backend sin GPU, con coste marginal por peticion muy bajo.
- Deteccion de texto generado por IA o atribucion de autoria: el sufijo "cola" y la metrica MCC (Matthews Correlation Coefficient) de la model card sugieren una tarea de clasificacion binaria o de desequilibrio de clases; el modelo puede integrarse en pipelines editoriales para marcar contenido sospechoso.
- Clasificacion de pares de oraciones (NLI, similitud semantica o parafrasis): la API `model.logits("first sentence", "second sentence")` admiten pares, lo que permite tareas de entailment o comparacion de textos en ingles.
- Enrutado y triaje en pipelines de atencion al cliente: clasificar tickets o mensajes entrantes en categorias (queja, consulta, reclamacion) antes de pasarlos a un modelo generativo o a un humano, reduciendo el uso de LLM.
- Analisis de sentimiento o clasificacion de reseñas a gran escala: con 62 M de parametros y ~44 MiB en disco, es viable procesar millones de documentos en CPU en modo batch.
- Etiquetado automatico de datasets para entrenamiento: uso del modelo como generador de pseudoetiquetas en un pipeline de data labeling en ingles.
- Despliegue en entornos edge o servidores sin GPU: al no depender de PyTorch ni de CUDA, puede embeberse en contenedores ligeros o en dispositivos con recursos limitados.

## Benchmarks y rendimiento

La model card publica una tabla de precision frente al modelo fp32 sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno se multiplican por 100.

| Tipo | MCC | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 65,21 | - | - |
| F32 | 65,21 | 100,00 | 1,0000 |
| F16 | 65,21 | 100,00 | 1,0000 |
| Q8_0 | 64,75 | 99,80 | 0,9999 |
| Q6_K | 64,67 | 99,40 | 0,9985 |
| Q5_K_M | 65,74 | 99,40 | 0,9947 |
| Q4_K_M | 65,07 | 97,60 | 0,9876 |

Resultados de velocidad (grafico enlazado en la model card): latencia de una secuencia en CPU (Core Ultra 7 265K, 18 hilos) sobre los encoders extratiny/small/base en ingles. Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 (2,0x a 3,5x con batch de 8). No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SuperGLUE, etc.) ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 (ejecucion en CPU). En memoria principal, el fichero Q4_K_M ocupa 44,2 MiB y F32 240,0 MiB, mas el overhead del runtime.
- GPU recomendadas: no aplica; el runtime de NexteraBERTv2.cpp corre en CPU con kernel int8.
- Caben en cualquier equipo, incluidos portatiles y dispositivos de recursos limitados (hasta 240 MiB en F32).
- Opciones de despliegue: `nexterabertv2-cli` o binding de Python del repo NexteraBERTv2.cpp; carga en PyTorch descuantizando con `python/nexterabert_v2_gguf.py`. No es compatible con llama.cpp, llama-server ni llama-embedding; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: el grafico del autor muestra para Q4_K_M en CPU (Core Ultra 7 265K, 18 hilos) una aceleracion de 2,3x a 5,0x frente a PyTorch fp32 por secuencia; los milisegundos absolutos no se transcriben en la informacion disponible, pero deben leerse del grafico enlazado.

## Comparativa con modelos similares

No se dispone de datos comparativos directos en la informacion proporcionada. Como referencia estructural, los encoders tipo BERT de ~62 M de parametros suelen compararse con DistilBERT-base, MobileBERT o MiniLM-L6; sin embargo, la model card no publica resultados frente a ninguno de ellos y la tarea concreta ("cola") no esta definida con suficiente detalle para emparejar una comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| NexteraBERTv2-small-cola-gguf | 62,0 M | no disponible | MIT | HF (GGUF), runtime C++ propio | MCC 65,21 fp32 / 65,07 Q4_K_M |
| Alternativas de ~60 M tipo DistilBERT/MiniLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero al estar entrenado solo en ingles hereda los sesgos tipicos de los encoders BERT fine-tuned sobre un corpus monolingue.
- Riesgo de alucinacion: bajo en el sentido generativo (es un encoder discriminativo), pero la cabeza de clasificacion puede asignar etiquetas con confianza alta a entradas fuera de dominio.
- Cobertura linguistica limitada al ingles; no apta para texto en castellano u otros idiomas sin reentrenamiento.
- Incompatibilidad con llama.cpp: los ficheros usan el contenedor GGUF pero no se cargan en `llama-server` ni `llama-embedding`. Requieren el runtime C++ NexteraBERTv2.cpp o el script de descuantizacion para PyTorch.
- La licencia MIT permite uso comercial sin restricciones significativas, aunque se recomienda revisar la model card del modelo base (RikkaBotan/NexteraBERTv2-small-cola) por si anade condiciones adicionales.
- El C++ runtime cuantiza las activaciones a 8 bits, lo que introduce un error adicional medido en la tabla de precision (hasta ~1,3 puntos de MCC en Q4_K_M).
- Datos ausentes en la documentacion: contexto maximo, detalle de la arquitectura (capas, dimensiones, cabezas), composicion del dataset de entrenamiento y definicion exacta de la etiqueta "cola". Conviene verificar la ficha del modelo base antes de llegar a produccion.
- Repositorio con 0 likes y 215 descargas en la fecha de actualizacion: comunidad todavia muy pequena, sin validacion externa ni auditoria independiente.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/RikkaBotan/NexteraBERTv2-small-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-cola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en Hugging Face: https://huggingface.co/RikkaBotan
- Twitter/X del autor: https://twitter.com/peony__snow
- Otro modelo/logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
