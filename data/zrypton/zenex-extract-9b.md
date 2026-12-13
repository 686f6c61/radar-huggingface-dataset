# zrypton/Zenex-extract-9b

## Resumen

Zenex-extract-9b es un modelo de lenguaje de 8.953.803.264 parámetros (8,95B) desarrollado por el usuario zrypton, obtenido mediante fine-tuning supervisado del modelo base Qwen/Qwen3.5-9B. Está especializado en una única tarea: la extracción estructurada de datos conforme a esquemas JSON (JSON Schema) a partir de documentos ruidosos, densos y de contexto largo, incluyendo estructuras anidadas con profundidad igual o superior a tres, estados financieros, facturas con múltiples tramos, hilos de correo con revisiones sucesivas, transcripciones de llamadas y casos estrictos de abstención mediante `null`.

El modelo se presentó para el denominado Interfaze System One Extraction Challenge y emplea una estrategia de "extracción de sistema uno": genera directamente JSON compacto conforme al esquema, con etiquetas think vacías, evitando cadenas de razonamiento largas para minimizar la latencia y el consumo de tokens. La arquitectura subyacente es `Qwen3_5ForCausalLM` (tipo `qwen3_5_text`), un transformer híbrido que combina atención agrupada (GQA) con Gated DeltaNet, con una longitud de contexto nativa de 262.144 tokens.

Su relevancia radica en que aborda un problema práctico muy concreto de los pipelines de datos en producción: convertir documentos no estructurados en salidas JSON estrictamente válidas y verificables, con especial énfasis en la distinción entre valores ausentes (`null`) y valores distractores, y en el cumplimiento de esquemas anidados. La licencia Apache 2.0 y el formato BF16 en safetensors facilitan su despliegue en infraestructura propia con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (tipo `qwen3_5_text`), transformer híbrido GQA + Gated DeltaNet |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens nativos; probado hasta 65.536 en vLLM BF16 |
| Tipos de cuantizacion | no disponible (el autor solo publica BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en BF16 (4 shards, 17,91 GB, 427 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), un transformer híbrido que intercala bloques de atención completa con GQA y bloques de atención lineal basados en Gated DeltaNet, lo que permite manejar ventanas de contexto muy largas con un coste computacional contenido. Sobre esta base se aplicó un fine-tuning LoRA en BF16 de rango 32 y alpha 64, con dropout 0,05, sobre las doce tipos de proyección (q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, in_proj_b, in_proj_a, out_proj, gate_proj, up_proj y down_proj), abarcando tanto los bloques de atención completa como los de atención lineal y los MLP. Esto supone 86.556.672 parámetros entrenables (0,9574 % del total).

El entrenamiento empleó enmascaramiento estricto de pérdida solo en el turno del asistente (los tokens de sistema y usuario se enmascaran a -100), batch efectivo de 8 (micro-batch 4 y acumulación de gradiente 2), programación coseno con lr 7e-5, warmup ratio 0,05 y weight decay 0,01, durante 1,0 época (150 pasos de optimizador) sobre una NVIDIA H200 en 677,66 segundos con un pico de 72,43 GiB de VRAM y cero fallbacks por OOM. La pérdida de validación descendió de 0,45485 en el paso 0 a 0,06317 en el paso 75 y a 0,04944 en el paso 150 (mejor checkpoint).

Los datos de entrenamiento consisten en 1.200 ejemplos de entrenamiento y 100 de validación. El 87,5 % proviene del split `train` de `interfaze-ai/sob` (configuración `default`), con aproximadamente un 75 % de ejemplos de profundidad "hard" (igual o superior a 3, incluyendo arrays de objetos) y un 25 % de dificultad media, formateados con etiquetas think vacías para emitir JSON compacto directamente (media de 116,8 tokens de finalización). El 12,5 % restante son 150 ejemplos sintéticos verificados programáticamente que cubren aritmética tabular densa, conflictos entre revisiones, uso exacto de mayúsculas en enumeraciones y trampas de abstención con `null` incrustado, con trazas think compactas de hasta 115 tokens. El autor declara una garantía de cero filtraciones: los 130 registros de `interfaze-ai/system-one-extraction` se mantuvieron completamente fuera del entrenamiento, y los splits `test`, `image` y `audio` de `interfaze-ai/sob` se excluyeron estrictamente. Tras el entrenamiento, el adaptador se fusionó con `merge_and_unload()` en BF16 sobre CPU y se eliminaron los tensores no utilizados `model.visual.*` (456,0M) y `mtp.*` (243,3M), verificando la integridad del checkpoint con `Qwen3_5ForCausalLM` y `Qwen3_5Tokenizer`.

## Capacidades

- Extracción estructurada conforme a JSON Schema a partir de documentos ruidosos, densos y de contexto largo.
- Manejo de objetos y arrays profundamente anidados (profundidad igual o superior a 3).
- Extracción de datos de estados financieros, facturas con múltiples tramos, hilos de correo con revisiones sucesivas y transcripciones de llamadas.
- Abstención estricta mediante `null` en casos de valores ausentes, distinguiéndolos de `0` o de distractores cercanos.
- Respeto exacto de mayúsculas en enumeraciones (enum casing).
- Aritmética tabular densa y resolución de conflictos entre revisiones de un mismo documento.
- Generación de JSON compacto con etiquetas think vacías, orientada a baja latencia y sin inflación del presupuesto de tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Capacidades de visión o audio: no disponibles (el modelo es de texto puro; los tensores visuales fueron eliminados del checkpoint).

## Casos de uso

- Extracción de datos de facturas en pipelines contables: el modelo recibe el texto de facturas con múltiples tramos y devuelve JSON conforme a un esquema con arrays de líneas de detalle y totales, aprovechando su entrenamiento específico en aritmética tabular y estructuras anidadas.
- Procesamiento de estados financieros: convierte tablas financieras densas en objetos JSON normalizados, manejando profundidad de anidamiento elevada y distinguiendo partidas ausentes (`null`) de partidas con valor cero.
- Normalización de hilos de correo con revisiones: extrae el estado final de campos que han sido revisados varias veces a lo largo de una cadena de mensajes, resolviendo conflictos entre revisiones tal y como se entrenó con los ejemplos sintéticos de conflictos.
- Análisis de transcripciones de llamadas: extrae entidades, acuerdos y campos estructurados de transcripciones largas, apoyándose en la ventana de contexto nativa de 262.144 tokens para procesar conversaciones extensas sin truncamiento.
- Enriquecimiento de documentos en pipelines de datos: integrado como paso de extracción en procesos ETL, convierte documentos no estructurados en registros JSON validables contra un esquema Draft-07 antes de insertarlos en una base de datos.
- Cumplimiento y auditoría documental: extrae campos obligatorios de contratos o formularios y devuelve `null` explícito cuando un dato no está presente, lo que facilita la verificación automática de completitud sin falsos positivos.
- Despliegue de baja latencia en producción: al emitir JSON directo con etiquetas think vacías y una media de 116,8 tokens de finalización, encaja en servicios de extracción en tiempo casi real servidos con vLLM en BF16.

## Benchmarks y rendimiento

El autor no publicó una evaluación del checkpoint final (E4) sobre el conjunto de referencia retenido `primary_115`; solo reporta las métricas de entrenamiento y validación (`val_loss` de 0,45485 a 0,04944) y las comprobaciones de integridad del checkpoint. Sin embargo, sí se documenta la progresión de iteraciones anteriores del mismo pipeline evaluadas sobre los 115 registros retenidos no pertenecientes a SOB (`interfaze-ai/system-one-extraction`, `layout != "ami"`) en una NVIDIA RTX PRO 6000 Blackwell con BF16, vLLM y `max_model_len=65536`:

| Checkpoint | Receta | JSON parse | Draft-07 válido | Strict EM | Micro leaf EM | Computed EM | Direct EM | Null F1 | Latencia media / p95 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| E0 (base A2) | Qwen3.5-9B zero-shot (no thinking) | 99,13 % | 97,39 % | 2,61 % | 60,84 % | 49,63 % | 91,59 % | 85,39 % | 3,04 s / 6,72 s |
| E1 (v1) | 900 sintéticos CoT conciso (r=16, 2 épocas) | 100,00 % | 99,13 % | 9,57 % | 68,64 % | 61,64 % | 88,59 % | 68,46 % | 10,81 s / 20,17 s |
| E2b (r=32) | 1.800 sintéticos dirigidos a errores (r=32, 1,5 épocas) | 100,00 % | 99,13 % | 21,74 % | 71,68 % | 63,96 % | 93,69 % | 84,88 % | 15,01 s / 29,11 s |
| E3 (fast) | 50 % SOB train + 50 % E2 comprimido (r=32, 1 época) | 99,13 % | 97,39 % | 10,43 % | 64,98 % | 55,64 % | 91,59 % | 83,33 % | 9,17 s / 14,26 s |
| E4 (este modelo) | 87,5 % SOB train (think vacío) + 12,5 % E2 (r=32, 1 época) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | `val_loss=0,04944` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 17,91 GB en disco; en inferencia BF16 se requiere aproximadamente esa cifra más el espacio para caché KV y overhead del runtime. El entrenamiento del adaptador LoRA alcanzó un pico de 72,43 GiB en una H200.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), NVIDIA RTX PRO 6000 Blackwell (usada en las evaluaciones intermedias), A100 de 80 GB o H100 para despliegues con contexto muy largo.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM (por ejemplo, RTX 4090) para inferencia BF16 con contexto moderado; con contextos cercanos a 65.536 tokens la caché KV puede exceder esa cifra.
- Opciones de despliegue: vLLM es la opción recomendada por el autor (servir directamente en BF16 sin `--language-model-only`); al ser un `Qwen3_5ForCausalLM` de texto puro también es compatible con transformers. No se documentan opciones GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: en las iteraciones intermedias evaluadas con vLLM BF16 y `max_model_len=65536` sobre RTX PRO 6000 Blackwell, las latencias medias oscilaron entre 3,04 s y 15,01 s, con p95 entre 6,72 s y 29,11 s. El modelo final está diseñado para una latencia inferior a 10 s de extremo a extremo gracias a sus 116,8 tokens medios de finalización, aunque no se publican mediciones directas de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenex-extract-9b | 8,95B | 262.144 tokens nativos | Extracción JSON Schema, sistema uno | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en la información proporcionada | Modelo generalista de texto | no disponible en la información proporcionada | Hugging Face |
| Iteraciones E1/E2b/E3 del mismo pipeline | ~9B | 65.536 tokens probados | Extracción con trazas think más largas | Apache 2.0 (según el pipeline) | No publicadas como checkpoints independientes |

No se dispone de datos de benchmarks comparativos frente a otros modelos de extracción estructurada en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al de modelos multilingües.
- Es un modelo de texto puro: los tensores visuales y de predicción multi-token (`mtp.*`) fueron eliminados, por lo que no admite entradas de imagen ni audio.
- No se ha evaluado el checkpoint final sobre el conjunto de referencia retenido `primary_115`; las métricas publicadas corresponden a iteraciones anteriores del pipeline, por lo que el rendimiento real del modelo final debe validarse en el caso de uso concreto.
- Riesgo de alucinación inherente a los modelos generativos: aunque el entrenamiento enfatiza la abstención con `null`, no se garantiza que el modelo nunca invente valores en documentos ambiguos.
- La especialización estrecha en extracción estructurada implica que su rendimiento en tareas generales de conversación, razonamiento abierto o generación creativa puede ser inferior al del modelo base Qwen3.5-9B.
- El tamaño del repositorio (71,7 GB) excede ampliamente el peso de los safetensors BF16 (17,91 GB), lo que sugiere la presencia de artefactos adicionales; conviene revisar los archivos antes de descargar el repositorio completo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor no documenta garantías de exactitud ni soporte; para producción conviene validar las salidas contra el esquema JSON con un validador Draft-07 independiente.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware limitado requiere generarlas por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrypton/Zenex-extract-9b
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento principal: https://huggingface.co/datasets/interfaze-ai/sob
- Dataset de referencia retenido: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
