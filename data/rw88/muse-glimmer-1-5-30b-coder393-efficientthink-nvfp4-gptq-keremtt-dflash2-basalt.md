# rw88/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-NVFP4-GPTQ-KeremTT-DFlash2-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink-NVFP4-GPTQ-KeremTT-DFlash2-Basalt es un paquete de inferencia (.basalt) publicado por rw88 el 23 de diciembre de 2026 que empaqueta el modelo multimodal base nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink cuantizado a NVFP4 con GPTQ, junto con encoder de visión, tokenizador y un asistente de decodificación especulativa DFlash 2 integrado. El paquete ocupa 17,98 GiB y está pensado para GPUs NVIDIA Blackwell.

El modelo original es un modelo de 30B orientado a código con modo de razonamiento eficiente (etiquetas think). Esta versión concreta re-cuantiza el checkpoint upstream usando el corpus de calibración KeremTT/FABLE-5.2-MAX-DATABASE, sin fine-tuning adicional ni fusión de adaptadores. Es relevante porque, en las pruebas del autor sobre una RTX 5090 de 32 GB, reduce los tokens de razonamiento un 7,96 % con exactitud equivalente en HumanEval+ (153/164) y mejora ligeramente HumanEval (161/164 frente a 159/164).

El formato .basalt requiere el runtime Basalt 0.11.0: no es una carga directa en Transformers, vLLM ni llama.cpp. El contexto máximo configurado en el ejemplo de servicio es de 32K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 30B (por nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de referencia; techo configurable de 1.048.576 tokens en la evaluación |
| Tipos de cuantización | NVFP4 + GPTQ (KV cache NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (.basalt, 17,98 GiB) |

Otros datos disponibles:

| Parámetro | Valor |
|---|---|
| Pipeline | image-text-to-text |
| Librería | basalt |
| Runtime requerido | Basalt 0.11.0 con soporte Muse |
| Tamaño del repo | 19,3 GB |
| DFlash 2 | Asistente de decodificación especulativa integrado, ventana 16 |
| Hardware validado | 1 x RTX 5090, 32 GB VRAM, límite de potencia 500 W |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (tipo de transformer, atención, etc.) en la model card. Los indicios disponibles son: es un modelo de aproximadamente 30B de parámetros, multimodal (entrada image-text-to-text), con modo de razonamiento configurable mediante etiquetas think y un mecanismo de "EfficientThink" que el nombre del checkpoint base sugiere orientado a reducir tokens de razonamiento. Esta versión lo transforma a NVFP4 con GPTQ para ejecución en Blackwell con decodificación especulativa DFlash 2.

Los datos de entrenamiento del modelo base no están disponibles. En cuanto a esta re-cuantización concreta, el autor declara que se usó el corpus de calibración KeremTT/FABLE-5.2-MAX-DATABASE y que no hubo fine-tuning ni fusión de adaptadores. El rendimiento comparativo indica que la cuantización y la calibración juntas reducen sustancialmente los tokens de razonamiento: 89.247 frente a 96.969 (-7,96 %), con un total de tokens de salida de 154.119 frente a 163.771 (-5,89 %), en un lote de 563 peticiones.

## Capacidades

- Generación de código: passes de 98,17 % en HumanEval pass@1 y 93,29 % en HumanEval+ pass@1 según la evaluación local del autor.
- Razonamiento matemático: 97,04 % en GSM8K (1.280/1.319).
- Tool calling / function calling: evaluación BFCL v3 Simple con 92,98 % de acierto (371/399). Se validó un chequeo local de argumentos JSON, no la puntuación oficial de BFCL.
- Flujos multi-turno con herramientas: completó 24 flujos de tickets simulados con secuencias exactas de herramientas y prioridades finales, incluyendo conflictos de versión.
- Entrada de imágenes: pipeline image-text-to-text. Una prueba de humo identificó correctamente un cuadrado azul a la izquierda y un círculo rojo a la derecha.
- Modo de razonamiento con esfuerzo configurable: el ejemplo usa `--reasoning-effort medium`.
- Decodificación especulativa integrada: DFlash 2 con 85,05 % de tokens aceptados en el lote de 563 peticiones.
- Idiomas: no disponible.

## Casos de uso

- Generación de código asistida en IDE o pipelines CI/CD: el modelo pasa 161/164 tareas HumanEval con decodificación greedy y ventana de 32K tokens, suficiente para ficheros y contexto de repositorio en una GPU de consumo Blackwell.
- Automatización de tool calling: con 371/399 en el chequeo local de BFCL v3 Simple, puede integrarse como backend de un servidor compatible OpenAI en local para agentes que emiten llamadas JSON.
- Resolución de tickets y flujos de trabajo con herramientas: la prueba de 24 flujos de tickets con secuencias exactas de llamadas respalda su uso en agentes de soporte técnico con conflictos de versión.
- Razonamiento matemático en local: 97,04 % en GSM8K permite tareas de resolución de problemas de aritmética y word problems sin enviar datos fuera del equipo.
- Análisis de capturas e imágenes con texto asociado: el encoder de visión permite clasificar y responder sobre imágenes junto a instrucciones de texto (probado en un caso básico).
- Servidores locales compatibles con OpenAI: el ejemplo de `basalt serve` expone `http://127.0.0.1:8080/v1`, por lo que puede sustituir a APIs remotas en flujos de seis clientes concurrentes.
- Inferencia de alto rendimiento en equipos con RTX 5090: 338,2 tokens/s de mediana en un solo request y 874,1 tokens/s agregados en el lote de evaluación.
- Evaluación comparativa de cuantizaciones: ser un paquete reproducible con checksum lo hace útil como referencia para medir el impacto de calibración GPTQ en NVFP4.

## Benchmarks y rendimiento

Resultados locales publicados por el autor (una sola ejecución por ítem, decodificación greedy, reasoning effort medium, KV NVFP4, ventana DFlash 2 de 16, hasta seis peticiones concurrentes):

| Carga de trabajo | Correctas | Precisión |
|---|---:|---:|
| HumanEval pass@1 | 161 / 164 | 98,17 % |
| HumanEval+ pass@1 | 153 / 164 | 93,29 % |
| BFCL v3 Simple (chequeo local de argumentos) | 371 / 399 | 92,98 % |
| GSM8K main test | 1.280 / 1.319 | 97,04 % |

Comparativa con el pack NVFP4 upstream de nerkyor (ambos en la misma RTX 5090, mismas 563 peticiones, seis clientes):

| Métrica | Upstream NVFP4 | KeremTT GPTQ | Cambio |
|---|---:|---:|---:|
| HumanEval | 159/164 | 161/164 | +1,22 pp |
| HumanEval+ | 153/164 | 153/164 | 0,00 pp |
| BFCL Simple, chequeo local | 373/399 | 371/399 | -0,50 pp |
| Tokens de razonamiento | 96.969 | 89.247 | -7,96 % |
| Tokens de salida totales con razonamiento | 163.771 | 154.119 | -5,89 % |
| Tiempo de pared del lote | 180,62 s | 176,32 s | -2,38 % |
| Throughput agregado de salida | 906,7 tok/s | 874,1 tok/s | -3,60 % |
| Mediana de tokens/s de decodificación Python | 196,25 | 199,40 | +1,61 % |
| Aceptación de borrador DFlash 2 | 84,94 % | 85,05 % | +0,11 pp |

Notas del autor: las diferencias de precisión no son concluyentes (tests exactos pareados bilaterales con p ≥ 0,625); no hubo ejecución upstream emparejada para GSM8K ni para la prueba de velocidad de petición única; el método de cuantización y los datos de calibración cambiaron a la vez, por lo que no se aísla el efecto del corpus.

Rendimiento en RTX 5090 (límite de potencia 500 W):

| Medición | Resultado |
|---|---:|
| Mediana de petición única, cinco prompts de código | 338,2 tokens/s |
| Rango de petición única | 293,3–397,4 tokens/s |
| VRAM pico del proceso Basalt | 20.494 MiB |
| Throughput agregado HumanEval + BFCL | 874,1 tokens/s |
| Tiempo de pared HumanEval + BFCL | 176,32 s |
| Tokens aceptados / ofrecidos DFlash 2 (563 peticiones) | 85,05 % |

## Requisitos de hardware

- VRAM mínima observada: 20.494 MiB de pico del proceso Basalt en la RTX 5090 con prompts de código; hay que sumar buffers de runtime y KV cache (la KV cache a NVFP4 está habilitada en el ejemplo).
- Tamaño del fichero: 17,98 GiB (repo de 19,3 GB).
- GPU objetivo: NVIDIA Blackwell con NVFP4; validado en una RTX 5090 de 32 GB. No hay datos de funcionamiento en GPUs no Blackwell.
- Caben en GPU de consumo: sí, en RTX 5090 de 32 GB. No hay datos para tarjetas de 24 GB o menos.
- Despliegue: exclusivamente Basalt 0.11.0 con soporte Muse (`basalt serve`). No carga directamente en Transformers, llama.cpp, vLLM ni TGI según el autor.
- Latencia y throughput: 338,2 tokens/s de mediana en petición única (incluye procesamiento de prompt y 512 tokens generados) y 874,1 tokens/s agregados con seis clientes.
- Configuración de ejemplo: un slot, contexto de 32K, `--kv nvfp4`, `--spec 16`, `--reasoning-effort medium`. La evaluación usó seis slots.

## Comparativa con modelos similares

La única alternativa comparable documentada es el propio checkpoint base y su versión NVFP4 upstream:

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (KeremTT GPTQ, DFlash2, Basalt) | 30B | 32K en ejemplo; techo 1M configurable | HumanEval+ 153/164; GSM8K 97,04 %; 338 tok/s petición única | Apache 2.0 | HF, requiere Basalt 0.11.0, 17,98 GiB |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink (NVFP4 Basalt upstream) | 30B | 32K aprox. | HumanEval+ 153/164; 96.969 tokens de razonamiento; 906,7 tok/s agregado | Apache 2.0 | HF, requiere Basalt |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink (peso base) | 30B | no disponible | no disponible | Apache 2.0 | HF |

No se dispone de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- El fichero solo es ejecutable con Basalt 0.11.0 y una GPU Blackwell con soporte NVFP4; no hay ruta de carga en Transformers ni llama.cpp.
- Los resultados de precisión provienen de una sola ejecución por ítem y las diferencias frente al upstream son estadísticamente inconcluyentes (p ≥ 0,625).
- No se probó la precisión en contexto largo ni seis contextos completos simultáneos; el techo de 1M tokens es solo de configuración.
- El chequeo BFCL es una validación local de una categoría, no la puntuación oficial de BFCL.
- No se publicaron resultados de sesgos, alucinación ni idiomas soportados.
- La evaluación de visión es una única prueba de humo con una imagen simple.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Basalt y sus condiciones deben revisarse por separado.
- No hay datos de latencia en entornos con menor VRAM ni con cuantizaciones alternativas.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin validación externa conocida.
- Los datos de entrenamiento del modelo base no están documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/rw88/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-NVFP4-GPTQ-KeremTT-DFlash2-Basalt
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Pack NVFP4 upstream: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink/tree/0965a6ea5f6d98673cfbf191c5e8195469030a9e/Basalt
- Runtime Basalt 0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Dataset de calibración: https://huggingface.co/datasets/KeremTT/FABLE-5.2-MAX-DATABASE
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
- BFCL v3 Simple: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard/tree/61fc0608cfd831fcfbbaa676ebdfef0ed963eeda
- GSM8K: https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
