# TaichuAI/ZDTaichu5.1-4B

## Resumen

ZDTaichu5.1-4B es un modelo fundacional multimodal de 4B parámetros desarrollado por TaichuAI, orientado a la comprensión del mundo físico y la ejecución de tareas encarnadas (embodied) de horizonte largo. Empareja un decodificador de lenguaje Qwen3.5-4B con un codificador visual de resolución dinámica C-RADIOv4-H, y acepta texto, imágenes (una o varias vistas) y vídeo para producir razonamiento en lenguaje natural, planes estructurados y código Python ejecutable de control robótico.

Su relevancia radica en que, a escala 4B, alcanza resultados competitivos con baselines cerrados de mayor tamaño en manipulación robótica y razonamiento espacial: 85,00% en LIBERO-PRO (83,10% bajo control directo de efector final) y 64,57 de media en cinco benchmarks espaciales encarnados, superando a modelos de 7B-8B de la misma categoría. Además, se distribuye con el stack de entrenamiento completo (SFT con MS-SWIFT y RL online con verl) y arneses de evaluación sobre cuatro suites de simulación.

El modelo se publica con contexto de hasta 256K tokens y soporte multilingüe inglés-chino, lo que lo sitúa como una alternativa abierta para investigación en robótica, agentes físicos y VLM con conciencia espacial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal multimodal (`ZDTaichu5_1_ForConditionalGeneration`) con backbone Qwen3.5-4B + codificador visual C-RADIOv4-H con Pixel Shuffle y proyector MLP |
| Parámetros totales | 4B (según denominación del modelo; recuento sin verificar en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 11,3 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un decodificador de lenguaje Qwen3.5-4B con un codificador visual C-RADIOv4-H de resolución dinámica, conectados mediante Pixel Shuffle y un proyector MLP. El modelo procesa texto, imágenes de una o varias vistas y vídeo codificado en dos fotogramas, y genera razonamiento en lenguaje natural, planes estructurados y código Python de control de robots. A través del arnés de ejecución PyRUA, un único conjunto de pesos de 4B puede invocar habilidades VLA o controlar directamente efectores finales, integrando cuatro suites de simulación y robots reales.

El entrenamiento se realizó en dos fases documentadas: SFT con MS-SWIFT y mcore-bridge, y RL online con verl y Megatron Bridge. Se publican los datasets ZDTaichu5.1-RUA-SFT (trayectorias seleccionadas) y ZDTaichu5.1-RUA-RL. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo.
- Comprensión de vídeo mediante codificación de dos fotogramas y resolución dinámica de imagen.
- Razonamiento espacial básico y complejo (percepción espacial, razonamiento multi-vista, mapas mentales).
- Generación de planes estructurados y código Python ejecutable para control robótico.
- Ejecución de tareas encarnadas de horizonte largo mediante el arnés PyRUA (invocación de habilidades VLA o control directo de efector final).
- Comprensión de documentos y OCR (evaluado en OCRBench).
- Razonamiento matemático multimodal (MathVista, WeMath, MathVerse).
- Soporte multilingüe en inglés y chino.
- Capacidad de agente con razonamiento multi-paso en entornos simulados y reales.
- No se documenta soporte explícito de tool calling genérico ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Manipulación robótica de horizonte largo en simulación: el modelo genera planes y código Python ejecutable que, vía PyRUA, resuelve tareas en LIBERO-PRO, RoboTwin 2.0 y RoboCasa365, con resultados de 85,00%, 64,00% y 46,80% respectivamente.
- Control directo de efector final en robots reales: con el arnés PyRUA, un único checkpoint de 4B controla efectores finales, lo que reduce los requisitos de cómputo frente a baselines de 27B.
- Comprensión espacial para navegación y manipulación: los benchmarks VSI-Bench (57,24), ViewSpatial (62,27) y ERQA (51,50) indican capacidad para razonar sobre disposiciones 3D, útil en planificación de agarre y trayectorias.
- Evaluación de documentos técnicos con OCR: OCRBench de 86,90 permite extraer texto de planos, etiquetas o manuales de robot en flujos de inspección.
- Razonamiento matemático sobre imágenes: MathVista Mini (86,40) y MathVerse Mini (82,61) lo hacen adecuado para resolver problemas con diagramas o figuras en contextos educativos o de ingeniería.
- Investigación en agentes encarnados: al liberarse los datasets RUA-SFT y RUA-RL junto con los pipelines de entrenamiento (MS-SWIFT, verl), sirve como base para fine-tuning en tareas robóticas específicas.
- Análisis de vídeo de corta duración: la codificación de dos fotogramas permite comparar estados antes/después en tareas de manipulación o inspección.

## Benchmarks y rendimiento

### Manipulación encarnada

| Configuración | Modelo | LIBERO-PRO (%) | RoboTwin 2.0 (%) | RoboCasa365 (%) |
|---|---|---:|---:|---:|
| Con VLA | GPT-6 Astra | 88,00 | 66,80 | 56,40 |
| Con VLA | ZDTaichu5.1-4B (4B) | 85,00 | 64,00 | 46,80 |
| Con VLA | Qwen3.8-Flash-Next | 75,00 | 62,00 | 37,20 |
| Con VLA | DeepSeek-V4.1-Flash-1017 | 70,50 | 57,60 | 47,10 |
| Con VLA | Qwen3.5-27B | 38,10 | 20,80 | 32,00 |
| Con VLA | Qwen3.5-4B | 13,50 | 14,00 | 26,80 |
| Control directo EEF | GPT-6 Astra | 82,00 | 66,40 | 36,40 |
| Control directo EEF | ZDTaichu5.1-4B (4B) | 83,10 | 41,60 | 14,80 |
| Control directo EEF | Fast RUA-27B* | 83,00 | 41,20 | 11,47 |
| Control directo EEF | TinyAstral-4B | 78,30 | 62,80 | — |

En RoboDojo bajo control directo EEF, el checkpoint liberado alcanza 25,28 de score de completado y 17,62% de tasa de éxito, frente a 22,03 y 17,33% de Fast RUA-27B*.

### Espacial encarnado (5 benchmarks)

| Modelo | RoboSpatial-Home | VSI-Bench | ViewSpatial | ERQA | CV-Bench | Media |
|---|---:|---:|---:|---:|---:|---:|
| ZDTaichu5.1-4B (4B) | 62,57 | 57,24 | 62,27 | 51,50 | 89,28 | 64,57 |
| Cosmos3 Nano | 66,40 | 50,40 | 55,00 | 47,50 | 88,30 | 61,52 |
| ACE-Brain-0.5 (8B) | 65,90 | 57,90 | 48,30 | 45,30 | 85,00 | 60,48 |
| Embodied-R1.5 (8B) | 72,00 | 56,30 | 43,90 | 42,30 | 86,90 | 60,28 |
| RoboBrain 2.5 (8B) | 67,30 | 43,90 | 39,30 | 44,30 | 88,00 | 56,56 |
| MiMo Embodied (7B) | 60,10 | 45,00 | 39,70 | 44,80 | 89,40 | 55,80 |

### Visión general y razonamiento espacial (14 benchmarks)

| Categoría | Benchmark | ZDTaichu5.1-4B | Qwen3.5-4B | ZDTaichu5.0-9B | Gemma-4-31B | GPT-6-Luna | Gemini-4-Hydrogen |
|---|---|---:|---:|---:|---:|---:|---:|
| Visión general | MMStar | 79,80 | 76,93 | 76,80 | 77,30 | 79,47 | 80,80 |
| Visión general | AI2D | 92,75 | 88,05 | 91,48 | 89,00 | 91,71 | 93,62 |
| Visión general | RealWorldQA | 81,05 | 78,69 | 76,99 | 72,30 | 81,31 | 86,62 |
| Visión general | OCRBench | 86,90 | 84,90 | 85,50 | 86,10 | 79,60 | 88,10 |
| Razonamiento multimodal | MathVista Mini | 86,40 | 84,40 | 84,50 | 79,30 | 82,80 | 85,80 |
| Razonamiento multimodal | WeMath | 77,81 | 78,00 | 75,90 | 83,43 | 81,24 | 81,62 |
| Razonamiento multimodal | MathVerse Mini (Vision Only) | 82,61 | 80,84 | 76,40 | 77,54 | 83,88 | 84,14 |
| Percepción espacial básica | SparBench | 58,98 | 40,37 | 51,82 | 46,60 | 53,14 | 51,26 |
| Razonamiento espacial complejo | VSI-Bench | 57,24 | 34,91 | 59,69 | 48,10 | 53,56 | 45,44 |
| Razonamiento espacial complejo | MMSI-Bench | 40,60 | 31,30 | 47,20 | 37,00 | 45,40 | 48,70 |
| Razonamiento espacial complejo | MindCube-tiny | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Según la model card, la media en 14 benchmarks es de 71,06, por encima de Gemma-4-31B (66,13), ZDTaichu5.0-9B (69,36), GPT-6-Luna (69,27) y Gemini-4-Hydrogen (70,02), con una ventaja media de +15,63 en los 7 benchmarks espaciales y encarnados frente a Qwen3.5-4B. La fila de MindCube-tiny aparece truncada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo de pesos ocupa 11,3 GB en safetensors (precisión completa sin cuantizar), por lo que la inferencia en fp16 requeriría aproximadamente 8-10 GB adicionales de margen sobre los pesos en el rango típico de un modelo de 4B, más la memoria del codificador visual C-RADIOv4-H.
- GPU recomendadas: no disponible. Por escala de 4B, cabría esperar GPUs de consumo de gama alta (RTX 4090, 3090) y profesionales (A100, H100) para contexto largo, pero la información no lo confirma.
- Opciones de despliegue: no se especifican en la model card; los pipelines de entrenamiento mencionados son MS-SWIFT y verl con Megatron Bridge. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | LIBERO-PRO (con VLA) | Media espacial (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ZDTaichu5.1-4B | 4B | 85,00% | 64,57 | No disponible | Open source (safetensors) |
| Qwen3.5-4B | 4B | 13,50% | No disponible | No disponible | Base del backbone |
| Qwen3.5-27B | 27B | 38,10% | No disponible | No disponible | Referencia de mayor escala |
| RoboBrain 2.5 | 8B | No disponible | 56,56 | No disponible | Referencia encarnada |
| Embodied-R1.5 | 8B | No disponible | 60,28 | No disponible | Referencia encarnada |
| Cosmos3 Nano | No disponible | No disponible | 61,52 | No disponible | Referencia encarnada |

## Limitaciones y advertencias

- Licencia no disponible: no se indica el tipo de licencia, por lo que no puede confirmarse el uso comercial sin consultar el repositorio del autor.
- Idiomas limitados a inglés y chino; no se documenta soporte de español ni de otros idiomas.
- Contexto máximo de 256K tokens, pero no se detalla la degradación de rendimiento con contextos muy largos.
- Riesgo de alucinación inherente a los VLM generativos, especialmente en código Python ejecutable de control robótico; debe validarse en simulación antes de desplegar en robots reales.
- Los pesos del especialista de 4B para RoboDojo no se liberan; solo el checkpoint general y los datos de entrenamiento.
- El recuento de parámetros no está verificado en la información proporcionada; el tamaño del repo (11,3 GB) sugiere pesos en precisión completa.
- La arquitectura requiere `custom_code` para cargar el modelo, lo que puede complicar la integración con frameworks estándar.
- Los benchmarks provienen del propio autor y no se han verificado de forma independiente.
- No se documentan sesgos conocidos ni medidas de seguridad específicas.

## Enlaces

- Hugging Face: https://huggingface.co/TaichuAI/ZDTaichu5.1-4B
- Página del proyecto: https://taichu-ai.github.io/ZDTaichu5.1-4B
- GitHub: https://github.com/Taichu-AI/ZDTaichu5.1-4B
- ModelScope: https://modelscope.cn/models/TaichuAI/ZDTaichu5.1-4B
- Dataset RUA-SFT: https://huggingface.co/datasets/TaichuAI/ZDTaichu5.1-RUA-SFT
- Dataset RUA-RL: https://huggingface.co/datasets/TaichuAI/ZDTaichu5.1-RUA-RL
