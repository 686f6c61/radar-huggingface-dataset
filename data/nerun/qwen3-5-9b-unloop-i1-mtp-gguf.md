# nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF

## Resumen

Qwen3.5-9B-Unloop es un modelo de lenguaje de la familia Qwen 3.5, en su variante de 9B parametros, fine-tuneado por occ-ai para eliminar el problema de los bucles degenerados (repeticion infinita) que afecta a la version base. Esta ficha cubre las cuantizaciones GGUF publicadas por el usuario nerun, que incorporan la matriz de importancia (imatrix) para mejorar la calidad por bit y anaden el bloque MTP (Multi-Token Prediction) embebido, lo que habilita decodificacion especulativa nativa en llama.cpp.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, con un rango de cuantizaciones que va desde IQ1_S (2,9 GiB) hasta BF16 (16,9 GiB), ademas de un proyector de vision (mmproj) separado que anade capacidades multimodales. La model card destaca que Unloop practicamente no genera bucles: un 0,5% de cortes en el benchmark 3L2Mark frente al 45,2% del Qwen 3.5 9B original, lo que lo convierte en una opcion atractiva para pipelines de agente y generacion de codigo donde la estabilidad de la respuesta es critica.

La relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutar un modelo de 9B con vision y decodificacion especulativa en hardware de consumo; por otro, la correccion del comportamiento de bucle, un fallo especialmente problematico en tareas de razonamiento multi-paso y tool calling. El autor advierte, no obstante, que para tareas de codigo puro existen opciones mas fuertes en esta clase de tamano, como NVIDIA Nemotron 3.5 Bolt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), con bloque MTP embebido para decodificacion especulativa |
| Parametros totales | 9B (nominal, segun nombre del modelo); el dato de safetensors del repo (456.010.480) corresponde a un componente parcial, no al modelo completo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 0` y `-fitc 32768`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 (i1/imatrix salvo Q8_0 y BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj en Q8_0 y BF16; head MTP en Q8_0 |
| Tamano del repo | 149,9 GB |
| Fecha de creacion | 2026-12-07 |
| Fecha de actualizacion | 2026-12-10 |
| Descargas | 14.408 |

## Arquitectura y entrenamiento

El modelo base es occ-ai/Qwen3.5-9B-Unloop, un fine-tune de la familia Qwen 3.5 orientado a corregir el comportamiento de bucle degenerado. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO; unicamente indica el objetivo del ajuste (eliminar repeticiones) y los resultados observados en el benchmark propio del autor. La arquitectura subyacente es un transformer de la familia Qwen 3.5 con capacidad de vision, dado que se distribuye un proyector mmproj separado.

La innovacion tecnica principal de esta publicacion es la integracion de un bloque MTP (Multi-Token Prediction) embebido en los propios archivos GGUF, lo que permite usar decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp sin necesidad de descargar un modelo draft separado. Las cuantizaciones se generaron con `llama-imatrix` sobre una copia BF16 del modelo, usando el dataset de calibracion `calibration_datav3` de bartowski1182, y se cuantizaron con `llama-quantize --imatrix`. Los archivos Q8_0 y BF16 no son imatrix (Q8_0 ignora la matriz de importancia por diseno). Ademas, se sustituyo la plantilla de chat por la version de froggeric/Qwen-Fixed-Chat-Templates (v22.5), embebida en los metadatos del GGUF, sin tocar los tensores.

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte de modo thinking (etiquetas think) segun los tags del modelo.
- Generacion de codigo en multiples lenguajes, con buen desempeno relativo en el benchmark 3L2Mark (salvo Python y SQL, donde pierde frente a PentaCoder).
- Capacidades de agente y razonamiento multi-paso, favorecidas por la ausencia practicamente total de bucles degenerados.
- Tool calling / function calling: los tags incluyen `agentic`, lo que sugiere soporte, aunque la model card no detalla el formato exacto.
- Vision: mediante el proyector mmproj separado (Q8_0 o BF16), cargado con `--mmproj`.
- Decodificacion especulativa nativa via bloque MTP embebido (`--spec-type draft-mtp`).
- Capacidades multilingues: no detalladas en la informacion disponible.
- Plantilla de chat corregida (froggeric v22.5) embebida en metadatos, sin necesidad de pasar `--chat-template-file`.

## Casos de uso

- Agentes autonomos multi-paso: la tasa de bucles del 0,5% (frente al 45,2% del Qwen 3.5 9B original) lo hace adecuado para bucles de agente donde una respuesta degenerada rompe el pipeline. Se desplegaria con llama-server y tool calling.
- Generacion de codigo en produccion con validacion: util en pipelines de CI/CD para generar parches o tests, aunque el autor recomienda Nemotron 3.5 Bolt para codigo puro; Unloop destaca en estabilidad y en consumo de tokens (7% menos que PentaCoder de media).
- Asistente conversacional de atencion al cliente: conversaciones multi-turno con plantilla de chat corregida y contexto configurable (el ejemplo de uso fija `-fitc 32768`), ejecutable en GPU de consumo con cuantizaciones Q4_K_M (~5,9 GB).
- Procesamiento de documentos con vision: carga del mmproj Q8_0 (624 MB) junto a cualquier cuantizacion para tareas de OCR, descripcion de imagenes o extraccion de datos de capturas, todo en un unico servidor llama.cpp.
- Inferencia en hardware limitado: las cuantizaciones IQ2 e IQ3 (3,1-4,7 GB) permiten ejecutar el modelo en GPUs de 6-8 GB o en CPU con RAM modesta, manteniendo el bloque MTP para acelerar la generacion.
- Razonamiento con modo thinking en entornos locales: para analisis, resumen y respuesta a preguntas que requieren cadena de pensamiento, con la ventaja de la decodificacion especulativa MTP para reducir latencia.
- Despliegue edge o embebido: el formato GGUF y el rango de cuantizaciones permiten integrarlo en llama.cpp sobre dispositivos con poca VRAM, manteniendo vision opcional.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark 3L2Mark del propio autor (nerun). El margen de error es de 4 puntos, por lo que diferencias menores no son significativas.

| Metrica | Unloop | PentaCoder | Qwen 3.5 9B original |
|---|---|---|---|
| Cortes totales (de 210) | 0,5% (1: 1 por longitud, 0 por bucle) | 14,8% (31: 3 por longitud, 28 por bucle) | 45,2% |
| Consumo de tokens (media) | 7% menos que PentaCoder | referencia | no disponible |
| Python | pierde (4,2) | gana | no disponible |
| SQL | pierde (1,4) | gana | no disponible |
| Resto de categorias | gana | pierde | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contexto): desde ~3,1 GB (IQ1_S) hasta ~18,2 GB (BF16); Q4_K_M ~5,9 GB; Q8_0 ~9,8 GB.
- Proyector de vision adicional: 624 MB (Q8_0) o 922 MB (BF16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 para BF16 o despliegues concurrentes.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2/IQ3; 12-16 GB para Q5/Q6 con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF), y cualquier frontend compatible con GGUF; requiere llama.cpp b12343 o superior (v1.0.0 = b12359, v1.1.1 = b12977).
- Parametros de inferencia recomendados por el autor: `-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1 -ctk q8_0 -ctv q8_0 --temp 0.6 --top-k 20 --min-p 0.0 --spec-type draft-mtp --spec-draft-n-max 2`.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia reducir la latencia frente a generacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (3L2Mark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Unloop (esta ficha) | 9B | no disponible | 0,5% cortes; gana a PentaCoder salvo Python/SQL | no disponible | GGUF en HF |
| PentaCoder (Qwen 3.5 9B) | 9B | no disponible | 14,8% cortes; mejor en Python y SQL | no disponible | HF |
| Qwen 3.5 9B original | 9B | no disponible | 45,2% cortes | no disponible | HF |
| NVIDIA Nemotron 3.5 Bolt (E4B) | ~4B (E4B) | no disponible | mejor coder de la clase segun el autor | no disponible | GGUF (unsloth) |

## Limitaciones y advertencias

- No es el mejor modelo de codigo en su clase: el propio autor recomienda Nemotron 3.5 Bolt para tareas de programacion, y Unloop pierde frente a PentaCoder en Python y SQL.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial; hay que consultar el modelo base occ-ai/Qwen3.5-9B-Unloop y la licencia original de Qwen 3.5.
- Requiere llama.cpp b12343 o superior; versiones anteriores fallan al cargar con error de tensor faltante (`blk.0.ssm_beta.weight`).
- Los archivos Q8_0 y BF16 no incorporan imatrix, por lo que su calidad relativa por bit es la estandar.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 9B, es propenso a errores factuales en dominios especializados.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y chino (idiomas habituales de la familia Qwen) no esta verificado.
- La plantilla de chat ha sido sustituida por una de terceros (froggeric v22.5); conviene validar el formato en produccion.
- El benchmark 3L2Mark es propiedad del autor de la cuantizacion, con margen de error de 4 puntos; los resultados deben tomarse con cautela.
- El dato de parametros totales en safetensors (456.010.480) no coincide con el nombre del modelo (9B) y probablemente corresponde a un componente parcial; no usarlo como referencia del tamano real.

## Enlaces

- Hugging Face: https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF
- Modelo base: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Leaderboard 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- Plantilla de chat: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Script de cuantizacion: https://github.com/nerun/imatrix-gguf-quantizer
- Dataset de calibracion: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- NVIDIA Nemotron 3.5 Bolt (comparativa): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
