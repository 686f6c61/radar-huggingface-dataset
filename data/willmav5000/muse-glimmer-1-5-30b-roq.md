# willmav5000/Muse-Glimmer-1.5-30B-ROQ

## Resumen

Muse-Glimmer-1.5-30B-ROQ es una cuantización nativa de AMD ROCm/HIP del modelo base meta-models/Muse-Glimmer-1.5-30B, un transformer denso de aproximadamente 29,6 mil millones de parámetros con 52 capas y un codificador de percepción multimodal ViT-G/14 de 50 capas. El checkpoint, publicado por willmav5000, comprime el modelo original de 59,58 GB en BF16 hasta 12,49 GB totales dentro de un único contenedor propietario `.roq`, manteniendo el codificador de visión y vídeo en precisión ROQ-FP8M.

El formato `.roq` está co-diseñado específicamente para hardware RDNA 4 (gfx1201) con ejecución Wave32 sobre ROCm/HIP, y no es compatible con llama.cpp, vLLM, EXL2 ni GGUF. Su relevancia principal reside en que permite ejecutar inferencia multimodal con hasta 1.048.576 tokens de contexto en una sola GPU AMD Radeon AI PRO R9700 de 32 GB, algo que en BF16 resultaría inviable incluso en hardware de mayor VRAM.

La retención de calidad documentada por el autor es del 88,57% en tareas completadas y 83,72% en puntuación bruta, medida sobre 186 tareas emparejadas con el modelo original. El modelo base soporta generación de texto, código, razonamiento y comprensión de imagen y vídeo, pero el repositorio está limitado al idioma inglés según sus metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso causal + codificador ViT-G/14 (visión y vídeo temporal-2); atención SWA-2048 3:1 con GQA 32Q/2KV y puerta sigmoide de salida |
| Parámetros totales | ~29,6B (52 capas de lenguaje + codificador de 1,8B) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M), con 13 de 52 capas en atención global |
| Tipos de cuantización | ROQ-FT25 (2,50 bpw), ROQ-FT30 (3,00 bpw), ROQ-FT35 (3,51 bpw), ROQ-FT40 (4,01 bpw), ROQ-FT50 (5,01 bpw), ROQ-PLAIN8 (8,00 bpw), ROQ-FP8M (8,26 bpw); total 3,36 bpw, LLM 3,01 bpw |
| Idiomas soportados | inglés (`en`); el tag `multilingual` aparece sin detalle adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | `.roq` (contenedor nativo ROCm/HIP, no compatible con GGUF ni safetensors) |
| Tamaño del checkpoint | 12,49 GB (11,63 GiB; 12.491.714.560 bytes) |
| Vocabulario | 202.048 tokens (o200k_base + ATEM) |
| Tamaño del repo | 12,5 GB |

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer denso de 52 capas con esquema de atención mayoritariamente de ventana local de 2.048 tokens y solo 13 capas de atención global, lo que explica la viabilidad del KV cache para 1M de tokens. Usa GQA con 32 cabezas de consulta y 2 cabezas KV, ventana de atención global NoPE (sin positional encoding en las capas globales) y una puerta sigmoide de salida sobre la proyección final. El codificador multimodal es un ViT-G/14 de 50 capas y aproximadamente 1,8B de parámetros, con soporte nativo de vídeo temporal-2.

La cuantización aplicada combina asignación de bits adaptativa mediante MCKP (Multiple-Choice Knapsack) guiada por 208 sondas de sensibilidad KL por componente, transformadas FWHT-128 de Rademacher a dos lados, codificación LDLQ paralela por bloques de 16 con contracción de Ledoit-Wolf (kShrink=0,15) y refit analítico de escalas de fila por Hessian FP64. El calibrado se realizó con 8.131 tokens de auto-rollout. Las proyecciones pequeñas `k_proj` y `v_proj` de todas las capas se mantienen en precisión de 8 bits exacta (ROQ-PLAIN8), y el codificador de visión conjunto se conserva en ROQ-FP8M (8,26 bpw) para no degradar la percepción visual.

## Capacidades

- Generación de texto conversacional multirronda.
- Razonamiento y matemáticas de cierta complejidad (el autor reporta retención del 96,0% en GSM8K y 95,0% en GPQA-Diamond respecto al modelo base).
- Generación y completado de código (100% en HumanEval completado según el autor).
- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Codificación nativa de vídeo temporal-2.
- Aventura de agentes y razonamiento multi-paso (según los tags `agentic` y `long-context`).
- Contexto extendido hasta 1M de tokens.
- Capacidades multilingües: los tags indican `multilingual`, pero la ficha del repositorio solo declara inglés; no se detalla la cobertura real de idiomas.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis de documentos extensos y contratos: con 1M de tokens de contexto puede procesar libros completos, expedientes legales o repositorios enteros de código en una sola pasada sin técnicas de chunking, manteniendo coherencia entre secciones largas.
- Asistentes de código en memoria: el modelo puede razonar sobre un codebase completo alojado en contexto e incorporar tool calling si el pipeline lo requiere, útil para revisión de variabilidad o tareas de refactorización de varios archivos.
- Procesamiento de vídeo para inspección de contenido: la codificación nativa temporal-2 permite analizar secuencias cortas de vídeo para detección de anomalías, verificación de cumplimiento en almacenes o análisis forense visual.
- Automatización de atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con consultas de texto y mantener conversaciones largas con contexto extendido para resolver problemas recurrentes.
- Extracción estructurada de información visual y documental: a partir de facturas, albaranes o informes técnicos con imágenes incrustadas, el modelo puede generar resúmenes, tablas o respuestas en formato estructurado.
- Investigación y prototipado en hardware AMD: como checkpoint cuantizado orientado a ROCm/HIP de código abierto (Apache 2.0), sirve para validar modelos multimodales de 30B en GPUs RDNA 4 sin depender de CUDA.
- Pipelines de razonamiento matemático o QA científico de dominio largo: con retención del 95-96% en benchmarks de razonamiento y 1M de contexto, es aplicable a análisis de papers extensos con preguntas razonadas.

## Benchmarks y rendimiento

El autor publica cifras de retención respecto al modelo base BF16 sobre 186 tareas emparejadas, sin comparativas frente a otros modelos:

| Métrica | Valor del autor |
|---|---|
| Retención media (tareas completadas) | 88,57% (103,2% del BF16) |
| Retención media (bruta) | 83,72% (97,5% del BF16) |
| HumanEval (completado) | 100% de retención |
| GPQA-Diamond | 95,0% de retención |
| GSM8K | 96,0% de retención |
| Decodificación single-stream (TP=2, 2× R9700) | 71,7 – 75,1 tok/s |
| Throughput con batch 32 (TP=2) | 415,5 tok/s |

No se han publicado resultados comparativos frente a modelos similares en la información disponible, ni cifras absolutas del modelo base.

## Requisitos de hardware

- Una GPU AMD Radeon AI PRO R9700 de 32 GB (gfx1201, RDNA 4): ~11,78 GB de VRAM para pesos y ~7,0 GB de KV cache FP8 para contexto de 1M; RAM del sistema ≥ 16 GB.
- Dos GPUs R9700 (32 GB cada una, TP=2): ~6,1 GB por GPU para pesos, ~3,5 GB por GPU de KV cache; throughput decodificación 71,7-75,1 tok/s con 415,5 tok/s en batch 32.
- GPU de 16 GB RDNA 4 (gfx1201): soporte con `--no-vision` o contexto moderado; pesos entre 9,78 y 11,78 GB; contexto de 16K a 256K+.
- Hardware CUDA (NVIDIA A100, H100, RTX 4090, etc.): **no compatible**, el contenedor `.roq` es nativo ROCm/HIP para gfx1201.
- Motor de inferencia obligatorio: ROQ (C++20/HIP) con `roq-cli` o `roq-serve`. No compatible con vLLM, llama.cpp, Ollama, TGI ni EXL2.
- Latencia y throughput estimados: los datos disponibles corresponden únicamente a las cifras anteriores (TP=2, Radeon AI PRO R9700), no a hardware de consumidor.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible frente a alternativas de la misma categoría (modelos multimodales densos de ~30B en formatos cuantizados similares). La principal diferencia estructural de este checkpoint frente a formatos NET y didácticos es su exclusividad para hardware ROCm/RDNA 4, por lo que la comparación directa con checkpoints GGUF o EXL2 no es aplicable.

| Aspecto | Muse-Glimmer-1.5-30B-ROQ | Modelos cuantizados GGUF/EXL2 equivalentes | Modelo base BF16 |
|---|---|---|---|
| Tamaño en disco | 12,49 GB | no disponible | 59,58 GB |
| Hardware objetivo | AMD ROCm/HIP gfx1201 exclusivamente | CUDA/CPU (variables) | AMD y NVIDIA (BF16) |
| Contexto máximo | 1.048.576 tokens | no disponible | 1M+ según ficha del base |
| Licencia | Apache 2.0 | no disponible | Apache 2.0 (según base) |
| Motor | ROQ | llama.cpp, EXL2, vLLM | frameworks estándar |

## Limitaciones y advertencias

- Exclusividad de hardware: el formato `.roq` solo funciona en GPUs AMD RDNA 4 (gfx1201) con ROCm/HIP; no es ejecutable en CUDA, CPUs convencionales ni GPUs AMD anteriores.
- Ecosistema reducido: el motor ROQ es un proyecto personal en GitHub, con lo que el soporte, la comunidad y la estabilidad son limitados frente a vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el autor no cuenta con validación externa publicada.
- Pérdida de calidad: retención documentada del 83,72-88,57%, lo que implica una degradación medible respecto al BF16 en tareas de razonamiento y código.
- Idiomas: aunque los tags mencionan `multilingual`, la ficha declara únicamente `en`, por lo que el uso en castellano no está garantizado.
- Riesgo de alucinación propio de un modelo dotado de 1M de contexto: la ventana extensa puede amplificar incoherencias si no se acota la instrucción.
- Los benchmarks publicados corresponden al propio autor y no han sido verificados por terceros.
- La cuantización agresiva (media 3,01 bpw para el LLM) puede afectar a tareas de generación larga, código numéricamente sensible o razonamiento de varios pasos no cubiertas por los benchmarks citados.
- La compatibilidad de licencia Apache 2.0 permite uso comercial del checkpoint, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` en su propio repositorio (no se detalla en la información proporcionada).

## Enlaces

- Hugging Face: https://huggingface.co/willmav5000/Muse-Glimmer-1.5-30B-ROQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor ROQ (GitHub): https://github.com/willmav5000/ROQ
- Informe de benchmarks: https://github.com/willmav5000/ROQ/blob/main/benchmarks/muse_glimmer_30b_results.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
