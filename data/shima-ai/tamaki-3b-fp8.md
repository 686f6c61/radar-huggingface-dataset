# shima-ai/Tamaki-3B-FP8

## Resumen

Tamaki-3B-FP8 es la variante cuantizada en FP8 de Tamaki-3B v1.0, un modelo de razonamiento de pesos abiertos desarrollado por Shima AI. Se construye sobre Nanbeige/Nanbeige4.3-3B, un modelo de arquitectura transformer con 44 capas lógicas en bucle, y le aplica una compresión de la caché KV de 4,4 veces (de 24,75 GiB a 5,68 GiB en cuantización q4_0 a 512K de contexto) mediante atención de ventana deslizante híbrida (W=4096, S=256), compartición de KV entre bucles y destilación on-policy con GRPO.

La relevancia de esta variante radica en que el formato FP8 (E4M3FN, weight-only por fila, vía `torchao`) reduce el peso en disco a 4,85 GiB y el consumo de VRAM a 5,23 GiB, permitiendo inferencia en contexto largo (hasta 128K en BF16 completo) en una GPU de consumo de 16 GB como la RTX 5060 Ti. El modelo está orientado a razonamiento multi-paso, contexto largo y tareas de agentes, con soporte de modo de pensamiento y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (44 capas lógicas), atención de ventana deslizante híbrida (W=4096, S=256), compartición de KV entre bucles |
| Parametros totales | 4.170.589.184 (metadatos del Hub); etiquetado como 3B en la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 512K (caché KV evaluada a 512K); 128K verificado en BF16 sobre 16 GB |
| Tipos de cuantizacion | FP8 E4M3FN weight-only por fila (esta variante, vía torchao); variantes disponibles en BF16, INT4 y NVFP4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 10,4 GB); requiere `trust_remote_code` y `torchao` |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B y modifica su gestión de memoria de contexto: reduce los slots globales de KV de 44 a 10, añade 23 slots de ventana deslizante (W=4096, S=256) y 11 slots compartidos entre bucles (Loop 1 ← Loop 0). Los slots globales únicos son [1, 2, 6, 8, 9, 10, 11, 15, 38, 39]. El resultado es una reducción de 4,4 veces en la caché KV a 512K respecto al modelo base (5,68 GiB frente a 24,75 GiB en q4_0), lo que permite inferencia completa en BF16 de 128K con B=1 en una RTX 5060 Ti de 16 GB (pico de 13,26 GiB).

El entrenamiento se estructuró en fases: destilación offline y online del profesor (Top-32, caché de profesor y destilación online en A100) que produjo la versión S2v2; destilación on-policy anti-colapso S3A v2 con 15M de tokens totales, emparejamiento de soporte local Top-K (K=64), combinación híbrida rKL/fKL (`fkl_weight=0.20`), máscara de repetición y Muon con momento cero; y una fase final de LoRA-GRPO en BF16 sobre GPU de consumo (144 pasos, 6,01M de tokens de rollout, LoRA de rango 32 con 47,9M de parámetros entrenables, β=0.03, G=8, B=4, longitud de secuencia 8208), con pico de 14,1 / 16,3 GiB de VRAM en una RTX 5060 Ti.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Modo de pensamiento (thinking mode) para razonamiento multi-paso; la model card recomienda T=0.6, top_p=0.95, top_k=20.
- Contexto largo verificado con RULER en tareas `multi_needle`, `var_tracking` y `frequent_key` (95,6% de acierto global en v1.0).
- Razonamiento matemático y de tipo científico (evaluado en AIME 2026 y GPQA-Diamond).
- Capacidad de agentes y razonamiento encadenado gracias a la ventana de contexto extensa y el modo de pensamiento.
- Salida estructurada en JSON/XML (50/50 válido tras la fase S2v2 según la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Análisis de documentos extensos: con hasta 512K de contexto y 128K verificado en BF16, el modelo puede procesar informes, expedientes o repositorios completos en una sola pasada sin fragmentación, manteniendo coherencia entre secciones distantes.
- Razonamiento matemático y científico asistido: el modo de pensamiento y los resultados en GPQA y AIME lo hacen adecuado para tutores o asistentes que desglosan problemas en pasos verificables antes de dar una respuesta final.
- Agentes conversacionales multi-turno en GPU de consumo: el modelo cabe en 5,23 GiB en FP8, por lo que puede desplegarse en estaciones de trabajo con RTX 3090, 4090 o 5060 Ti para prototipos de agentes con memoria de conversación larga.
- Extracción de información con salida estructurada: la capacidad de generar JSON/XML válido permite integrarlo en pipelines de extracción de entidades o resúmenes estructurados de contratos y facturas.
- Resumen y seguimiento de variables en series largas: la tarea RULER `var_tracking` (donde obtiene 100% a 32K y 128K) sugiere uso en monitorización de logs o seguimiento de estado en conversaciones técnicas extensas.
- Generación de pruebas y razonamiento sobre código en contextos medianos: con ventana deslizante de 4096 y contexto global de hasta 512K, puede revisar ficheros y parches extensos; para tool calling en CI/CD conviene validar previamente el soporte, que no está documentado.
- Evaluación comparativa de técnicas de compresión de KV: útil para investigadores que quieran reproducir o extender el enfoque de compartición de KV entre bucles y medir el impacto en latencia y precisión.

## Benchmarks y rendimiento

| Modelo | Parámetros | KV @ 512K (q4_0) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | — | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | — | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | — | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | — | 63,37% | 68,33% |
| Tamaki-3B v1.0 (raw, capped) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| Tamaki-3B v1.0 (finished only) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc) | 66,67% (10/15; 50,0% trunc) |

RULER exact-length (3 tareas, v1.0): 32K 100,0% ± 0,0% (15/15), 64K 86,7% ± 8,8% (13/15), 128K 100,0% ± 0,0% (15/15), global 95,6% ± 3,1% (43/45). Progresión previa: Preview 58,3% ± 14,2% a 128K; S2v2 94,4% ± 5,4% global; S3v2 12M 90,0% ± 5,5% global.

Velocidad de decodificación local en RTX 5060 Ti 16 GB (BF16, 512p+256g): B=1 26,8 tok/s (8,37 GiB); B=4 93,7 tok/s (10,08 GiB); B=8 163,6 tok/s (12,39 GiB).

## Requisitos de hardware

- VRAM estimada: 5,23 GiB en FP8 weight-only; 4,85 GiB en disco. En BF16 completo, B=1 a 128K consume 13,26 GiB de pico.
- GPU recomendadas: RTX 5060 Ti 16 GB (validada por el autor para entrenamiento e inferencia), RTX 3090/4090, A100 o H100 para cargas con mayor paralelismo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB para FP8 y 16 GB para contexto largo en BF16.
- Opciones de despliegue: `transformers` con `torchao` (documentado en el quickstart); vLLM, llama.cpp, Ollama o TGI: no documentado en la información disponible. El modelo tiene código personalizado (`custom_code`), por lo que requiere `trust_remote_code=True`.
- Latencia y throughput: 26,8 tok/s con B=1, 93,7 tok/s con B=4 y 163,6 tok/s con B=8 en RTX 5060 Ti (BF16, 512p+256g).

## Comparativa con modelos similares

| Aspecto | Tamaki-3B-FP8 | Nanbeige4.3-3B (base) | Qwen3-4B-Thinking-2507 | Spark X2.6-4B |
|---|---|---|---|---|
| Parámetros | 3B (4,17 mil millones en el Hub) | 3B | 4B | 4B |
| Contexto | 512K (128K verificado BF16) | 512K | No disponible | No disponible |
| KV @ 512K (q4_0) | 5,68 GiB | 24,75 GiB | No disponible | No disponible |
| GPQA-Diamond | 57,07% capped / 69,53% finished | 89,40% | 65,80% | 77,10% |
| AIME 2026 | 33,33% capped / 66,67% finished | 95,08% | 81,30% (AIME25) | 89,30% |
| Licencia | Apache-2.0 | No disponible | No disponible | No disponible |
| Formato | Safetensors FP8 (también BF16, INT4, NVFP4) | BF16 | Multiple | No disponible |

La comparativa muestra que Tamaki-3B renuncia a parte del rendimiento del modelo base a cambio de una reducción de 4,4 veces del KV cache, con lo que habilita contexto de 128K o más en hardware de consumo. Frente a alternativas como Qwen3-4B-Thinking-2507 o Spark X2.6-4B, sus resultados en GPQA/AIME son inferiores, pero la disponibilidad de variantes cuantizadas (FP8, INT4, NVFP4) y la compresión extrema de KV son diferenciadores.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: la compresión de KV y el entrenamiento posterior reducen la precisión (GPQA 57,07% vs 89,40% y AIME 33,33% vs 95,08% en modo crudo con límites de generación).
- Alto porcentaje de truncamiento en tareas de razonamiento largo (35,4% en GPQA y 50,0% en AIME con los presupuestos de tokens usados); las cifras "finished only" excluyen las trazas truncadas, por lo que no deben compararse directamente con evaluaciones completas.
- Riesgo de alucinación inherente a modelos de 3B con razonamiento extendido; conviene validar respuestas matemáticas o científicas con fuentes externas.
- Idiomas: solo inglés declarado, por lo que el uso en castellano no está garantizado ni evaluado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo requiere `trust_remote_code` por tener código personalizado, lo que implica revisar ese código antes de desplegarlo en producción.
- Dependencias específicas: la variante FP8 necesita `torchao` y `transformers` actualizados; no se documentan plugins de descentralización en vLLM, llama.cpp o TGI, por lo que la ruta de despliegue más segura es `transformers`.
- Contexto largo: aunque se evalúa RULER a 128K, el uso más allá de ese punto (hasta 512K) no está validado con benchmarks publicados; además, la ventana deslizante de 4096 puede perder detalles finos fuera de los slots globales.
- Repo de gran tamaño (10,4 GB) aunque los pesos FP8 ocupen 4,85 GiB, por lo que la descarga completa puede ser costosa en ancho de banda.

## Enlaces

- Hugging Face (variante FP8): https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Modelo base en BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variantes adicionales: https://huggingface.co/shima-ai/Tamaki-3B-INT4 y https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo comparable de referencia: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper, blog o repositorios adicionales: no disponibles en la información proporcionada.
