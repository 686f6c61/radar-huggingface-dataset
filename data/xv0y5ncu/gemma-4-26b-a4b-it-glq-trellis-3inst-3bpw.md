# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw

## Resumen

Este repositorio contiene una cuantización de `google/gemma-4-26B-A4B-it`, un modelo de lenguaje de arquitectura MoE (mixture of experts) de Google, realizada con la herramienta GLQ (GitHub: cnygaard/glq) empleando un códec trellis (TCQ, QTIP-style) a 3 bits por peso en la variante sin búsqueda en tablas denominada 3INST, con tasa uniforme en todas las capas. El resultado es un checkpoint de 11,9 GB en disco que carga 10,41 GiB de pesos en vLLM, frente a los 14,4 GiB de la variante trellis a 4 bpw y los ~14,98 GB de la variante E8-shell a 3 bpw.

La relevancia de esta ficha radica en que el autor documenta cifras medidas de calidad (AIME 2026, avg@8), huella de memoria y rendimiento en vLLM sobre una RTX PRO 6000 Blackwell, además de advertir de un fallo conocido en la ruta de Hugging Face transformers para los tensores `Gemma4TextExperts` apilados de gemma-4 MoE bajo cualquier códec GLQ. Es, por tanto, un artefacto de cuantización experimental orientado a despliegue con vLLM, no a inferencia genérica con transformers.

El modelo base tiene 26B parámetros totales con 4B activos (según el nombre `26B-A4B`), aunque los metadatos del Hub informan de 5.954.861.006 parámetros en los pesos del repositorio, cifra que corresponde a los pesos cuantizados almacenados y no al total del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, base `google/gemma-4-26B-A4B-it`; tensores de expertos apilados (`Gemma4TextExperts`) |
| Parametros totales | 26B (según nombre del modelo base); metadatos del Hub del repo cuantizado: 5.954.861.006 parámetros en pesos |
| Parametros activos | 4B (según nombre `26B-A4B`) |
| Longitud de contexto | No disponible en la información proporcionada; el benchmark usó un presupuesto de razonamiento de 32k tokens y `max_model_len 2048` en las pruebas de velocidad |
| Tipos de cuantizacion | GLQ trellis (TCQ, QTIP-style) a 3 bits por peso, variante 3INST lookup-free, tasa uniforme en todas las capas; SQNR medio de pesos 16,38 dB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería `trellis`); tamaño del repo 11,9 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo base `google/gemma-4-26B-A4B-it`. La arquitectura subyacente es un transformer MoE con 26B parámetros totales y 4B activos. La cuantización se realizó con GLQ usando un códec trellis (TCQ) al estilo QTIP, con codebook de 3 bits por peso y la variante 3INST sin búsqueda en tablas, aplicada de forma uniforme a todas las capas. El proceso se ejecutó con el comando `glq-quantize --model google/gemma-4-26B-A4B-it --codebook trellis --bpw 3 --nsamples 128 --seqlen 2048 --streaming`, con la variable `GLQ_TRELLIS_VARIANT=3inst` y `GLQ_QUANT_EXPERT_WORKERS=1`.

El autor documenta que `GLQ_QUANT_EXPERT_WORKERS=1` es obligatorio a esta tasa de bits: el pool de expertos por defecto de 8 hilos compite con la captura de CUDA graphs y aborta con un assert en el dispositivo. A 3 bpw el espacio de estados de Viterbi se duplica (2^(16-K)), lo que desplaza el umbral de chunk entre grafo y modo eager y provoca que ambas rutas se ejecuten concurrentemente; el arreglo adecuado sería `capture_error_mode="thread_local"` en la captura. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, con presupuesto de tokens de razonamiento configurable (el benchmark usó 32k).
- Razonamiento matemático competitivo: el modelo base obtiene 88,3% en AIME 2026 (avg@8) según la cifra publicada por Google; esta cuantización mide 82,08%.
- Capacidad de seguir instrucciones, dado que el modelo base es la variante `-it`.
- Muestreo configurable: los valores por defecto del modelo (temp 1,0 / top_p 0,95 / top_k 64) se usaron en las mediciones.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático y de competición en entornos con VRAM limitada: el checkpoint resuelve 27 de 30 problemas de AIME 2026 con pass@8 y 18 de 30 en las 8 muestras, ocupando 10,41 GiB de pesos, lo que permite desplegarlo en GPUs donde la versión bf16 (48,5 GiB) no cabe.
- Servicio de inferencia con vLLM en una sola GPU: el autor midió 89,9 tok/s con batch 1 y TTFT de 22 ms, y 1518 tok/s agregados con batch 32 (47,4 tok/s por stream, TTFT de 481 ms) sobre una RTX PRO 6000 Blackwell, adecuado para cargas interactivas de un solo stream o de batches moderados.
- Despliegue con caché KV extensa: vLLM reporta capacidad de KV de 317.931 tokens con `max_model_len 2048`, lo que permite atender muchas conversaciones concurrentes o contextos largos en la misma GPU.
- Experimentación con cuantización trellis en investigación: el checkpoint sirve como referencia reproducible de un códec TCQ 3INST a 3 bpw con cifras de SQNR (16,38 dB) y calidad medidas, útil para comparar frente a 4 bpw (22,11 dB de SQNR) y NVFP4.
- Evaluación de compromisos calidad/memoria en pipelines de razonamiento: con 10,41 GiB de pesos frente a 14,4 GiB a 4 bpw (28% menos), es adecuado para estudios de escalado de presupuesto de razonamiento, dado que a 3 bpw el modelo genera más tokens (18.707 de media frente a 15.026) y trunca más a 32k (74 frente a 29).
- Integración en servicios que ya usan vLLM con el plugin GLQ: la ruta de despliegue documentada es `pip install "glq>=0.8.8" vllm "transformers>=5.13.1,<5.15"` y `vllm serve ... --quantization glq`, por lo que encaja en infraestructura vLLM existente sin cambios de API.

## Benchmarks y rendimiento

Calidad en AIME 2026 (30 problemas, avg@8, presupuesto de razonamiento 32k, temp 1,0 / top_p 0,95 / top_k 64, vLLM 0.27.1, RTX PRO 6000 Blackwell):

| Precisión | Pesos cargados | AIME 2026 (avg@8) | Fuente |
|---|---|---|---|
| bf16 | 48,5 GiB | 88,3% | Cifra publicada por Google (arnés distinto, no emparejado) |
| NVFP4 (`nvidia/Gemma-4-26B-A4B-NVFP4`) | 18,2 GiB | 86,25% | Medido |
| GLQ trellis 4 bpw | 14,4 GiB | 86,25% | Medido |
| GLQ 3 bpw (este build) | 10,4 GiB | 82,08% | Medido |

Desglose de las tres ramas medidas en el mismo GPU y con ajustes idénticos:

| Métrica | 3 bpw | 4 bpw | NVFP4 |
|---|---|---|---|
| avg@8 | 197/240 | 207/240 | 207/240 |
| pass@8 | 27/30 | 29/30 | 28/30 |
| Resueltos en las 8 muestras | 18/30 | 23/30 | 21/30 |
| Generación media (tokens) | 18.707 | 15.026 | 15.117 |
| Truncados a 32k | 74 | 29 | 24 |
| Sin respuesta | 16 | 5 | 10 |

El autor señala que la diferencia de −4,2 puntos frente a 4 bpw está dentro del margen de ruido (error estándar de la media de 5,4 puntos con 30 problemas), pero que el recuento de truncados (74 frente a 29) sí queda fuera del ruido: a 3 bpw el modelo razona más tiempo y agota el presupuesto de 32k con más frecuencia, por lo que la puntuación probablemente subestima el checkpoint. No se ha repetido la evaluación con presupuesto de 64k.

Rendimiento y huella (RTX PRO 6000 Blackwell, vLLM 0.27.1, `max_model_len 2048`, CUDA graphs completos capturados):

| Métrica | Valor |
|---|---|
| Pesos (línea de carga de vLLM) | 10,41 GiB |
| Tiempo de carga | 5,7 s |
| Capacidad de KV | 317.931 tokens |
| Decode, B=1 | 89,9 tok/s, TTFT 22 ms |
| Decode, B=32 | 1518 tok/s agregados, 47,4 tok/s por stream, TTFT 481 ms |

El autor advierte que las cifras de throughput no son comparables con las de la ficha de 4 bpw, que se generaron con `vllm bench sweep serve` y formas de petición distintas; no se ha hecho una remedición emparejada.

## Requisitos de hardware

- VRAM para pesos: 10,41 GiB cargados en vLLM (11,9 GB en disco). Añadir la caché KV, que en la medición alcanzó 317.931 tokens con `max_model_len 2048`.
- GPU recomendadas: el autor midió sobre una RTX PRO 6000 Blackwell (Blackwell). No se documentan pruebas en A100, H100 ni otras GPUs.
- GPU de consumo: con 10,41 GiB de pesos, el checkpoint no cabe en GPUs de 8 GB; cabría en GPUs de 12 GB o más solo con margen escaso para la caché KV, y no se han publicado mediciones que lo confirmen.
- Opciones de despliegue: vLLM con `glq>=0.8.8` y `transformers>=5.13.1,<5.15` (ruta soportada y medida). La ruta de Hugging Face transformers está rota para este checkpoint (y para todos los checkpoints GLQ de gemma-4 MoE): produce salida incoherente porque nada fuera del cuantizador de GLQ reensambla los tensores `Gemma4TextExperts` apilados.
- Nota de versión: fijar transformers por debajo de 5.15, ya que 5.15.0 movió gemma-4 a una configuración por capa y `config.head_dim` lanza una excepción que vLLM encuentra antes de cargar ningún peso.
- Latencia y throughput medidos: 89,9 tok/s y TTFT 22 ms con B=1; 1518 tok/s agregados y TTFT 481 ms con B=32, en una sola RTX PRO 6000 Blackwell.
- Otras opciones (llama.cpp, Ollama, TGI): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento AIME 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (GLQ trellis 3 bpw, 3INST) | 26B totales / 4B activos (base); 10,41 GiB de pesos cargados | No disponible | 82,08% avg@8 | Apache 2.0 | Hugging Face, vLLM con glq>=0.8.8 |
| `gemma-4-26B-A4B-it` trellis 4 bpw | 26B / 4B (base); 14,4 GiB de pesos | No disponible | 86,25% avg@8 | Apache 2.0 | Hugging Face |
| `nvidia/Gemma-4-26B-A4B-NVFP4` | 26B / 4B (base); 18,2 GiB de pesos | No disponible | 86,25% avg@8 | No disponible | Hugging Face |
| `gemma-4-26B-A4B-it` bf16 | 26B / 4B; 48,5 GiB de pesos | No disponible | 88,3% (publicado por Google) | Apache 2.0 | Hugging Face |
| `gemma-4-26B-A4B-it-GLQ-3bpw` (E8-shell) | 26B / 4B (base); ~14,98 GB en disco | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de cuantización del mismo modelo base, porque la información proporcionada no incluye datos de modelos de otros autores. La ventaja de este build es la huella (10,41 GiB frente a 14,4 GiB a 4 bpw y ~14,98 GB en la variante shell 3 bpw), a costa de un SQNR menor (16,38 dB frente a 22,11 dB) y de una calidad medida 4,2 puntos inferior en AIME 2026, diferencia que el autor considera dentro del ruido.

## Limitaciones y advertencias

- Ruta de Hugging Face transformers rota: produce salida incoherente para gemma-4 MoE bajo cualquier códec GLQ, incluidos los checkpoints publicados y validados en vLLM del mismo modelo base. El autor lo atribuye a que nada fuera del cuantizador de GLQ reensambla los tensores `Gemma4TextExperts` apilados. Usar vLLM.
- Incompatibilidad de versiones: transformers 5.15.0 rompe la carga en vLLM (`config.head_dim` lanza excepción); es obligatorio fijar `transformers>=5.13.1,<5.15`.
- Requisito de un solo hilo de expertos: `GLQ_QUANT_EXPERT_WORKERS=1` es obligatorio a 3 bpw durante la cuantización; el pool de 8 hilos por defecto provoca un assert en el dispositivo por la carrera entre el pool y la captura de CUDA graphs. El arreglo pendiente es `capture_error_mode="thread_local"`.
- Truncamiento en razonamiento largo: a 3 bpw el modelo genera de media 18.707 tokens frente a 15.026 a 4 bpw y trunca 74 veces a 32k frente a 29, con 16 respuestas vacías frente a 5. La puntuación de 82,08% probablemente subestima el checkpoint; no se ha repetido la evaluación a 64k.
- Menor fidelidad de pesos: SQNR medio de 16,38 dB frente a 22,11 dB a 4 bpw, esperable al tener una cuarta parte menos de bits.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación ni de sesgos en la información proporcionada.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar el comportamiento multilingüe de esta cuantización.
- Licencia: Apache 2.0 heredada del modelo base; no se documentan restricciones adicionales por parte del autor de la cuantización, pero conviene revisar los términos del modelo base de Google.
- Repositorio de terceros: el checkpoint lo publica el usuario `xv0y5ncu` (274 descargas, 0 likes en el momento de la consulta) y no Google; la reproducibilidad y el mantenimiento dependen de ese autor y de la herramienta GLQ.
- Fecha de creación del repositorio: 22 de agosto de 2026; última actualización: 20 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta GLQ (GitHub): https://github.com/cnygaard/glq
- Variante NVFP4 citada: `nvidia/Gemma-4-26B-A4B-NVFP4` (referenciada en la model card; no se proporciona URL directa)
