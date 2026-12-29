# yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw es una cuantización EXL3 (ExLlamaV3) de 1,93 bits por peso del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario yash456k el 26 de diciembre de 2026. Se trata de un checkpoint de pesos en formato safetensors empaquetado para la librería exllamav3, con metadatos del Hub que declaran 5.204.654.464 parámetros y un repositorio de 10,4 GB, lo que refleja el proceso de cuantización de un modelo de 30.000 millones de parámetros nominales.

El objetivo declarado de esta variante es ejecutar el modelo base en una GPU de consumo de 8 GB de VRAM, concretamente una RTX 4060 Laptop, mediante una combinación de cuantización agresiva (1,93 bpw con el método SC-QAD), una cabeza de salida aproximada, búsqueda de sufijos y un modelo asistente auxiliar de 439 MiB (DFlash-2) para decodificación especulativa. El autor documenta dos configuraciones: 16K de contexto con el asistente cargado y 96K con propuestas de sufijo calculadas en CPU y el asistente descargado.

La relevancia de esta ficha es doble: por un lado, ilustra hasta dónde se puede comprimir un modelo de 30B para caber en 8 GB; por otro, el repositorio incluye resultados de evaluación reproducibles (HumanEval+ sobre 164 tareas) y mediciones de rendimiento en hardware de portátil, lo que permite evaluar el compromiso entre precisión y compresión. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint es una cuantización EXL3 del modelo base; la arquitectura del base no se detalla en la información disponible) |
| Parámetros totales | 5.204.654.464 (metadatos del Hub para el checkpoint cuantizado; el modelo base se denomina 30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16K y 96K según la configuración del runner documentada |
| Tipos de cuantización | EXL3 (ExLlamaV3), 1,93 bits por peso, método SC-QAD; la configuración de 96K usa Q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (datos, tokens, fases de RLHF o DPO). Lo que sí documenta el autor es la técnica de compresión aplicada: cuantización EXL3 de ExLlamaV3 a 1,93 bpw con el esquema SC-QAD, orientada a reducir el peso del modelo hasta unos 10,4 GB en disco y permitir su carga en una GPU de 8 GB.

El despliegue documentado incorpora varias optimizaciones técnicas: una cabeza de salida aproximada con cribado (screened head) que valida el primer paso finito y compara los primeros 16 IDs greedy con el generador estándar; búsqueda de sufijos (suffix lookup) para acelerar la generación; y decodificación especulativa con un asistente auxiliar DFlash-2 de 439 MiB. En la configuración de 96K, las propuestas de sufijo se calculan en CPU y el asistente se descarga para liberar memoria. El autor advierte de que la integración con TabbyAPI no está verificada ni en Windows ni en Linux.

## Capacidades

- Generación de texto y finalización de código: el autor evalúa 164 tareas de programación (HumanEval y HumanEval+ estricto) con una continuación greedy por problema.
- Razonamiento con presupuesto de tokens: el autor menciona un presupuesto de razonamiento configurable (1.024 tokens en el servidor, esfuerzo bajo en el portátil).
- Tool calling y flujo agéntico: el repositorio se etiqueta como "tool-calling" y "agentic" y documenta una transcripción sintética de herramienta como caso de prueba.
- Edición de ficheros y reescritura de datos: se miden escenarios de edición de un fichero Python y reescritura de JSONL.
- Contexto largo: se documenta recuperación (retrieval) con 92.639 tokens de prompt en la configuración de 96K.
- Generación de prosa creativa: incluida en el conjunto de pruebas de humo, con divergencia respecto al generador estándar y recuperación mediante fallback y recuperación neuronal.
- Idiomas y multimodalidad: no disponible.

## Casos de uso

- Autocompletado y generación de código en portátil con GPU de 8 GB: el checkpoint permite ejecutar un modelo nominal de 30B en una RTX 4060 Laptop, con hasta 93,71 tok/s de decodificación y 51,36 tok/s de petición completa en tareas de edición de ficheros Python.
- Agentes de tool calling en entornos locales: las etiquetas del repositorio y las pruebas de transcripción sintética de herramienta indican que el modelo está pensado para flujos con llamadas a herramientas; la decodificación especulativa con asistente reduce la latencia percibida.
- Edición automatizada de ficheros de código en pipelines de desarrollo: las mediciones de edición de Python y reescritura de JSONL muestran un caso de uso directo para reescritura de datos estructurados con velocidades de decodificación de 58,24 y 92,46 tok/s en la configuración de 96K.
- Recuperación sobre documentos extensos (RAG): la configuración de 96K con propuestas de sufijo en CPU alcanzó 8/8 en recuperación con 92.639 tokens de prompt, apta para responder sobre corpus que no caben en ventanas de 16K.
- Evaluación reproducibilidad de cuantizaciones: el repositorio incluye código, revisiones fijadas y resultados de gradación (HumanEval+ estricto 151/164 en el portátil y 152/164 en el archivo original del servidor), útil para investigadores que comparan esquemas de cuantización.
- Benchmarking de decodificación especulativa: el autor documenta la tasa de aceptación de propuestas (39.685 de 89.265 en 5.951 rondas) y los modos de ejecución, lo que sirve de banco de pruebas para evaluar técnicas de especulación en hardware limitado.
- Inferencia de bajo presupuesto de memoria en entornos de desarrollo sin GPU de datacenter: el pico de memoria NVML documentado fue de 7.445,33 MiB en 16K y 7.200,62 MiB en 96K, con un peso en disco de 10,4 GB.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor y corresponden a una ejecución greedy por problema, con esfuerzo de razonamiento bajo, límite de 4.096 tokens y el conjunto HumanEvalPlus v0.1.10. La gradación estricta de HumanEval+ exige superar tanto las pruebas base como las adicionales.

| Configuración | HumanEval base | HumanEval+ estricto | Truncadas |
|---|---:|---:|---:|
| RTX 4060 Laptop, híbrido con cribado (16K) | 162/164 (98,78 %) | 151/164 (92,07 %) | 1 |
| Cabeza estándar del servidor, regradada junto a las respuestas del portátil | 162/164 | 151/164 | 0 |
| Cabeza estándar del servidor, archivo original | 162/164 | 152/164 | 0 |

| Medición en el portátil | Tokens | Segundos | tok/s ponderados |
|---|---:|---:|---:|
| Decodificación tras la primera emisión | 57.436 | 1.876,963 | 30,60 |
| Peticiones completas incluyendo prefill y primeros lotes | 58.579 | 2.295,188 | 25,52 |

| Prefijo nuevo de 128 IDs | Decode tok/s | Request tok/s |
|---|---:|---:|
| Cold Python LRU | 35,80 | 5,42 |
| Transcripción sintética de herramienta | 35,44 | 11,49 |
| Edición de fichero Python | 93,71 | 51,36 |
| Reescritura de JSONL | 119,74 | 9,70 |
| Prosa creativa | 16,68 | 15,95 |

Las cifras anteriores corresponden a la prueba de humo del paquete público con CPU y, según el autor, son una muestra de coincidencia: una lista corta K=256 puede perder al ganador nativo. En la ejecución de 16K el pico de memoria NVML fue de 7.445,33 MiB y el primer lote LRU tardó 20,16 s. En la configuración de 96K con Q4 y sufijos en CPU, la recuperación puntuó 8/8 tras un primer lote en frío de 396,07 s; los escenarios de edición y JSONL alcanzaron 58,24 y 92,46 tok/s de decodificación (29,91 y 48,29 para la petición completa), con un pico de 7.200,62 MiB. El objetivo aceptó 39.685 de 89.265 propuestas en 5.951 rondas de borrador (6,67/15). No se han publicado otros resultados de benchmarks (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pico documentado en una RTX 4060 Laptop de 8 GB fue de 7.445,33 MiB en la configuración de 16K y de 7.200,62 MiB en la de 96K, incluyendo la configuración.
- GPU recomendadas: el autor solo reporta pruebas en una NVIDIA RTX 4060 Laptop GPU de 8 GB (Windows 11). No hay datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: sí, en una GPU de 8 GB con las optimizaciones del runner (cabeza aproximada, búsqueda de sufijos y asistente DFlash-2 de 439 MiB).
- Opciones de despliegue: el camino verificado es el runner Python `exl3_8gb_turbo` del repositorio GitHub del autor, con CPython 3.12 x64, CUDA 12.8, Torch 2.9.0 y ExLlamaV3 1.7.6. La integración con TabbyAPI no está verificada en Windows ni en Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 30,60 tok/s y peticiones completas de 25,52 tok/s en el conjunto de 164 tareas; la decodificación varía entre 16,68 tok/s (prosa) y 119,74 tok/s (reescritura de JSONL). El prefill puede dominar las peticiones cortas: el primer lote LRU tardó 20,16 s y el primer lote en frío de 96K, 396,07 s.
- Memoria del host: el autor indica que dos cargas iniciales se detuvieron por el guard de memoria del host y que las reservas locales de 512 MiB (estándar y 96K) y 256 MiB (DFlash-2) dejan poco margen.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni de otras cuantizaciones del mismo modelo base ni de alternativas EXL3 de tamaño similar). La model card sí aporta comparaciones internas entre configuraciones del propio checkpoint:

| Variante comparada | HumanEval base | HumanEval+ estricto | Truncadas |
|---|---:|---:|---:|
| Híbrido con cribado en RTX 4060 Laptop (16K) | 162/164 | 151/164 | 1 |
| Cabeza estándar del servidor (regradada) | 162/164 | 151/164 | 0 |
| Cabeza estándar del servidor (archivo original) | 162/164 | 152/164 | 0 |

Según el autor, solo 74 de los programas extraídos fueron idénticos entre las ejecuciones del portátil y del servidor, y la tarea 145 se truncó únicamente en el portátil.

## Limitaciones y advertencias

- La compresión a 1,93 bpw puede degradar la precisión; el autor reconoce que una lista corta K=256 puede no recuperar el token ganador nativo y que la prosa creativa divergió del generador estándar (aunque el mecanismo de fallback la recuperó).
- La cabeza de salida aproximada implica un cribado que puede introducir diferencias respecto al generador estándar; la coincidencia en los primeros 16 IDs greedy es una muestra, no una garantía.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, siempre que se cumplan las condiciones de la licencia (atribución y avisos).
- La integración con TabbyAPI no está verificada en Windows ni en Linux; solo el runner del repositorio del autor está probado.
- Las reservas de memoria del host utilizadas (512 MiB y 256 MiB) dejaron poco margen y, según el autor, no son recomendaciones generales.
- Los primeros lotes pueden dominar las peticiones cortas (20,16 s en frío para el LRU y 396,07 s para un prompt de 92.639 tokens).
- El autor advierte de que no pudo obtener los IDs completos renderizados en el servidor y que la comparación entre conjuntos de respuestas no es exacta (solo 74 programas idénticos).
- El repositorio registra un fallo de prueba adicional en la tarea 39 y un timeout de entrada de cuatro segundos en la comprobación diagnóstica de `prime_fib(12)`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2 (439 MiB): https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB
- Repositorio de código y runner: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal
- Runner exl3_8gb_turbo: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/tree/main/exl3_8gb_turbo
- Guía de configuración en Windows: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/blob/main/exl3_8gb_turbo/README.md
- Guía de reproducción: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/blob/main/REPRO.md
- Opción SAM Turbo: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/tree/main/sam_turbo
- Prueba de humo del paquete público: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw/blob/main/results/rtx4060_8gb_turbo/public_repro_smoke.json
- Resumen de evaluación HumanEval+: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw/blob/main/results/rtx4060_8gb_turbo/full164_humanevalplus_laptop.json
- Registro de tareas: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw/blob/main/results/rtx4060_8gb_turbo/tasks.csv
