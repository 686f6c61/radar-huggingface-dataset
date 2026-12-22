# tbhmohit/disc-igsm

## Resumen

DiSC on iGSM es un conjunto de modelos de investigación publicados por Mohit Joshi y colaboradores (Soumyadeep Nag, Vasu Sharma, Amit Sheth) en el artículo "Plans, Not Positions: Discrete Step Codes as Compact, Editable Text Latents" (arXiv:2612.34680). El modelo implementa un enfoque de latentes de texto discretos: codifica una respuesta completa como un código de idea general (gist code) y cada paso de la derivación como un código de traza discreto, y después un decodificador escribe todos los pasos en paralelo a partir de esos códigos.

El repositorio contiene múltiples checkpoints (codificadores, decodificadores, planificadores, controles y líneas base como GPT, difusión enmascarada, VAE y NCM) entrenados desde cero sobre 2.936.127 filas de tareas sintéticas o de dominio estrecho, principalmente derivaciones de matemáticas de nivel escolar (dataset iGSM). Los modelos son pequeños (entre 12 y 89 millones de parámetros) y están pensados para investigación sobre representaciones latentes, no para uso productivo general.

La relevancia actual radica en su propuesta arquitectónica: sustituir la generación autoregresiva token a token por códigos discretos por paso que permiten decodificación paralela y edición estructurada de las derivaciones, con un enfoque de cuantización FSQ (Finite Scalar Quantization) y modelos de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador con latentes de texto discretos (gist code + trace codes por paso), cuantización FSQ; incluye líneas base GPT, difusión enmascarada y VAE |
| Parametros totales | Variable por checkpoint: 12,5M a 88,9M (modelo principal autoencoder: 45,2M; gist encoder: 26,5M; planificadores: 12,5M-17,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en precisión simple (single precision); no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (un `model.safetensors` y `config.json` por carpeta; `tokenizer.json` compartido) |

## Arquitectura y entrenamiento

DiSC (Discrete Step Codes) separa el problema en tres etapas. La etapa 0 entrena un codificador de gist y un codificador de prompt (26,5M de parámetros, 30.000 actualizaciones), congelados en todos los modelos posteriores. La etapa 1 entrena el autoencoder principal (45,2M de parámetros): un codificador de traza y un decodificador que escribe cada paso en paralelo a partir de los códigos discretos. Existen dos variantes: `local` (cada paso lee su propio código de traza) y `shared` (cada paso lee todos los códigos de traza). La etapa 2 entrena planificadores que generan los códigos desde el prompt: gist (17,2M) y traza (12,5M).

El entrenamiento se realizó desde cero sobre 2.936.127 filas de conjuntos de datos sintéticos o de dominio estrecho: `RLAIF/iGSM-1M-retry0.0` y `tbhmohit/igsm-2m-extra`. La cuantización de los latentes emplea FSQ (Finite Scalar Quantization). El repositorio incluye además controles experimentales (prompt_blind, step_regions, position_chunks, random_segments, told_boundaries, overlapping_chunks) y líneas base comparativas: GPT (48,3M), difusión enmascarada al estilo LLaDA (48,3M), decodificador sin códigos en versión enmascarada (29,3M) y autoregresiva (29,3M), tokenizador y generador NCM (16,6M y 88,9M) y cuatro variantes VAE al estilo Cola-DLM (47,2M-47,7M). No se documenta uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto restringida a derivaciones de matemáticas de nivel escolar (iGSM); el propio autor advierte que los modelos "no escriben nada útil fuera de esa tarea".
- Codificación y decodificación de respuestas en latentes discretos: gist code para toda la respuesta y trace codes por paso.
- Decodificación paralela de todos los pasos a partir de los códigos (frente a generación secuencial token a token).
- Edición estructurada de derivaciones mediante manipulación de los códigos discretos.
- Planificación desde el prompt: generación de gist code y trace codes sin respuesta de referencia.
- Capacidades multilingües: solo inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: limitado al dominio de derivaciones matemáticas; no hay soporte general de agentes.
- Capacidades especiales: cuantización FSQ de latentes, modelos de concepto, variantes de autoencoder local y compartido.

## Casos de uso

- Investigación sobre representaciones latentes de texto: el modelo permite estudiar cómo se comprime una derivación matemática en códigos discretos y cómo se reconstruye, comparando gist code solo frente a gist + N slots de traza.
- Experimentos de decodificación paralela: útil para evaluar si la generación paralela por pasos supera a la autoregresiva en tareas estructuradas, con líneas base GPT y difusión enmascarada incluidas en el repositorio.
- Edición de derivaciones: los códigos discretos permiten modificar pasos concretos de una solución sin regenerar toda la secuencia, un caso de uso relevante para sistemas de tutoría matemática.
- Análisis de compresión de información: el artículo reporta bits codificados con entropía (323 bits para gist solo, 854 bits para gist + 4 slots), lo que permite estudiar límites de compresión de razonamiento.
- Reproducción de experimentos académicos: el repositorio incluye todos los checkpoints del artículo (controles, líneas base, planificadores y VAE) con seeds 0 y 1, lo que facilita la replicación.
- Evaluación de arquitecturas alternativas: los controles (prompt_blind, step_regions, position_chunks, etc.) sirven para aislar el efecto de cada componente del diseño en estudios comparativos.
- No es adecuado para atención al cliente, generación de código en producción ni despliegues generales: el autor indica explícitamente que los modelos no producen texto útil fuera de su tarea sintética.

## Benchmarks y rendimiento

Precisión de solución de respuestas decodificadas a partir de la codificación de la referencia, 384 filas de desarrollo, seed 0:

| Códigos | Bits codificados con entropía | Puntuación |
|---|---:|---:|
| Gist code solo | 323 | 45,8 |
| Gist + 1 slot | 475 | 47,7 |
| Gist + 2 slots | 609 | 55,2 |
| Gist + 4 slots | 854 | 73,2 |
| Gist + 8 slots | 1.279 | 72,9 |

Desde el prompt solo, el sistema obtiene 39,1 y 39,1 en sus dos seeds con 28 llamadas secuenciales. El autor señala que, desde el prompt, los modelos están por detrás de modelos autoregresivos del mismo tamaño. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos individuales van de 12,5M a 88,9M de parámetros en precisión simple; el checkpoint principal (45,2M) ocupa aproximadamente 180 MB en FP32, y el mayor (88,9M) unos 356 MB. El repositorio completo ocupa 5,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para un checkpoint individual; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de un solo checkpoint.
- Opciones de despliegue: la librería propia `disc` instalada desde `git+https://github.com/mhtjsh/plans-not-positions`, con PyTorch y `autocast`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El propio repositorio incluye líneas base comparables entrenadas sobre la misma tarea:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiSC autoencoder (principal) | 45,2M | No disponible | 73,2 (gist + 4 slots, referencia codificada) | MIT | Hugging Face |
| GPT (línea base) | 48,3M | No disponible | No disponible en la ficha | MIT | Incluido en el repo |
| Difusión enmascarada (estilo LLaDA) | 48,3M | No disponible | No disponible en la ficha | MIT | Incluido en el repo |
| Decodificador sin códigos (enmascarado / autoregresivo) | 29,3M | No disponible | No disponible en la ficha | MIT | Incluido en el repo |
| NCM (tokenizador + generador) | 16,6M + 88,9M | No disponible | No disponible en la ficha | MIT | Incluido en el repo |
| VAE al estilo Cola-DLM | 47,2M-47,7M | No disponible | No disponible en la ficha | MIT | Incluido en el repo |

No se dispone de resultados numéricos de las líneas base en la información proporcionada, por lo que la comparación de rendimiento se limita a los datos de DiSC.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: los modelos están entrenados sobre una única tarea sintética (derivaciones iGSM) y, según el autor, no escriben nada útil fuera de ella.
- Rendimiento inferior a modelos autoregresivos del mismo tamaño cuando se genera desde el prompt (39,1 frente a las puntuaciones superiores del artículo con referencia codificada).
- Sesgos conocidos: no disponibles; al ser modelos sintéticos de investigación, no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible; el alcance limitado reduce su aplicabilidad general.
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no documentada.
- Restricciones de licencia: licencia MIT para los pesos y el código; los datos de entrenamiento mantienen sus propios términos. Las carpetas NCM contienen entrenamiento sobre código MIT de NCM.
- Caveat para producción: son modelos de investigación de 12 a 89 millones de parámetros, sin soporte de despliegue estándar (vLLM, llama.cpp, Ollama), pensados para reproducir experimentos del artículo, no para uso comercial en producción.
- El repositorio incluye múltiples checkpoints con seeds distintas; es necesario seleccionar la variante correcta (`local` frente a `shared`, seed 0 o 1) según el experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tbhmohit/disc-igsm
- Artículo (arXiv): https://arxiv.org/abs/2612.34680
- Página del proyecto: https://mhtjsh.github.io/plans-not-positions/
- Código: https://github.com/mhtjsh/plans-not-positions
- Todos los modelos del autor: https://huggingface.co/tbhmohit
- Dataset RLAIF/iGSM-1M-retry0.0: https://huggingface.co/datasets/RLAIF/iGSM-1M-retry0.0
- Dataset tbhmohit/igsm-2m-extra: https://huggingface.co/datasets/tbhmohit/igsm-2m-extra
- Código de NCM (HazyResearch): https://github.com/HazyResearch/ncm
