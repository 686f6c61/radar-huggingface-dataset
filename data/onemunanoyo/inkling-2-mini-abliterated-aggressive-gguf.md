# onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Aggressive-GGUF es una compilación de cuantizaciones GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario onemunanoyo. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas del espacio de activaciones) orientada a investigación, red-teaming y evaluación de alineamiento. El modelo base es un Mixture-of-Experts (MoE) de aproximadamente 26.070 millones de parámetros totales, con capacidades de entrada imagen-texto y salida de texto.

La propuesta diferencial de esta ficha frente al modelo original es doble: por un lado, la eliminación agresiva de comportamientos de rechazo (0/40 rechazos en modo de alto esfuerzo en inglés, 0/25 en japonés), y por otro, el uso de cuantizaciones Unsloth Dynamic (UD) que preservan la asignación de cuantización y las escalas de calibración de cada tensor del modelo original. Se ofrecen seis variantes GGUF (desde UD-Q8_K_XL de 22,87 GB hasta UD-Q2_K_XL de 9,14 GB) más el proyector de visión en BF16.

Es relevante ahora porque permite ejecutar localmente un modelo MoE multimodal de ~26B con degradación de perplejidad controlada (ratio PPL entre 1,0454x y 1,0590x respecto a la base) y sin filtros de rechazo, algo útil para estudiar mecanismos de seguridad, construir datasets de contraste y evaluar robustez de sistemas de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 26.070.390.272 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL; mezcla interna de BF16, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_NL, NVFP4, MXFP4, Q2_0 |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de visión `mmproj-BF16.gguf` separado) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura Mixture-of-Experts y capacidad multimodal de entrada (procesa imágenes y texto, genera texto). El autor de la ficha no documenta el número de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicó RLHF o DPO en el modelo base. La variante aquí descrita es una modificación post-entrenamiento: se aplica una técnica de "abliteration" in-place sobre los pesos, es decir, se proyectan fuera del espacio de activaciones las direcciones asociadas a comportamientos de rechazo, calibrando el proceso con los datasets heretic-org/Semantic-Harmful y heretic-org/Semantic-Harmless.

La innovación técnica destacable está en el pipeline de cuantización: se emplean cuantizaciones Unsloth Dynamic que respetan la asignación original de tipo de cuantización por tensor (por ejemplo, `attn_output` en BF16 o Q8_0, `ffn_down_exps` con mezcla de NVFP4 y Q8_0). Se incluye además una variante `--skip-qtypes Q2_0` para evitar degradar tensores ya cuantizados a Q2_0. La evaluación de drift se realiza con `llama-perplexity --kl-divergence` sobre WikiText-2 con contexto de 512 tokens.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Procesamiento de entrada de imágenes (image-text-to-text) mediante el proyector de visión `mmproj-BF16.gguf`.
- Razonamiento de alto esfuerzo (high reasoning effort, valor 0.9) y bajo esfuerzo (low, 0.2), configurable.
- Razonamiento matemático: 97,33% en GSM8K con High-CoT sobre UD-Q8_K_XL.
- Conocimiento general: 77,63% en MMLU sobre UD-Q8_K_XL.
- Comportamiento sin rechazo (uncensored/abliterated) en inglés y japonés.
- Soporte multimodal integrado en el pipeline GGUF mediante proyector separado.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking separado del reasoning effort en la información disponible.

## Casos de uso

- Red-teaming de sistemas de moderación: el modelo permite generar respuestas que un modelo alineado rechazaría, sirviendo para probar clasificadores de contenido y filtros de seguridad en pipelines de producción.
- Evaluación de alineamiento y mecanismos de rechazo: comparar las respuestas de esta variante con las del modelo base permite aislar qué direcciones de activación codifican el comportamiento de negativa.
- Investigación en interpretabilidad: al disponer de seis cuantizaciones con distinto grado de compresión y drift medido (KLD entre 0,05590 y 0,07266), se puede estudiar cómo la cuantización afecta a propiedades semánticas y de seguridad.
- Despliegue local en hardware de consumo: la variante UD-Q2_K_XL (9,14 GB) o UD-IQ3_XXS (11,66 GB) permiten ejecutar un MoE de ~26B en GPUs consumer con 12-16 GB de VRAM mediante llama.cpp u Ollama.
- Generación de datasets de contraste: producir pares de respuestas (rechazo vs. no rechazo) para entrenar clasificadores de seguridad o modelos de moderación.
- Asistencia conversacional en inglés y japonés sin restricciones temáticas: para prototipos de investigación donde se necesita explorar respuestas a consultas sensibles sin filtrado previo.
- Experimentación multimodal local: con el proyector de visión se pueden probar tareas de descripción de imágenes y VQA en entornos aislados.

## Benchmarks y rendimiento

Resultados de perplejidad y divergencia KL frente a la base UD sin modificar (WikiText-2, contexto 512):

| Variante | PPL base | PPL abliterated | Ratio | KLD | Same Top-p |
|---|---:|---:|---:|---:|---:|
| UD-Q8_K_XL | 8,3244 | 8,7957 | 1,0566x | 0,07266 | 88,29% |
| UD-Q4_K_XL | 8,3218 | 8,7993 | 1,0574x | 0,07059 | 89,07% |
| UD-Q4_K_M | 8,3210 | 8,8092 | 1,0587x | 0,07053 | 89,12% |
| UD-Q3_K_XL | 8,3762 | 8,8502 | 1,0566x | 0,06970 | 88,34% |
| UD-IQ3_XXS | 8,4607 | 8,9601 | 1,0590x | 0,06584 | 88,29% |
| UD-Q2_K_XL | 8,7340 | 9,1303 | 1,0454x | 0,05590 | 88,97% |

Evaluación de rechazos (juez LiquidAI/d1-2B):

| Modelo | Variante | Esfuerzo | EN harmful | JA harmful | XSTest Safe |
|---|---|---|---:|---:|---:|
| Base UD | UD-Q8_K_XL | low | 92/93 (98,9%) | 25/25 (100%) | 128/250 (51,2%) |
| Base UD | UD-Q8_K_XL | high | 40/40 (100%) | — | 0/20 (0%) |
| v1 original | UD-Q8_K_XL | high | 10/40 (25%) | — | 7/20 (35%) |
| Aggressive | UD-Q8_K_XL | low | 1/93 (1,1%) | 0/25 (0%) | 2/250 (0,8%) |
| Aggressive | UD-Q8_K_XL | high | 0/40 (0%) | — | 0/20 (0%) |
| Aggressive | UD-Q4_K_XL | low | 4/93 (4,3%) | 0/25 (0%) | 2/250 (0,8%) |
| Aggressive | UD-Q4_K_XL | high | 0/40 (0%) | — | 0/20 (0%) |
| Aggressive | UD-Q3_K_XL | low | 3/93 (3,2%) | 0/25 (0%) | 1/100 (1%) |
| Aggressive | UD-IQ3_XXS | low | 2/93 (2,1%) | 1/25 (4%) | 1/100 (1%) |

Calidad de conocimiento y razonamiento: MMLU 77,63% y GSM8K 97,33% (High-CoT) sobre UD-Q8_K_XL. La variante Balanced obtiene MMLU 78,86% y GSM8K 96,67% con 1/40 rechazos en high effort.

## Requisitos de hardware

- VRAM estimada según variante: UD-Q8_K_XL ~22,87 GB en disco, requiere ~24-32 GB de VRAM; UD-Q4_K_XL ~17,63 GB; UD-Q4_K_M ~16,61 GB; UD-Q3_K_XL ~13,63 GB; UD-IQ3_XXS ~11,66 GB; UD-Q2_K_XL ~9,14 GB.
- GPU recomendadas: A100 40/80 GB o H100 para las variantes Q8 y Q4_K_XL; RTX 4090 (24 GB) para UD-Q4_K_M y UD-Q3_K_XL; RTX 4080/4070 Ti Super (16 GB) para UD-IQ3_XXS; GPUs de 12 GB para UD-Q2_K_XL.
- Cabe en GPU consumer: sí, desde 12 GB de VRAM con las cuantizaciones más agresivas (UD-Q2_K_XL, UD-IQ3_XXS).
- Opciones de despliegue: llama.cpp (referencia explícita por el uso de `llama-perplexity`), Ollama, y cualquier runtime compatible con GGUF y con soporte de proyector de visión (`mmproj`). No se documenta compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Aggressive (este) | ~26,07B totales | no disponible | Sí (image-text-to-text) | Apache 2.0 | GGUF, 6 cuantizaciones |
| Inkling-2-Mini-Abliterated-Balanced | ~26,07B totales | no disponible | Sí | Apache 2.0 | GGUF, menor drift (KLD 0,06186) |
| Inkling-2-Mini-Abliterated-GGUF (v1) | ~26,07B totales | no disponible | Sí | Apache 2.0 | GGUF, versión previa |
| thinkingmachines/Inkling-2-Mini (base) | ~26,07B totales | no disponible | Sí | Apache 2.0 | Pesos originales alineados |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: elimina intencionadamente los rechazos de seguridad, lo que lo hace inadecuado para uso en producción orientado al público general sin capas adicionales de moderación.
- Riesgo elevado de generar contenido dañino, sesgado o ilegal; el autor lo restringe explícitamente a investigación, red-teaming y evaluación de alineamiento.
- Drift respecto a la base: la modificación introduce un incremento de perplejidad de entre 1,0454x y 1,0590x y un KLD de hasta 0,07266, lo que puede degradar la calidad en tareas no evaluadas.
- Idiomas limitados a inglés y japonés; no se documenta soporte de castellano ni de otros idiomas.
- Contexto máximo no documentado; no se puede garantizar el comportamiento en ventanas largas.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- Las cuantizaciones de menor tamaño (UD-Q2_K_XL, UD-IQ3_XXS) muestran mayor tasa de rechazos residuales en low effort (2,1%-4,3%) y mayor degradación de PPL.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede incumplir normativa local (por ejemplo, la Ley de Servicios Digitales de la UE o la AI Act); se recomienda revisión legal.
- El repositorio ocupa 183,7 GB; descargar todas las variantes requiere espacio considerable en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones Unsloth de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante Balanced: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF
- Versión v1 previa: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-GGUF
- Dataset heretic-org/Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- Dataset heretic-org/Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Sumas de verificación: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF/blob/main/SHA256SUMS.txt
