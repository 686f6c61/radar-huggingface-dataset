# OPENZEKA/OpenZeka-Bilge-9B-V1.0

## Resumen

OpenZeka-Bilge-9B-V1.0 es un modelo de lenguaje de 9.031 millones de parámetros desarrollado por OpenZeka mediante ajuste fino (fine-tune) del modelo base BILGEM-AI/Bilge-9B-base, creado por TÜBİTAK BİLGEM. Está orientado a conversación, seguimiento de instrucciones y razonamiento, con prioridad clara por el turco (proporción aproximada TR:EN de 4:1) y soporte secundario de inglés. Se distribuye en formato safetensors con pesos en BF16 y licencia bilge-community-1.0.

El modelo emplea la arquitectura Qwen3 y se ofrece en dos modos de funcionamiento: chat directo por defecto y un modo opcional de razonamiento con etiquetas think activable mediante `enable_thinking=true`. La longitud de contexto de servicio es de 16.000 tokens (entrenado a 16K, aunque el modelo base tiene una ventana teórica de 40K sin entrenamiento específico de contexto largo). Es relevante porque cubre el hueco de modelos abiertos con buen rendimiento en turco y capacidad de razonamiento explícito, aunque en esta versión V1.0 no incluye tool calling, que está planificado para la versión V2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.000 tokens en servicio (entrenamiento 16K; base teórica 40K sin entrenamiento long-context) |
| Tipos de cuantizacion | BF16 (principal); existe variante FP8 (OpenZeka-Bilge-9B-V1.0-FP8, cuantización ModelOpt FP8) |
| Idiomas soportados | Turco (tr) e inglés (en), con prioridad turca TR:EN ≈ 4:1 |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (transformers); tamaño del repo 18,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de 9B parámetros, y ha sido obtenido por ajuste fino supervisado del modelo base BILGEM-AI/Bilge-9B-base de TÜBİTAK BİLGEM. El entrenamiento se realizó con un enfoque bilingüe turco-inglés con predominio del turco (proporción aproximada 4:1) y una ventana de contexto de 16.000 tokens. No se ha realizado entrenamiento específico de contexto largo, por lo que la ventana teórica de 40K del modelo base no debe asumirse operativa.

El formato de conversación es ChatML estándar (mensajes system/user/assistant), ignorando mensajes de sistema vacíos. El modelo incorpora un modo de razonamiento opcional que genera etiquetas think cuando se activa `enable_thinking=true`. La configuración de generación embebida recomienda `repetition_penalty=1.0`, ya que valores de 1.1 o superiores degradan la generación del token EOS (`<|im_end|>`) y la estructura morfológica del turco. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en turco e inglés.
- Seguimiento de instrucciones (instruct) con plantilla ChatML.
- Modo de razonamiento opcional con etiquetas think (`enable_thinking=true`), útil para problemas matemáticos y de lógica paso a paso.
- Razonamiento matemático básico e intermedio (evaluado en GSM8K).
- Comprensión lectora y sentido común (evaluado en ARC, HellaSwag, PIQA).
- Capacidades multilingües centradas en turco, con inglés como segundo idioma.
- Detención fiable con EOS (`<|im_end|>`) cuando se usa `repetition_penalty=1.0`.
- No soporta tool calling ni function calling en esta versión V1.0 (planificado para V2.0).
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con hasta 16.000 tokens de contexto, adecuado para historiales de chat extensos y consultas en turco con matices morfológicos.
- Asistentes de razonamiento paso a paso: activando el modo think, puede resolver problemas matemáticos o de lógica mostrando el proceso intermedio, útil en herramientas educativas.
- Generación de contenido en turco: redacción de textos, resúmenes y traducción turco-inglés aprovechando su proporción de entrenamiento 4:1 hacia el turco.
- Chatbots de dominio público en Turquía: su licencia comunitaria y su enfoque en turco lo hacen adecuado para servicios locales que requieren fluidez nativa.
- Evaluación comparativa de modelos turcos: sirve como referencia para investigaciones sobre modelos abiertos en lenguas de recursos medios.
- Sistemas de preguntas y respuestas sobre documentos: con 16K de contexto puede procesar documentos largos en turco e inglés para extracción de información.
- Prototipado de agentes conversacionales sin tool calling: útil en flujos donde solo se requiere diálogo y razonamiento, no invocación de herramientas.

## Benchmarks y rendimiento

Resultados de lm-evaluation-harness 0.4.13 con conjuntos de test completos, BF16 y `repetition_penalty=1.0`:

| Benchmark | n | Shot | Metrica | Raw/completion | Chat |
|---|---:|---:|---|---:|---:|
| ARC-Challenge | 1.172 | 0 | acc_norm | 49,66 ± 1,46 | 40,96 ± 1,44 |
| GSM8K | 1.319 | 5 | strict / flexible | 51,78 / 55,27 | 48,67 / 53,90 |
| HellaSwag | 10.042 | 0 | acc_norm | 68,01 ± 0,47 | 60,88 ± 0,49 |
| PIQA | 1.838 | 0 | acc_norm | 76,44 ± 0,99 | 75,24 ± 1,01 |
| Global-MMLU-TR | 14.042 | 0 | acc | 51,08 ± 0,41 | 37,89 ± 0,40 |

Media de 4 tareas (ARC, GSM8K strict, HellaSwag, Global-MMLU-TR): 55,13 (56,01 con GSM8K flexible). Media de 5 tareas (+PIQA): 59,39.

Comparativa en conjuntos oficiales turcos de BILGEM:

| Modelo | ARC-Challenge-TR | GSM8K-TR | HellaSwag-TR | PIQA-TR |
|---|---:|---:|---:|---:|
| Bilge-9B-Base oficial (protocolo base) | 54,35 | 51,48 | 58,40 | 72,91 |
| OpenZeka-Bilge-9B-V1.0 | no disponible (dato truncado en la información) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB (9B parámetros × 2 bytes + overhead de activaciones y KV cache).
- VRAM estimada en FP8: aproximadamente 9-11 GB (variante OpenZeka-Bilge-9B-V1.0-FP8).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto de 16K.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en GPUs de 12-16 GB sería necesario cuantizar a FP8 o inferior.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--max-model-len 16384` y `--gpu-memory-utilization 0.55`), transformers, text-generation-inference (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenZeka-Bilge-9B-V1.0 | 9B | 16K | bilge-community-1.0 | Hugging Face |
| Bilge-9B-Base (BILGEM-AI) | 9B | 40K teórico | no disponible | Hugging Face |
| Qwen3 (familia base) | variable | variable | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la información proporcionada. La única comparación disponible es frente al modelo base Bilge-9B-Base en conjuntos turcos oficiales, cuyos resultados del fine-tune aparecen truncados en la información.

## Limitaciones y advertencias

- No soporta tool calling ni function calling en V1.0; no debe usarse en pipelines que requieran invocación de herramientas.
- La ventana de contexto efectiva es de 16K tokens; no asumir 40K aunque el modelo base lo indique teóricamente.
- `repetition_penalty` debe ser 1.0; valores ≥1.1 rompen la generación de EOS y la morfología turca.
- El modo de razonamiento es más lento y puede truncarse con `max_tokens` bajos.
- Riesgo de alucinación inherente a modelos de 9B; no se han publicado evaluaciones de sesgo.
- Licencia bilge-community-1.0: revisar términos de uso comercial antes de desplegar en producción.
- No es una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; el autor lo declara explícitamente.
- El modelo se creó el 23 de diciembre de 2026 y no tiene descargas ni likes registrados, por lo que carece de validación comunitaria.
- Sin capacidades multimodales (visión, audio).

## Enlaces

- Hugging Face: https://huggingface.co/OPENZEKA/OpenZeka-Bilge-9B-V1.0
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
