# phgrouptechs/viesi-8b

## Resumen

VIESI-8B es un modelo experimental de tipo student con 8.489.181.184 parámetros, inicializado a partir de Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`) y publicado por el usuario phgrouptechs en Hugging Face. Se trata de un checkpoint layerwise en el paso de optimizador 19.530, entrenado mediante destilación de estados ocultos capa a capa con un teacher congelado, y no de un modelo alineado para instrucciones.

Su relevancia es fundamentalmente de investigación: propone una arquitectura híbrida con 32 capas Mamba-2, dos capas de MLA deslizante (ventana 512) y dos capas de MLA global con ancho latente 512, además de un runtime nativo propio (librería `viesi`) y un formato GGUF específico que no es compatible con llama.cpp ni con Ollama. El modelo consume 79.994.880 tokens de FineWeb-Edu y OpenMathInstruct-2, sin datos de código, y sus evaluaciones publicadas muestran un rendimiento nulo en tareas de recuperación y matemáticas, por lo que debe considerarse un artefacto de reproducibilidad y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas Mamba-2, MLA deslizante en índices 8 y 26 (ventana 512), MLA global en índices 17 y 35 (ancho latente 512); 36 capas totales |
| Parametros totales | 8.489.181.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens probados en prefill; sin recall fiable más allá de ventanas cortas |
| Tipos de cuantizacion | BF16 nativo; Q4_K_M y Q8_0 no establecidos |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF nativo VIESI (`viesi-8b-layerwise-step19530-bf16.gguf`, 16.994.651.168 bytes, 15,83 GiB, 431 tensores convertidos estrictamente) |
| Tamaño de hidden | 4.096 |
| Tamaño intermedio SwiGLU | 12.288 |
| Vocabulario | 151.936 |
| Tokenizer | Embebido en el GGUF |

## Arquitectura y entrenamiento

La arquitectura combina capas Mamba-2 (state space model) con capas de Multi-head Latent Attention (MLA) en dos variantes: deslizante con ventana de 512 tokens en los índices 8 y 26, y global con ancho latente 512 en los índices 17 y 35. El hidden size es 4.096 y el tamaño intermedio SwiGLU es 12.288, con un vocabulario de 151.936 tokens. El modelo se inicializó desde Qwen3-8B y se entrenó mediante destilación layerwise de estados ocultos con teacher congelado, usando FSDP2 y DCP sobre 2 × H100 SXM 80 GB con NVLink en BF16 y 2.048 tokens por rank.

El entrenamiento consumió 79.994.880 tokens en total: 47.996.928 de FineWeb-Edu (60%) y 31.997.952 de OpenMathInstruct-2 (40%), sin datos de código dedicados. No hubo destilación end-to-end, instruction tuning, alineamiento de seguridad, variantes RH entrenadas ni adaptadores LoRA de dominio. El throughput en régimen estable fue de 5.513,5 / 5.914,8 / 6.045,2 tok/s (p10 / mediana / p90, agregado) sobre 19.430 pasos registrados, con un pico de memoria asignada de 47,47 GiB por GPU. La última pérdida layerwise registrada fue 657,6166, que no es cross-entropy ni perplejidad.

## Capacidades

- Generación de texto autoregresiva en modo greedy; el autor no reporta capacidades de instrucción ni de diálogo.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- Sin modo thinking, visión ni audio.
- El checkpoint es un artefacto de investigación: no está validado para despliegue, decisiones de alto riesgo, uso de herramientas con entradas no confiables, recuperación fiable en contexto largo ni demostraciones matemáticas.
- El propio autor advierte que entradas más largas pueden procesarse sin recall preciso.

## Casos de uso

- Inspección de arquitecturas híbridas Mamba-2 + MLA: el modelo sirve para estudiar cómo se comportan capas SSM combinadas con atención latente en un student de 8,5B parámetros inicializado desde Qwen3-8B, comparando la pérdida layerwise frente al teacher.
- Reproducibilidad de experimentos de destilación: el repositorio incluye hashes SHA-256 de telemetría de entrenamiento, mezcla de datos y evaluaciones, lo que permite replicar el pipeline FSDP2/DCP sobre 2 × H100.
- Desarrollo del runtime nativo VIESI: el GGUF específico y el comando `python -m scripts.qwen3_to_viesi.native_gguf verify` permiten validar la conversión estricta de 431 tensores y medir tiempos de carga en CPU x86-64.
- Pruebas de prefill en contexto muy largo: el autor midió prefill hasta 1.048.576 tokens en una H100 80 GB (2.646,755 s), útil para estudiar el escalado de memoria y tiempo en arquitecturas híbridas, aunque sin recall fiable.
- Benchmarking de cuantización: el artefacto BF16 sirve como referencia para futuros experimentos con Q4_K_M o Q8_0, que el autor declara no establecidos.
- Estudio de fallos en tareas de recuperación: las suites NIAH y de teoría de números con 0 aciertos documentan modos de fallo concretos de un student no alineado, útiles como caso negativo en investigación.
- Verificación de integridad de artefactos: los ficheros `evaluation_summary.json`, `training_telemetry.json` y `SHA256SUMS` permiten auditar la cadena de custodia del checkpoint.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Recuperación NIAH a 4K (10% / 50% / 90% profundidad) | 0/5, 0/5, 0/5 (total 0/15) |
| Recuperación NIAH a 32K | 0/5, 0/5, 0/5 (total 0/15) |
| Recuperación NIAH a 128K | 0/5, 0/5, 0/5 (total 0/15) |
| Suite de teoría de números (ordenadas de ceros zeta) | 0/8 |
| Suite de teoría de números (recuento de primos) | 0/8 |
| Suite de teoría de números (zeta en enteros pares) | 0/4 |
| Suite de teoría de números (ceros triviales) | 0/4 |
| Total teoría de números | 0/24 |
| Pilot NIAH separado | 0/9 |
| Sanity check | 0 passed / 6 failed / 4 manual review / 0 execution errors |
| Pérdida y perplejidad en WikiText-103 | No disponible (falló la descarga de validación) |

| Contexto (tokens) | VRAM pico asignada (GiB) | Prefill (s) |
|---|---|---|
| 512 | 16,05 | 0,657 |
| 2.048 | 17,68 | 0,094 |
| 8.192 | 42,49 | 0,547 |
| 32.768 | 42,49 | 4,400 |
| 131.072 | 42,49 | 44,726 |
| 262.144 | 42,49 | 170,923 |
| 524.288 | 42,49 | 667,518 |
| 1.048.576 | 42,50 | 2.646,755 |

Mediciones de prefill en una H100 80 GB, BF16, batch 1, chunks de 8.192 tokens. El primer intento a 1M agotó el tiempo y se completó en un reintento separado. El autor indica que el resultado no establece una asignación plana para otras formas de carga ni recall significativo a 1M.

## Requisitos de hardware

- Prefill medido en una H100 80 GB en BF16: 16,05 GiB de VRAM pico asignada a 512 tokens, 42,49 GiB a partir de 8.192 tokens y 42,50 GiB a 1.048.576 tokens.
- Entrenamiento realizado sobre 2 × H100 SXM 80 GB con NVLink, BF16, con 47,47 GiB de memoria pico asignada por GPU.
- Conversión y verificación en CPU x86-64 con 10 hilos: 243,42 s de conversión, 92,34 s de recarga en frío más dos tokens greedy, y 33,30 GiB de RSS pico combinado.
- Compatibilidad con GPU de consumo no establecida; los resultados históricos en RTX 4090 corresponden a un modelo v0.3.6 distinto y no caracterizan este checkpoint.
- Opciones de despliegue: runtime nativo VIESI (requiere PyTorch 2.8 en CPU, Python 3.12, `gguf==0.19.0` y `transformers==4.57.6`). No se ha establecido compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: solo se reporta throughput de entrenamiento (5.513,5 / 5.914,8 / 6.045,2 tok/s agregados) y tiempos de prefill; no hay cifras de decodificación sostenida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VIESI-8B (este) | 8,49B | Hasta 1M probado en prefill, sin recall | No disponible | GGUF nativo VIESI | Checkpoint experimental no alineado, 0/24 en teoría de números |
| Qwen3-8B (teacher) | ~8B | No disponible en la información | No disponible | Hugging Face, Transformers | Modelo base del que se inicializa; el autor no reporta comparativa directa |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- Checkpoint no alineado: no ha recibido instruction tuning ni alineamiento de seguridad, por lo que no debe usarse como asistente.
- Rendimiento nulo en las evaluaciones publicadas: 0/15 en NIAH a 4K, 32K y 128K, 0/24 en teoría de números y 0/9 en el pilot NIAH.
- Sanity check con 0 aprobados, 6 fallos y 4 revisiones manuales; no se detectaron pesos no finitos tras la carga estricta.
- Contexto largo sin recall fiable: el modelo procesa entradas de hasta 1M tokens, pero el autor advierte explícitamente que esto no implica recuperación precisa.
- Sin datos de código en el entrenamiento (0% del corpus), lo que limita cualquier uso en generación de código.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Compatibilidad limitada: Q4_K_M, Q8_0, llama.cpp y Ollama no están establecidos; un repositorio de Hugging Face no implica que Transformers o un endpoint gestionado puedan cargar el GGUF personalizado.
- Pérdida y perplejidad en held-out desconocidas por fallo en la descarga de WikiText-103.
- No se midieron A/B controlados de RH, gates espectrales aprendidos, tasa de aprobación de pruebas Lean ni evaluaciones de cinco dominios.
- Los resultados en RTX 4090 mencionados en la model card pertenecen a un modelo v0.3.6 distinto y no son extrapolables.

## Enlaces

- Hugging Face: https://huggingface.co/phgrouptechs/viesi-8b
- Repositorio fuente VIESI: https://github.com/hoang0650/viesi
- Modelo teacher Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
