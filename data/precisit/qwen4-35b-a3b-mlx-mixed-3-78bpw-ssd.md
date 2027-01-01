# precisit/Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD

## Resumen
Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD es una cuantización mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit. Está diseñada específicamente para Apple Silicon y combina pesos residentes en memoria (3,78 bits por parámetro) con una tabla n-gram PLE de 6@32 bits almacenada en SSD y transmitida por NVMe bajo demanda, lo que reduce la huella en RAM a 15,63 GiB.

El modelo conserva la torre de visión en BF16 sin cuantizar y resuelve el problema de desplegar un modelo MoE de aproximadamente 35.000 millones de parámetros en Macs de 24 GB o más, manteniendo una ventana de contexto de 128K operativa (verificada en un Mac de 32 GB con límite de memoria estándar). Es relevante porque demuestra una estrategia de cuantización sensible a la precisión (SegKGB con asignación por módulo) que permite ejecutar modelos multimodales grandes en hardware de consumo con degradación controlada respecto al modelo BF16 original.

El repositorio ocupa 32,77 GiB repartidos en 7 shards y requiere `mlx-vlm` con soporte para `qwen4_moe` y `ple_storage`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer híbrido con DeltaNet, atención dispersa (sparse attention) e indexador; torre de visión multimodal; pesos cuantizados en formato MLX affine con escalado mixto por módulo |
| Parámetros totales | 56,82B en el checkpoint completo (35,48B cargados en lengua + visión, 20,48B en la tabla n-gram SSD, 0,86B en pesos MTP) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K verificados (64K y 128K en PASS en M6 32 GB y M5 Max 128 GB) |
| Tipos de cuantización | Mixta affine: 2@128, 2@64, 3@128, 3@64, 4@128, 4@64, 5@64, 6@32 (SSD), 6@64, 8@32, 8@64; media de 3,78 bits por parámetro en memoria residente; BF16 sin cuantizar en torre de visión, routers MoE, gates de expertos compartidos, proyecciones DeltaNet, indexador y normas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards, 32,77 GiB) con configuración MLX (`config.json`, `model.safetensors.index.json`) y ficheros `config.resident.json` / `model.safetensors.index.resident.json` para modo residente en RAM |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con mezcla de mecanismos de atención: capas con DeltaNet (atención lineal recurrente), capas con atención dispersa con indexador y capas estándar, todo con routers de mezcla de expertos y expertos compartidos. La cuantización de precisit aplica SegKGB (asignación de ancho de bits por módulo mediante minimización de error con criterio multi-eje EN + Code + Math, RDO minimax y ponderación por margen de decisión con β = 1,0) calculada sobre el modelo BF16 completo.

El resultado son 664 módulos LM cuantizados con anchos que van de 2 a 8 bits y grupos de 32 a 128 elementos, más la tabla n-gram PLE (embedding posicional/ple) de 128 shards almacenada en SSD en formato 6@32 affine. El acceso a la tabla SSD se hace mediante `ple-store.json` con `max_abs_logit_diff = 0.0` respecto a la versión residente. La torre de visión (333 tensores, 446,6M parámetros) permanece en BF16 sin tocar para preservar la calidad multimodal. Los pesos MTP (multi-token prediction) se excluyen del recuento de 3,78 bpw.

El checkpoint completo procede de Qwen/Qwen4-35B-A3B en la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`. No se dispone de detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno con historial largo (contexto hasta 128K).
- Razonamiento y matemáticas (evaluado en MATH-500 con resultados del orden del 83 % en niveles L4–5).
- Generación de código (evaluado en HumanEval+ con resultados del orden del 87 %).
- Respuestas a preguntas científicas de dominio (evaluado en GPQA-Diamond con resultados del orden del 76–79 %).
- Comprensión de imagen y texto (pipeline `image-text-to-text`; torre de visión BF16 preservada).
- Soporte de tool calling / function calling (12/12 en la evaluación Triad).
- Compatibilidad con plantilla de chat Qwen con `enable_thinking` y `reasoning_effort` (p. ej. `reasoning_effort="low"`).
- Compatibilidad con tokenizer Qwen (`tokenizer-compat/`), verificado con 20/20 en identidad de tokenizer.

## Casos de uso
- Asistente de análisis de documentos en Mac: con 128K de contexto verificado en un M6 de 32 GB, el modelo puede procesar documentos extensos e imágenes asociadas en una única conversación sin dividir el contexto.
- Generación de código en local con tool calling: la compatibilidad con function calling y la evaluación de 12/12 en la prueba de herramientas permiten integrarlo en un flujo de asistente de programación que invoque herramientas locales (ejecución de tests, búsqueda en repositorios) sin salir de la máquina.
- Investigación científica asistida: los resultados de GPQA (≈76 % en esta cuantización, ≈78 % en BF16) lo hacen útil para razonamiento sobre preguntas técnicas de química, física o biología en un entorno offline.
- Prototipado multimodal en portátiles Apple Silicon: la torre de visión sin cuantizar permite describir imágenes, extraer texto de capturas y responder preguntas sobre gráficos sin infraestructura cloud.
- Educación y tutoría personalizada: el modo de razonamiento con `reasoning_effort` configurable permite ajustar el nivel de detalle en explicaciones de matemáticas o programación.
- Análisis de registros y documentación técnica: la ventana de contexto grande y la capacidad de razonar multi-paso permiten resumir y correlacionar ficheros de log extensos.
- Evaluación y benchmarking local de modelos: el repositorio publica resultados deterministas (greedy) contra el profesor BF16, lo que lo convierte en una referencia reproducible para estudios de cuantización en MLX.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en local (SSD + RAM), los datos no salen del dispositivo.

## Benchmarks y rendimiento
Los datos disponibles corresponden a la evaluación `precisit_eval_v3` en modo determinista (greedy, `reasoning_effort="low"`, GPQA con 8192 tokens, MATH con 4096, HumanEval+ con 1536), ejecutada con `mlx 0.33.0` y `mlx-vlm 0.8.6`.

| Modelo | RAM cargada (SSD) | bpw en memoria | Tabla SSD | Descarga | KLD 32K | Top-1 | GPQA (198) | MATH L4–5 (120) | HumanEval+ (164) | Triad (482) | Tool-Call |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia upstream) | — | 16,00 | — | 105,84 GiB | 0,00000 | 100,00 % | 78,28 % (155) | 86,67 % (104) | 87,80 % (144) | 403/482 | 12/12 |
| precisit 6.85bpw-SSD (tier 48 GB) | 28,28 GiB | 6,85 | 6@32 | 45,42 GiB | 0,02780 | 93,63 % | 78,79 % (156) | 82,50 % (99) | 89,02 % (146) | 401/482 | 12/12 |
| precisit 3.78bpw-SSD (este modelo) | 15,63 GiB | 3,78 | 6@32 | 32,77 GiB | 0,20098 | 83,59 % | 75,76 % (150/198) | 83,33 % (100/120) | 87,20 % (143/164) | 393/482 | 12/12 |

Además, en la prueba de tokenizer se obtiene 20/20 en identidad de tokenizer. La tabla anterior está truncada en la información disponible; no se dispone de datos adicionales para completar otras filas de comparación.

## Requisitos de hardware
- **RAM residente cargada:** 15,63 GiB con el modo SSD-PLE (por defecto); aproximadamente 32,3 GiB si se activa el modo residente (tabla n-gram cargada completa en RAM).
- **VRAM / memoria unificada:** objetivo declarado de 24 GB o más en Apple Silicon. No se ha probado en un Mac de 24 GB; el pico a 128K (20,4 GiB) probablemente requiera aumentar el límite de memoria de GPU.
- **GPU recomendadas (Apple Silicon):** probado en Apple M6 de 32 GB (límite estándar de 24,96 GiB) y en Apple M5 Max de 128 GB. No está diseñado para GPUs NVIDIA/AMD por usar el formato MLX.
- **Muchas de consumo:** solo aplica a Macs Apple Silicon; no cabe en GPUs consumer de NVIDIA/AMD con MLX.
- **Opciones de despliegue:** `mlx-vlm` (requerido con soporte `qwen4_moe` y `ple_storage`), ejecución mediante `python -m mlx_vlm.generate`. En macOS puede requerirse `ulimit -n 4096` hasta que se publique la corrección de descriptores compartidos de mmap (mlx-vlm PR #3096).
- **Latencia y throughput estimados:**
  - Apple M6 32 GB: 49,1 tok/s a 1K (16,65 GiB), 23,3 tok/s a 64K (18,38 GiB), 15,4 tok/s a 128K (20,36 GiB, 0 swapouts).
  - Apple M5 Max 128 GB: 89,3 tok/s a 1K (16,79 GiB), 55,5 tok/s a 64K (18,47 GiB), 42,0 tok/s a 128K (20,41 GiB).
  - Arranque en frío: la primera respuesta tras un cold start puede ser un 12–24 % más lenta mientras la caché del sistema calienta los shards n-gram del SSD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Rendimiento relevante |
|---|---|---|---:|---|---|
| Qwen/Qwen4-35B-A3B (BF16 upstream) | 56,82B totales | 128K (según datos de evaluación) | apache-2.0 | safetensors BF16, 105,84 GiB | GPQA 78,28 %; MATH L4–5 86,67 %; HumanEval+ 87,80 % |
| precisit 6.85bpw-SSD | 56,82B totales (28,28 GiB residentes) | 128K (según datos de evaluación) | apache-2.0 | safetensors MLX, 45,42 GiB | GPQA 78,79 %; MATH L4–5 82,50 %; HumanEval+ 89,02 % |
| precisit 3.78bpw-SSD (este modelo) | 56,82B totales (15,63 GiB residentes) | 128K verificados | apache-2.0 | safetensors MLX, 32,77 GiB | GPQA 75,76 %; MATH L4–5 83,33 %; HumanEval+ 87,20 % |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- **Degradación respecto al BF16:** el KLD medio a 32K es 0,20098 y el top-1 es 83,59 %, frente a 0,02780 y 93,63 % en la versión 6.85bpw; hay pérdida medible de fidelidad en tareas sensibles, especialmente en GPQA (75,76 % frente a 78,28 % del BF16).
- **Dependencia de hardware exclusivo Apple Silicon:** formato MLX no ejecutable en GPUs NVIDIA/AMD; requiere `mlx-vlm` con soporte para `qwen4_moe` y `ple_storage` (verificado en `mlx 0.33.0` / `mlx-vlm 0.8.6`).
- **Arranque en frío:** las primeras respuestas tras un cold start son un 12–24 % más lentas mientras se calienta la caché del SSD.
- **Límite de descriptores en macOS:** puede ser necesario `ulimit -n 4096` hasta que se publique la corrección del PR #3096.
- **No probado en Mac de 24 GB:** el pico de 20,4 GiB a 128K probablemente exija aumentar el límite de memoria de GPU.
- **Idiomas no especificados:** la información disponible no detalla los idiomas soportados ni su cobertura; no debe asumirse un rendimiento multilingüe uniforme.
- **Riesgo de alucinación:** no cuantificado en la información; el modelo base es un LLM multimodal, con riesgo habitual en tareas abiertas.
- **Sesgos:** no se documentan sesgos conocidos en la información proporcionada.
- **Licencia:** apache-2.0; no constan restricciones adicionales en la información disponible.
- **Tabla n-gram en SSD:** requiere almacenamiento NVMe con lectura aleatoria eficiente; el rendimiento depende de la velocidad del disco ante accesos no cacheados.
- **Evaluaciones limitadas:** los resultados provienen de un subconjunto (`precisit_eval_v3`, 482 preguntas) en modo greedy; no sustituyen a una evaluación exhaustiva por dominio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: no disponible en la información proporcionada (se menciona el PR #3096 sin URL)
- Paper / blog adicionales: no disponibles en la información proporcionada
