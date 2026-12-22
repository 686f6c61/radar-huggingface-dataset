# williamliao/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-MTP-GGUF es una conversión comunitaria a formato GGUF del checkpoint `nvidia/Qwen4-35B-A3B-NVFP4`, una versión cuantizada en NVFP4 del modelo MoE Qwen4-35B-A3B. El autor, williamliao, preserva la precisión mixta nativa del checkpoint de NVIDIA en lugar de recuantizar su componente Engram (PLE) de FP8 a Q8_0, lo que permite ejecutar el modelo con llama.cpp manteniendo los pesos de expertos en NVFP4 y el embedding n-gram integrado en F8_E4M3.

El modelo resuelve un problema práctico de despliegue: ejecutar un MoE de 35.000 millones de parámetros totales con solo 3.000 millones activos en hardware de consumo (dos GPU de 16 GB en el entorno probado) mediante offload selectivo del Engram a memoria de sistema. La conversión incluye soporte para decodificación especulativa mediante MTP integrado y DFlash2 externo, con ganancias medidas de hasta 1,38x en throughput global.

Es relevante porque demuestra una ruta de despliegue local para modelos MoE de nueva generación con cuantización de precisión mixta (NVFP4 + FP8) y contexto declarado de 65.536 tokens, aunque la validación se limita a generación de texto y no se han reproducido evaluaciones de calidad del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con embedding n-gram integrado (PLE / Engram) |
| Parametros totales | 35B (según denominación del modelo) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de llama-server; máximo no validado) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), F8_E4M3 (Engram), F32 (escalas Engram), BF16/F32 (resto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 42,865 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. Incluye un componente de embedding n-gram por capa (denominado PLE o Engram) que el checkpoint de NVIDIA almacena en FP8 (F8_E4M3) con escala F32 separada. Los pesos de expertos enrutados están cuantizados en NVFP4 mediante NVIDIA Model Optimizer. Esta conversión GGUF es un cambio de formato, no un fine-tune ni una cuantización independiente del modelo BF16 original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp en modo `--outtype auto`, repackeando los expertos NVFP4 y manteniendo el Engram en F8_E4M3 sin recuantizar a Q8_0. El runtime probado fue llama.cpp b13604 con CUDA 13.5.

## Capacidades

- Generación de texto en dominios diversos: código Python y C++, explicación de conceptos, resumen, QA factual, traducción, escritura creativa, matemáticas paso a paso, generación de JSON y razonamiento largo (tareas evaluadas en el benchmark local del autor).
- Decodificación especulativa mediante MTP integrado (longitud máxima de borrador 2) y DFlash2 externo (longitud máxima 4), con requisito de modelo borrador adicional.
- Modo de razonamiento configurable (`--reasoning off` en el ejemplo de servidor).
- Capacidad de visión: el autor indica que no fue validada en esta conversión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modelo ejecuta tareas de razonamiento largo.
- Capacidades multilingües: no disponibles; la tarea de traducción se evaluó localmente pero no se especifican pares de idiomas.

## Casos de uso

- Generación de código en local: el modelo alcanza 130,6 tok/s en Python y 135,3 tok/s en C++ con DFlash2 max 4 en el entorno probado (RTX 5070 Ti + RTX 5060 Ti, 16 GB cada una), lo que lo hace viable para autocompletado y revisión de código en estaciones de trabajo con dos GPU de gama media.
- Asistente de programación con contexto largo: la ventana configurada de 65.536 tokens con caché KV en q8_0 permite mantener repositorios o archivos extensos en contexto para tareas de revisión y refactorización.
- Razonamiento matemático paso a paso: el modelo genera 124,2 tok/s en tareas de matemáticas con DFlash2 y 106,4 tok/s con MTP, adecuado para asistencia interactiva en resolución de problemas.
- Resumen y extracción de información: 112,7 tok/s en resumen con MTP max 2, útil para pipelines de procesamiento de documentos en local sin enviar datos a la nube.
- Generación estructurada (JSON): 105,9 tok/s con DFlash2 y 102,0 tok/s con MTP en tareas JSON, apto para integración en pipelines que requieran salidas parseables.
- Despliegue en hardware de consumo con offload: el Engram (aproximadamente 19,07 GiB) se asigna a RAM del sistema (`-ot "per_layer_token_embd=CPU"`) mientras el resto se reparte entre GPU, permitiendo ejecutar el modelo con 64 GB de DDR5 y dos GPU de 16 GB.
- Traducción automática local: aunque el rendimiento con DFlash2 baja a 55,9 tok/s en traducción, el modelo mantiene 85,6 tok/s con MTP, suficiente para traducción interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que las puntuaciones del checkpoint fuente no deben interpretarse como resultados GGUF reproducidos de forma independiente.

Rendimiento local medido por el autor (carga de 13 peticiones con `mtp-bench.py`, Ryzen 7 9700X, RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB, 64 GB DDR5):

| Modo | Tokens de salida | Tokens borrador | Aceptados | Aceptación | Tiempo total | tok/s global | Relativo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sin borrador | 2398 | 0 | 0 | — | 35,67 s | 67,23 | 1,00x |
| DFlash2 max 4 | 1964 | 2889 | 1222 | 42,30% | 21,18 s | 92,73 | 1,38x |
| MTP max 2 | 2382 | 1964 | 1377 | 70,11% | 27,52 s | 86,56 | 1,29x |

Velocidad por tarea (tok/s):

| Tarea | Sin borrador | DFlash2 max 4 | MTP max 2 |
|---|---:|---:|---:|
| Python | 70,9 | 130,6 | 95,4 |
| C++ | 72,4 | 135,3 | 90,6 |
| Explicación de conceptos | 71,2 | 82,8 | 88,3 |
| Resumen | 71,6 | 91,7 | 112,7 |
| QA factual | 72,2 | 88,8 | 95,7 |
| Traducción | 72,4 | 55,9 | 85,6 |
| Escritura creativa | 71,2 | 59,4 | 84,0 |
| Matemáticas paso a paso | 72,1 | 124,2 | 106,4 |
| JSON | 71,8 | 105,9 | 102,0 |
| Razonamiento largo | 71,1 | 101,2 | 94,9 |
| Patrones repetidos | 71,4 | 174,4 | 114,3 |
| Autocompletado de código | 72,1 | 147,4 | 100,6 |
| Revisión de código larga | 70,8 | 81,0 | 97,7 |

El autor advierte que el throughput global se calcula como tokens de salida divididos por tiempo total, no como velocidad pura de decodificación, y que las longitudes de salida difieren entre ejecuciones (especialmente en traducción y escritura creativa con DFlash2), por lo que son resultados indicativos y no una comparación controlada de velocidad o calidad.

## Requisitos de hardware

- Tamaño del archivo GGUF: 42,865 GiB. El Engram integrado ocupa aproximadamente 19,07 GiB en F8_E4M3.
- VRAM estimada: el entorno probado usa dos GPU de 16 GB (32 GB totales de VRAM) con el Engram (unos 19,07 GiB) en RAM del sistema y el resto de pesos repartidos entre GPU (`--split-mode layer --tensor-split 1,1`). No se especifica la VRAM exacta ocupada por GPU.
- GPU recomendadas: no hay recomendaciones oficiales; el autor probó RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB. No se dispone de datos para A100, H100 u otras GPU de datacenter.
- Cabe en consumer GPU: sí, con dos GPU de 16 GB y 64 GB de RAM DDR5, mediante offload del Engram a CPU. No se ha validado en una única GPU de consumo.
- Opciones de despliegue: llama.cpp (runtime probado, b13604 con CUDA 13.5), mediante `llama-server.exe` con mmap, lazy mode, offload de capas (`-ngl 99`), caché KV en q8_0 y flash attention. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 67,23 tok/s global sin decodificación especulativa, 92,73 tok/s con DFlash2 max 4 y 86,56 tok/s con MTP max 2 en el entorno probado.
- Nota sobre Engram externo: el autor observó que añadir un Engram externo Unsloth IQ4_NL mediante `--ple` redujo la aceptación de DFlash2 al 19,9% y el throughput a 65,64 tok/s frente al 42,3% y 92,73 tok/s sin ese argumento; recomienda usar el Engram integrado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MTP-GGUF (esta conversión) | 35B totales / 3B activos | 65.536 configurados, máximo no validado | 67-93 tok/s global en el entorno probado; sin benchmarks de calidad reproducidos | Apache 2.0 | GGUF en Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible en la información | Evaluaciones del checkpoint fuente citadas por el autor, no reproducidas | Apache 2.0 | Checkpoint NVFP4 en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la información | no disponible | no disponible en la información | Modelo original en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha validado la generación de texto; la visión y el contexto máximo soportado no fueron verificados por esta conversión.
- No se ha realizado una comparación controlada de velocidad, KLD o perplejidad entre el Engram F8_E4M3 y Q8_0.
- Las puntuaciones de evaluación del checkpoint fuente no deben interpretarse como resultados GGUF reproducidos de forma independiente.
- La compatibilidad del runtime depende del soporte para Qwen4, NVFP4 nativo y tensores F8_E4M3; versiones antiguas de llama.cpp no funcionarán.
- Es una conversión comunitaria no oficial: no es un lanzamiento de NVIDIA ni de Unsloth.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 según el modelo fuente de NVIDIA, lo que permite uso comercial con las obligaciones de atribución de la licencia.
- El commit exacto del conversor no se registró, lo que dificulta la reproducibilidad exacta de la conversión.
- Los resultados de rendimiento son observaciones locales del autor en un hardware concreto y no benchmarks oficiales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/williamliao/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
