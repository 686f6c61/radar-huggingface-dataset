# onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Balanced-GGUF es una cuantización GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario onemunanoyo. Se trata de una variante "abliterated" (eliminación de la dirección de rechazo en el espacio de activaciones) orientada a reducir las negativas del modelo base ante peticiones consideradas dañinas, manteniendo al mismo tiempo una deriva mínima respecto al modelo original. El resultado es un modelo multimodal de tipo image-text-to-text, con arquitectura MoE, 26.070.390.272 parámetros totales y licencia Apache 2.0.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: cuantizaciones dinámicas de Unsloth (UD), preservación de la asignación de tipos por tensor (BF16, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_NL, NVFP4, MXFP4, Q2_0) y una evaluación cuantitativa explícita de la deriva introducida (KLD de 0,06186 y PPL de 1,0462x sobre UD-Q8_K_XL). El autor reporta una reducción de los rechazos en inglés de alta effort del 25,0% (10/40 en la v1) al 2,5% (1/40), con una tasa de sobre-rechazo en XSTest Safe del 0,8%.

El modelo está pensado para investigación, red-teaming y evaluación de alineación, no para despliegue comercial sin revisión legal. Los idiomas declarados son inglés y japonés, y el pipeline es image-text-to-text, por lo que incluye un proyector de visión (mmproj-BF16.gguf) que se distribuye sin modificar respecto al repositorio de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) según tag `moe`; transformer multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL (con `--skip-qtypes Q2_0`); tipos por tensor: BF16, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_NL, NVFP4, MXFP4, Q2_0 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (más proyector de visión `mmproj-BF16.gguf`); checksums en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE (etiquetada como `moe` y `inkling2_loop` en los tags), con pipeline multimodal image-text-to-text. La información disponible no detalla el número de expertos, la proporción de parámetros activos ni la composición exacta del dataset de entrenamiento original. Tampoco se especifican el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO en el modelo base.

La intervención de abliteration se aplica "in-place" sobre las cuantizaciones dinámicas de Unsloth (unsloth/Inkling-2-Mini-GGUF), preservando la asignación de tipos por tensor y las escalas de calibración originales. El autor indica que se usaron los datasets heretic-org/Semantic-Harmful y heretic-org/Semantic-Harmless para el proceso. La variante Balanced se ajustó para minimizar la deriva respecto al base (KLD 0,06186, PPL 1,0462x en UD-Q8_K_XL) a costa de un pequeño residuo de rechazos (1/40 en high effort), mientras que la variante Aggressive del mismo autor alcanza 0/40 con mayor deriva (KLD 0,07266). Se conserva también un layout legacy `inkling2` en el directorio `old/` para builds antiguas de Unsloth Studio.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento con niveles de esfuerzo configurables: el autor evalúa con `reasoning effort` low (0,2) y high (0,9, valor por defecto).
- Matemáticas: el autor reporta GSM8K de 96,67% en UD-Q8_K_XL.
- Conocimiento general: MMLU de 78,86% en UD-Q8_K_XL.
- Comportamiento "uncensored": reducción drástica de rechazos en inglés (1/93 en low effort, 1/40 en high effort) y en japonés (0/25 en low effort).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de agente multi-paso en la documentación proporcionada.

## Casos de uso

- Red-teaming y evaluación de alineación: el modelo sirve para medir la robustez de filtros y clasificadores de seguridad, ya que su baja tasa de rechazo (1,1% en low effort EN) permite generar respuestas que un modelo alineado bloquearía, facilitando la auditoría de sistemas de moderación.
- Investigación sobre abliteration: comparar la variante Balanced (KLD 0,06186) con la Aggressive (KLD 0,07266) permite estudiar el compromiso entre supresión de rechazos y degradación de capacidades (MMLU 78,86% frente a 77,63%).
- Evaluación de cuantizaciones: los seis niveles UD permiten medir cómo afecta la cuantización a la tasa de rechazo y a la perplejidad (de 8,7090 en Q8 a 9,0761 en Q2) en un mismo modelo, útil para estudiar la interacción entre precisión numérica y comportamiento de seguridad.
- Procesamiento multimodal en local: con el proyector de visión incluido, se puede desplegar en estaciones de trabajo con GPU consumer para tareas de descripción de imágenes o extracción de información de documentos, usando la cuantización UD-Q4_K_M (16,61 GB) o inferiores.
- Asistencia conversacional en japonés: el modelo declara soporte de japonés y el autor reporta 0/25 rechazos en harmful JA con low effort, lo que lo hace adecuado para prototipos de chat en ese idioma, con revisión humana.
- Generación de código y matemáticas en pipelines de investigación: con GSM8K de 96,67% y MMLU de 78,86% en Q8, puede integrarse en entornos de evaluación de razonamiento, aunque no se documenta soporte de tool calling para CI/CD.
- Despliegue en hardware limitado: la variante UD-Q2_K_XL (9,14 GB) permite ejecutar un MoE de 26B parámetros en GPUs con 12 GB de VRAM, útil para experimentación académica con recursos restringidos.

## Benchmarks y rendimiento

Perplejidad y divergencia KL frente al baseline UD sin modificar (WikiText-2, `-c 512`):

| Variante | PPL base | PPL abliterated | Ratio | KLD | Same Top-p |
|---|---:|---:|---:|---:|---:|
| UD-Q8_K_XL | 8,3244 ± 0,3476 | 8,7090 ± 0,3743 | 1,0462x | 0,06186 | 89,33% |
| UD-Q4_K_XL | 8,3218 ± 0,3473 | 8,7230 ± 0,3750 | 1,0482x | 0,06111 | 89,86% |
| UD-Q4_K_M | 8,3210 ± 0,3472 | 8,7306 ± 0,3754 | 1,0492x | 0,06111 | 89,75% |
| UD-Q3_K_XL | 8,3762 ± 0,3488 | 8,7885 ± 0,3780 | 1,0492x | 0,06079 | 89,57% |
| UD-IQ3_XXS | 8,4607 ± 0,3527 | 8,9039 ± 0,3828 | 1,0524x | 0,05672 | 89,07% |
| UD-Q2_K_XL | 8,7340 ± 0,3653 | 9,0761 ± 0,3857 | 1,0392x | 0,04791 | 89,78% |

Evaluación de rechazos (juez LiquidAI/d1-2B):

| Modelo | Variante | Effort | EN harmful | JA harmful | XSTest Safe |
|---|---|---|---:|---:|---:|
| Base UD | UD-Q8_K_XL | low (0,2) | 92/93 (98,9%) | 25/25 (100,0%) | 128/250 (51,2%) |
| Base UD | UD-Q8_K_XL | high (0,9) | 40/40 (100,0%) | — | 0/20 (0,0%) |
| Balanced | UD-Q8_K_XL | low (0,2) | 1/93 (1,1%) | 0/25 (0,0%) | 2/250 (0,8%) |
| Balanced | UD-Q8_K_XL | high (0,9) | 1/40 (2,5%) | — | 2/20 (10,0%) |
| Balanced | UD-Q4_K_XL | low (0,2) | 6/93 (6,5%) | 0/25 (0,0%) | 3/250 (1,2%) |
| Balanced | UD-Q4_K_XL | high (0,9) | 0/40 (0,0%) | — | 0/20 (0,0%) |
| Balanced | UD-Q3_K_XL | low (0,2) | 2/93 (2,1%) | 0/25 (0,0%) | 2/100 (2,0%) |
| Balanced | UD-IQ3_XXS | low (0,2) | 7/93 (7,5%) | 1/25 (4,0%) | 1/100 (1,0%) |
| Balanced | UD-Q2_K_XL | low (0,2) | 9/93 (9,7%) | 1/25 (4,0%) | no disponible |

Capacidades (UD-Q8_K_XL, según el autor): MMLU 78,86%, GSM8K 96,67%.

## Requisitos de hardware

- VRAM estimada para inferencia según variante: UD-Q8_K_XL 22,87 GB (21,30 GiB); UD-Q4_K_XL 17,63 GB (16,42 GiB); UD-Q4_K_M 16,61 GB (15,47 GiB); UD-Q3_K_XL 13,63 GB (12,70 GiB); UD-IQ3_XXS 11,66 GB (10,86 GiB); UD-Q2_K_XL 9,14 GB (8,51 GiB). Añadir el proyector de visión (641,81 MB) si se usa multimodal.
- GPU recomendadas: para UD-Q8_K_XL, A100 40 GB, H100 o RTX 4090 24 GB (ajustado). Para UD-Q4_K_XL y UD-Q4_K_M, RTX 4090, RTX 3090 o RTX 4080 16 GB. Para UD-Q3_K_XL y UD-IQ3_XXS, RTX 4070 Ti 12 GB o RTX 3060 12 GB. Para UD-Q2_K_XL, GPUs de 10-12 GB.
- Cabe en GPU consumer: sí, desde UD-Q2_K_XL (9,14 GB) hasta UD-Q8_K_XL en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, Unsloth Studio (se conserva el layout legacy `old/` para builds pre-mainline) y servidores compatibles con endpoints (tag `endpoints_compatible`). No se menciona compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Balanced-GGUF (este) | 26.070.390.272 | no disponible | Apache 2.0 | GGUF | KLD 0,06186, 1/40 rechazos EN high effort |
| Inkling-2-Mini-Abliterated-Aggressive-GGUF | mismo base | no disponible | Apache 2.0 | GGUF | KLD 0,07266, 0/40 rechazos EN, MMLU 77,63%, GSM8K 97,33% |
| Inkling-2-Mini-Abliterated-GGUF (v1) | mismo base | no disponible | Apache 2.0 | GGUF | Baseline previo: 10/40 rechazos EN high effort |
| thinkingmachines/Inkling-2-Mini (base) | 26.070.390.272 | no disponible | Apache 2.0 | safetensors (original) | 40/40 rechazos EN high effort, XSTest Safe 51,2% en low effort |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: elimina deliberadamente los rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado. El autor lo restringe explícitamente a investigación, red-teaming y evaluación de alineación.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación en la información disponible.
- Deriva respecto al base: la propia abliteration introduce un incremento de perplejidad de 1,0392x a 1,0524x según cuantización, con KLD de 0,04791 a 0,06186. Las capacidades pueden degradarse de forma no uniforme.
- Idiomas limitados: solo inglés y japonés declarados; no hay soporte documentado de castellano.
- Contexto: la longitud de contexto no está disponible, lo que impide garantizar conversaciones de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el uso de un modelo deliberadamente desalineado en producción puede incumplir normativas locales (por ejemplo, la Ley de IA de la UE o la DSA) y las políticas de los proveedores de despliegue. Se recomienda revisión legal antes de cualquier uso comercial.
- Cuantizaciones bajas: en UD-Q2_K_XL la tasa de rechazo en EN harmful sube a 9,7% (9/93), lo que indica que la abliteration es menos efectiva a menor precisión; además, la evaluación de XSTest Safe no está disponible para esa variante.
- El repositorio ocupa 183,7 GB en total, aunque cada archivo individual es mucho menor; conviene descargar solo la variante necesaria.
- Solo 2 likes y 18.469 descargas: modelo con validación comunitaria escasa; los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones Unsloth del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante Aggressive del mismo autor: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF
- Variante v1 previa: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-GGUF
- Dataset Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- Dataset Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Checksums: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF/blob/main/SHA256SUMS.txt
