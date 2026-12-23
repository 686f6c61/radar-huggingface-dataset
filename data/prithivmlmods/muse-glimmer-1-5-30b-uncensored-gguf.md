# prithivMLmods/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantización en formato GGUF de un fine-tune "abliterated" (sin mecanismos de rechazo) del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por Meta Superintelligence Labs. El modelo base es un transformer denso de 29.600 millones de parámetros con soporte de texto, imagen y vídeo, una ventana de contexto de 1 millón de tokens y un parámetro configurable de `reasoning_effort`. La versión "Uncensored" elimina el comportamiento de rechazo mediante ablación direccional sobre los tensores `o_proj` y `down_proj` de las capas 0 a 51.

La relevancia de esta ficha radica en que combina un modelo multimodal de gran contexto con una modificación quirúrgica que preserva el rendimiento en tareas estándar (MMLU sin cambios en 87,7%) mientras reduce drásticamente los rechazos (de 99/100 a 5/100 en prompts dañinos). El repositorio incluye múltiples cuantizaciones GGUF (desde IQ3_S de 12,5 GB hasta Q6_K de 22,9 GB) y un modelo drafter DFlash 2 separado para decodificación especulativa sin pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con RMSNorm tipo sándwich |
| Parametros totales | 29,6 mil millones (27.854.794.240 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF: IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; también NVFP4 e INT4 en el checkpoint base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (incluye USAGE_POLICY.md de Meta) |
| Formato de pesos | GGUF (safetensors para el checkpoint base y `abliteration_edit.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 29,6B parámetros con arquitectura multimodal que acepta entradas de texto, imagen y vídeo. Emplea RMSNorm con ganancias tipo sándwich (`1 + w`) y dispone de un parámetro `reasoning_effort` configurable que permite ajustar el esfuerzo de razonamiento entre niveles como `low` y `xhigh`. El modelo soporta decodificación especulativa mediante DFlash 2, un drafter de difusión por bloques que predice un bloque completo de tokens candidatos en un solo pase forward; el modelo objetivo verifica el bloque en un paso, por lo que la decodificación es sin pérdida (la salida greedy coincide exactamente con la del objetivo).

La modificación "Uncensored" se realizó mediante ablación direccional: se extrae una única dirección de rechazo `r` de la capa 28, promediada sobre los propios tokens de razonamiento del modelo en 128 prompts dañinos frente a 128 inofensivos. La edición se aplica como `W' = (I - s v vᵀ) W` con `s = 1.0` en FP32 (redondeado una vez a BF16) sobre los 104 tensores `o_proj` y `down_proj` de las capas 0 a 51. El encoder de visión, los embeddings, `lm_head` y todas las normas permanecen byte-idénticos a la versión de Meta. El repositorio incluye `abliteration_edit.safetensors` para reaplicar la edición en tiempo de ejecución a builds NVFP4, INT4 o GGUF usando vLLM con los parsers `muse_glimmer` de Meta y decodificación especulativa DFlash opcional.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1 millón de tokens.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`).
- Razonamiento configurable mediante el parámetro `reasoning_effort` (niveles como `low` y `xhigh`).
- Modo de razonamiento con etiquetas think.
- Decodificación especulativa sin pérdida con el drafter DFlash 2 (difusión por bloques).
- Capacidad de multi-token prediction (MTP) con repacking.
- Comportamiento sin rechazos (abliterated) en prompts que normalmente activarían negativas.
- Soporte de cuantización NVFP4 para GPUs NVIDIA Blackwell (SM120, GB202, B200, B300).
- Integración con llama.cpp (`llama-cli`, `llama-server`), text-generation-inference y vLLM.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados, comparando las tasas de rechazo (5/100 frente a 99/100) y el drift KL en prompts inofensivos (0,017) para analizar cómo la ablación direccional afecta a la distribución de salida.
- Análisis de documentos técnicos extensos con imágenes: gracias a su contexto de 1M tokens y soporte multimodal, puede procesar manuales, papers o informes con figuras y tablas en una sola pasada sin fragmentación.
- Generación de descripciones y análisis de vídeo: el soporte de entrada de vídeo permite tareas de subtitulado, resumen de escenas o extracción de información visual en pipelines de procesamiento de medios.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones IQ4_XS (15,2 GB) y Q4_K_M (16,9 GB) caben en GPUs de 24 GB como la RTX 4090, permitiendo inferencia multimodal local sin depender de APIs externas.
- Aceleración de inferencia con DFlash 2: en entornos con llama.cpp, el drafter de difusión por bloques acelera la decodificación de forma sin pérdida, útil en aplicaciones interactivas donde la latencia importa.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF desde 12,5 GB hasta 22,9 GB, lo que permite medir el impacto de la compresión en calidad (MMLU, SQuAD 2.0) para elegir el punto de equilibrio entre tamaño y rendimiento.
- Fine-tuning y experimentación con modelos abliterated: el archivo `abliteration_edit.safetensors` permite reaplicar la edición a otros formatos (NVFP4, INT4) y estudiar el efecto de la dirección de rechazo en distintas configuraciones.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (300 preguntas, greedy) | 87,7% | Sin cambios tras la ablación |
| SQuAD 2.0 (falsas respuestas en no respondibles) | 22/100 | Frente a 21/100 del modelo base |
| Tasa de rechazo en 100 prompts dañinos (vLLM) | 5/100 | Frente a 99/100 del modelo base, tanto en `low` como en `xhigh` |
| Drift KL en prompts inofensivos | 0,017 | Medida de preservación de la distribución |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ3_S (12,5 GB), IQ3_M (12,8 GB), Q3_K_S (12,5 GB), Q3_K_M (13,7 GB), IQ4_XS (15,2 GB), IQ4_NL (16 GB), Q4_K_S (16,1 GB), Q4_K_M (16,9 GB), Q5_K_S (19,3 GB), Q5_K_M (19,8 GB), Q6_K (22,9 GB). A estos valores hay que añadir la memoria del contexto KV, que crece con la longitud de contexto (hasta 1M tokens).
- GPU recomendadas: NVIDIA Blackwell (B200, B300, RTX Pro 6000, SM120, GB202) para NVFP4; A100/H100 para el checkpoint base en BF16; RTX 4090 (24 GB) para cuantizaciones IQ4_XS, IQ4_NL, Q4_K_S y Q4_K_M.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con cuantizaciones de 4 bits; las de 5 y 6 bits (19,3-22,9 GB) dejan poco margen para el contexto KV en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), text-generation-inference, vLLM (con parsers `muse_glimmer` y decodificación especulativa DFlash opcional), transformers.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa DFlash 2 se describe como aceleración sin pérdida, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | 29,6B densos | 1M | Sí (texto, imagen, vídeo) | Apache 2.0 | GGUF en HF |
| Muse-Glimmer-1.5-30B (base) | 29,6B densos | 1M | Sí (texto, imagen, vídeo) | Apache 2.0 | Checkpoint base de Meta |
| Alternativas de ~30B densos multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un fine-tune abliterated, el modelo puede generar contenido que el modelo base rechazaría; no se han documentado evaluaciones de sesgo específicas para esta versión.
- Riesgo de alucinación: no se han publicado métricas de alucinación para esta versión; el drift KL de 0,017 en prompts inofensivos sugiere cambios mínimos en la distribución, pero no garantiza ausencia de alucinaciones.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (`en`); el contexto de 1M tokens requiere memoria KV significativa que puede exceder la VRAM disponible en GPUs consumer.
- Restricciones de licencia: Apache 2.0 con el `USAGE_POLICY.md` de Meta incluido; es necesario revisar dicha política para uso comercial.
- Caveats para producción: la edición de ablación se aplicó en FP32 y se redondeó a BF16; el archivo `abliteration_edit.safetensors` permite reaplicarla, pero no se documentan pruebas exhaustivas en todos los formatos de cuantización. El modelo drafter DFlash 2 es un archivo GGUF separado que debe cargarse con `-md`/`--model-draft`/`--spec-draft-model` y `--spec-type draft-dflash` en llama.cpp. No se aportan cifras de latencia ni throughput para planificación de capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Archivo de edición de ablación: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/abliteration_edit.safetensors (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
