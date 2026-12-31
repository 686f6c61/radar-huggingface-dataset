# SkipFloInc/Skippy-Jr-4B

## Resumen
Skippy-Jr-4B es un modelo de razonamiento de 4,37B parámetros desarrollado por SkipFlo Inc., una empresa estadounidense de ingeniería de IA. Emplea una arquitectura híbrida de transformer recurrente ("looped transformer") con profundidad elástica: un mismo conjunto de pesos permite ejecutar entre 56 y 128 capas efectivas según el número de iteraciones del núcleo recurrente (K de 1 a 4), además de una ventana de contexto nativa de 262.144 tokens. El modelo está orientado a generación de texto y razonamiento matemático y científico de nivel avanzado, y se distribuye como pesos abiertos bajo OpenMDW-1.1.

Su relevancia radica en que propone escalar la profundidad de razonamiento en tiempo de inferencia sin aumentar el número de parámetros, manteniendo el coste de un modelo de ~4B en una sola GPU. La model card incluye código PyTorch independiente (`modeling_skippy_jr.py`) y soporte de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 56 subcapas con linear-attention (3-Householder Gated DeltaProduct), Grouped-Query Full Attention y MLP `relu²`; núcleo recurrente compartido de 24 subcapas |
| Parametros totales | 4.367.982.144 (4,37B) |
| Parametros activos | No aplica (no es MoE); profundidad efectiva variable de 56 a 128 capas según K |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 y weight-only INT8 (`W8A16: int8_per_channel_weight_only`); la model card desaconseja FP8 dinámico `W8A8` sobre MLP `relu²` |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license_name: openmdw-1.1) |
| Formato de pesos | safetensors (repo de 8,8 GB; pipeline text-generation; custom_code) |

## Arquitectura y entrenamiento
La arquitectura se estructura en tres bloques: un bloque de entrada `I` de 14 subcapas (L0–L13), un núcleo recurrente compartido `R_θ` de 24 subcapas (L14–L37) y un bloque de salida `O` de 18 subcapas (L38–L55). El número de visitas del núcleo recurrente por token es variable (K), lo que da una profundidad efectiva `D_eff(K) = 32 + 24K`: 56 capas con K=1, 80 con K=2, 104 con K=3 y 128 con K=4. De las 56 subcapas, 23 son GDP (Gated DeltaProduct), 8 son Full Attention y 25 son MLP con activación `relu²`.

El mecanismo recurrente añade un ancla de entrada multimodal `h_in`, una "entry seam" condicionada al número de iteración con FiLM, una subespacio residual condicionado de 384 canales y una revisión de estado tipo Adaptive-Delta (`s_i = s_{i-1} + β̂_i(s̃_i, c_i) ⊙ (r_i − s_{i-1})`). El enrutamiento de número de bucles (`K ∈ {1,2,3,4}`) puede fijarse por petición o delegarse a un enrutador intrínseco `Auto-K*` con excursión en Loop-1.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO; esa información no está disponible.

## Capacidades
- Generación de texto en inglés, orientada a conversación y a tareas de razonamiento largo.
- Razonamiento matemático y científico: la evaluación reportada cubre AIME 2025/2026, GPQA Diamond, HMMT y MATH-500.
- Generación de código: la model card reporta resultados en EvalPlus MBPP+.
- Razonamiento de profundidad ajustable mediante el conteo de bucles K (1 a 4).
- Gestión de contexto de 262.144 tokens nativos, útil para razonamiento de largo horizonte.
- Modo de razonamiento con etiquetas think según la model card; la documentación advierte de que el parseo debe respetar `skip_special_tokens=false` para no degradar el razonamiento.
- No se documenta soporte explícito de tool calling / function calling, ni capacidades multimodales en este checkpoint (existe un modelo complementario `Skippy-Jr-4B-VL`).

## Casos de uso
- Resolución de problemas matemáticos de nivel de competición: fijar K=4 para aprovechar la profundidad efectiva de 128 capas en problemas de AIME/MATH. La model card reporta hasta 96,7% en AIME 2025 con K=4.
- Asistencia a investigación científica: usar el contexto de 262.144 tokens para analizar documentos largos y responder preguntas de nivel de posgrado (GPQA Diamond), manteniendo K alto para razonamiento profundo.
- Generación de código en entornos con presupuesto de GPU limitado: el modelo cabe en una sola GPU con cuantización INT8 y se puede servir con vLLM.
- Evaluación de profundidad adaptativa: emplear el enrutador `Auto-K*` para ajustar dinámicamente el coste de cómputo por petición, usando K bajo en consultas simples y K alto en razonamiento complejo.
- Laboratorios de investigación sobre looped transformers: la inclusión de `modeling_skippy_jr.py` permite inspeccionar, adaptar y hacer fine-tuning del modelo sin dependencias privadas.
- Aplicaciones en edge-AI o equipos independientes con una sola GPU, aprovechando la huella de 4,37B parámetros y el soporte de cuantización INT8.

## Benchmarks y rendimiento

| Benchmark | K=1 (56L) | K=4 (128L) | Notas |
|---|---:|---:|---|
| AIME 2025 | 46,7% | 96,7% | 29/30 · T=0,6 |
| AIME 2026 | — | 96,7% | 29/30 · T=1,0 |
| GPQA Diamond | 63,1% | 75,8% | 125/198 (K=1, T=1,0); 150/198 (K=4, T=0,6) |
| MATH-500 | 85,0% | 87,8% | 439/500 · T=0,6 (Auto-K*: 87,4%) |
| HMMT Feb 2025 | 33,3% | 83,3% | 25/30 · T=0,7 |
| EvalPlus MBPP+ | 74,3% | 79,4% | 300/378 · T=0,6 |

Las mediciones se realizaron con BF16, ventana nativa de 256K, sin herramientas externas, `presence_penalty=0.0`, `repetition_penalty=1.0` y `skip_special_tokens=false`.

## Requisitos de hardware
- VRAM estimada: el repo mide 8,8 GB en BF16; la cuantización weight-only INT8 (`W8A16`) reduce el tamaño de pesos a aproximadamente la mitad (sin cifra oficial en la documentación disponible). Con 262.144 tokens de contexto, el coste de KV cache puede ser elevado y no está cuantificado en la model card.
- GPU recomendadas: la model card menciona el despliegue con vLLM en Linux + NVIDIA CUDA, sin listar modelos concretos. No se especifican GPU recomendadas (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no se especifica. Por tamaño de pesos (4,37B) podría caber en GPU de consumo, pero la información disponible no lo confirma.
- Opciones de despliegue: vLLM nativo (Linux + NVIDIA CUDA); carga en PyTorch puro mediante `modeling_skippy_jr.py`. No se documenta configuración para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada. No se ha documentado disponibilidad y rendimiento de alternativas en la model card ni en los metadatos; por tanto, la comparativa es no disponible.

## Limitaciones y advertencias
- Sensibilidad a parámetros de muestreo: usar `presence_penalty` distinto de 0 o eliminar tokens especiales antes de extraer contenido de las etiquetas think degrada el razonamiento matemático de largo horizonte en más de 15 puntos, según la model card. Para razonamiento debe servirse con `presence_penalty=0.0`, `repetition_penalty=1.0` y `skip_special_tokens=false` (o un parser de razonamiento dedicado).
- Idiomas: solo inglés documentado; no se anuncia soporte multilingüe.
- Cuantización: no usar FP8 `W8A8` dinámico sobre MLP `relu²`; se recomienda BF16 o W8A16.
- Licencia: OpenMDW-1.1; debe revisarse el archivo `LICENSE` y `NOTICE` incluidos para restricciones concretas de uso comercial.
- Despliegue: vLLM documentado únicamente para Linux + NVIDIA CUDA; no hay soporte documentado para otros backends o hardware.
- Riesgo de alucinación y sesgos: no se documenta en la información disponible.
- El modelo requiere código de arquitectura personalizado (`custom_code`); utilidades estándar de transformers pueden no soportarlo sin `modeling_skippy_jr.py`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SkipFloInc/Skippy-Jr-4B
- Modelo multimodal companion: https://huggingface.co/SkipFloInc/Skippy-Jr-4B-VL (referenciado en la model card; no se dispone de URL directa confirmada por la búsqueda)
- Web de SkipFlo: https://skipflo.com
