# rishabh0631/qwen3.5-9b-sob-grpo

## Resumen

Qwen3.5-9B SOB es un ajuste fino supervisado con GRPO (Group Relative Policy Optimization) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario rishabh0631. Su propósito es especializarse en extracción de salida estructurada (structured output extraction): convertir texto, imágenes y audio en JSON que cumpla un esquema predefinido. El modelo se ha evaluado sobre el Interfaze Structured Output Benchmark (SOB) con 5.324 registros de test no vistos, y declara un 89,77% en la métrica agregada de siete indicadores, por encima de referencias como GPT-5.4 (87,00%) o Gemini-3.1-Pro (86,90%) según los datos autoinformados del autor.

El modelo conserva la arquitectura multimodal del Qwen3.5-9B original (pipeline image-text-to-text), con 9.409.813.744 parámetros totales en pesos safetensors BF16 y un tamaño de repositorio de 18,8 GB. La ventana de contexto operativa en el ejemplo de despliegue con vLLM es de 32.768 tokens. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque la extracción fiable de JSON a partir de documentos heterogéneos (texto, imágenes de documentos, transcripciones de audio) es una pieza crítica en pipelines de agentes y automatización, y este checkpoint demuestra que un modelo de 9B ajustado específicamente puede competir con modelos propietarios mucho mayores en esa tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (max_model_len en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de texto e imagen (y, según los resultados reportados, también audio). Sobre esa base se aplica un ajuste fino supervisado (SFT) seguido de GRPO, una variante de optimización por refuerzo con ventajas relativas de grupo que no requiere un modelo crítico separado. Los pesos publicados son los fusionados en BF16.

El entrenamiento está orientado a una única tarea: dada una entrada multimodal y un esquema, producir JSON válido y fiel a los valores del origen. La model card indica que las divisiones de test del benchmark SOB nunca se tocaron durante el entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO más allá de la mención a GRPO. La evaluación se realizó con el runner oficial InterfazeAI/sob y `enable_thinking=False`, es decir, sin modo de razonamiento extendido.

## Capacidades

- Extracción de JSON estructurado a partir de texto libre, con un 99,90% de JSON válido en la partición de texto del benchmark SOB.
- Procesamiento de imágenes de documentos (evaluado sobre olmOCR-bench), con un 76,61% en la métrica agregada de esa modalidad.
- Procesamiento de audio (evaluado sobre reuniones AMI), con un 58,20% agregado y solo un 21,05% de precisión de valores, lo que indica una capacidad de audio claramente más débil.
- Generación conversacional y text-generation genérica, heredada del modelo base.
- Soporte de plantilla de chat con roles system/user/assistant y control explícito de modo thinking mediante `enable_thinking=False`.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta comportamiento agéntico multi-paso ni modo thinking activado en la evaluación.

## Casos de uso

- Extracción de campos de facturas y albaranes: a partir de una imagen del documento y un esquema JSON de campos (NIF, base imponible, IVA, total), el modelo devuelve el JSON relleno; su 76,61% agregado en la modalidad de imagen lo hace viable para documentos con estructura predecible y revisión humana posterior.
- Enriquecimiento de registros de CRM desde correos: dado el cuerpo de un correo en texto y un esquema de contacto, el modelo extrae nombre, empresa, cargo y teléfono con alta tasa de JSON válido (99,90% en texto), lo que simplifica el parseo en producción.
- Normalización de respuestas de formularios: convertir texto libre de encuestas o tickets en JSON conforme a un esquema fijo, aprovechando la fidelidad del 91,42% en la partición de texto para minimizar valores inventados.
- Extracción de entidades de documentación técnica: procesar páginas de manuales o especificaciones y devolver tablas de parámetros en JSON, útil en pipelines de ingesta documental.
- Preprocesado para agentes: usar el modelo como primer paso de un pipeline agéntico que necesita datos estructurados antes de invocar herramientas; su salida JSON válida reduce errores de parseo en el orquestador.
- Transcripción estructurada de reuniones: con la cautela de su bajo rendimiento en audio (21,05% de precisión de valores), puede emplearse para extraer acuerdos y asistentes de grabaciones AMI en flujos con verificación humana.
- Generación de datasets sintéticos etiquetados: al devolver JSON fiel al origen, sirve para anotar corpus de texto con esquemas predefinidos de forma semiautomática.

## Benchmarks y rendimiento

Resultados autoinformados con el runner oficial InterfazeAI/sob, `enable_thinking=False`, sobre 5.324 registros de test no vistos (métrica agregada de siete indicadores):

| Modelo | Overall (7 métricas) | Value Acc | Faithfulness | Valid JSON | Perfect (TI) |
|---|---:|---:|---:|---:|---:|
| rishabh0631/qwen3.5-9b-sob-grpo (9B) | 89,77% | 84,48% | 89,81% | 99,68% | 57,27% |
| rishabh0631/qwen3.5-4b-sob-grpo (4B) | 89,40% | 84,00% | 89,36% | 99,57% | 56,06% |
| GPT-5.4 (#1 del leaderboard público) | 87,00% | 79,80% | 86,90% | 99,30% | 46,90% |
| Gemini-3.1-Pro (#2) | 86,90% | 82,00% | 87,60% | 96,60% | 54,20% |
| Interfaze-1.1-Lite (#3) | 86,90% | 81,50% | 87,50% | 97,20% | 51,60% |
| Qwen/Qwen3.5-4B (base, 0-shot) | 84,07% | 76,75% | 83,32% | 96,26% | 45,33% |

Desglose por modalidad:

| Modalidad (n) | Overall | Value Acc | Valid JSON | Faithfulness | Perfect |
|---|---:|---:|---:|---:|---:|
| Texto (n=5.000, HotpotQA) | 90,86% | 86,90% | 99,90% | 91,42% | 59,24% |
| Imagen (n=209, olmOCR-bench) | 76,61% | 61,49% | no disponible | no disponible | no disponible |
| Audio (n=115, AMI meetings) | 58,20% | 21,05% | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos, más KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 10-12 GB de VRAM; en 4 bits, alrededor de 6-8 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto reducido, y en RTX 3090/4080 con cuantización.
- Opciones de despliegue: vLLM (ejemplo oficial con `max_model_len=32768`), transformers; llama.cpp/Ollama no están documentados para esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall SOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-sob-grpo | 9,4B | 32.768 | 89,77% | Apache 2.0 | Hugging Face |
| qwen3.5-4b-sob-grpo | ~4B | no disponible | 89,40% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 84,07% | Apache 2.0 | Hugging Face |
| GPT-5.4 | no disponible | no disponible | 87,00% | propietaria | API |
| Gemini-3.1-Pro | no disponible | no disponible | 86,90% | propietaria | API |

## Limitaciones y advertencias

- Los resultados son autoinformados por el autor; no hay verificación independiente en la información disponible.
- El rendimiento en audio es muy bajo (21,05% de precisión de valores), por lo que no es apto para extracción estructurada fiable desde audio sin revisión humana.
- El rendimiento en imagen (61,49% de precisión de valores) está muy por debajo del de texto; conviene validar con documentos representativos antes de producción.
- El modelo está especializado en extracción JSON; su uso como modelo conversacional general puede degradar respecto al base Qwen3.5-9B.
- No se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con datos web, es probable que herede sesgos de idioma y cultura; no hay información específica.
- Riesgo de alucinación en valores no presentes en el origen: la fidelidad del 91,42% en texto implica que aproximadamente 1 de cada 12 valores puede no estar respaldado por la fuente.
- Idiomas soportados no documentados; la evaluación se centra en HotpotQA, olmOCR-bench y AMI, predominantemente en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-9b-sob-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B del mismo autor: https://huggingface.co/rishabh0631/qwen3.5-4b-sob-grpo
- Leaderboard del benchmark SOB: https://interfaze.ai/leaderboards/structured-output-benchmark
- Runner oficial del benchmark: https://github.com/InterfazeAI/sob
