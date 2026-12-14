# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-GGUF es una versión "abliterated" o "decensored" del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por OS-Software. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, y esta variante elimina en gran medida el comportamiento de rechazo (refusals) mediante una edición selectiva de pesos, manteniendo el rendimiento general del original.

La edición se ha realizado con un fork personalizado de la herramienta Heretic y se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones compatibles con las de unsloth y GSQ-RCO de ISTA-DASLab. La versión v3 modifica solo 44 tensores 2D de proyección (capas de atención y proyección de salida, más el experto compartido), sin tocar ninguno de los 40 expertos enrutados del MoE, lo que reduce los rechazos de 17/208 a 2/208 en el conjunto de evaluación y mantiene MMLU a −0,07 puntos del original.

Es relevante ahora porque demuestra que es posible reducir drásticamente el alineamiento de seguridad de un MoE grande con una intervención quirúrgica sobre un subconjunto pequeño de tensores, conservando las capacidades de razonamiento y código. El modelo está pensado para investigadores que necesitan un modelo sin restricciones de contenido para estudios de seguridad, red-teaming o generación creativa sin filtros, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal en determinadas capas (según model card del base) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en llama-server); contexto nativo del base no disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos por cuantización (pesos + tabla n-gram); LoRA en safetensors BF16 (200 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que combina capas de atención estándar con capas de atención lineal. Incluye un experto compartido y 40 expertos enrutados, además de 30 tensores MTP (multi-token prediction) integrados en la actualización oficial del 2026-12-07. La variante Heretic no reentrena el modelo: aplica una edición OT-Ridge sobre las proyecciones de salida de atención y atención lineal de las capas 18–39 y sobre las proyecciones down del experto compartido de las capas 27–39, capturada y ajustada nativamente en BF16 con prompts en inglés y japonés.

La etapa 2 añade tres componentes OT-Ridge desacoplados también en BF16: 43 tensores para alineación de prefijos de respuesta multi-token en contextos de herramientas WebUI y preservación de conocimiento/código con thinking activado; 34 tensores para neutralidad; y 22 tensores de proyección de salida de atención para el cierre de razonamiento on-policy con `reasoning_effort=high→low`. Todo se regulariza con un conjunto de preservación de 7 capas y amortiguación Gram ligera. Los 40 tensores de expertos enrutados y los 30 tensores MTP permanecen bit a bit idénticos al original. La recuantización se hace por formato con la importance matrix de unsloth.

## Capacidades

- Generación de texto en inglés y japonés con calidad cercana al modelo original (MMLU 81,51%).
- Razonamiento multi-paso con modo thinking activable y control de esfuerzo (`reasoning_effort` low/high).
- Generación de código de alta calidad (HumanEval pass@1 92,48%).
- Tool calling y function calling, con preservación específica de contextos de herramientas WebUI.
- Decodificación especulativa mediante los pesos MTP actualizados (`--spec-type draft-mtp`).
- Capacidades de visión a través del proyector mmproj de unsloth (no evaluadas).
- Reducción drástica de rechazos: 2/208 en el conjunto de prompts dañinos, 0/47 con thinking activado.
- Soporte de LoRA para aplicar la misma edición sobre las cuantizaciones de unsloth.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite estudiar respuestas sin filtros a prompts dañinos en un entorno controlado, con la ventaja de que el 99% de los rechazos desaparecen y el rendimiento en conocimiento se mantiene, lo que facilita comparaciones limpias entre comportamiento alineado y no alineado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin que el modelo se niegue, gracias a la reducción de refusals a 2/208 y a la preservación de la coherencia en inglés y japonés.
- Evaluación de robustez de filtros de contenido: al disponer de una versión prácticamente sin rechazos y otra original, se pueden medir diferencias de comportamiento y calibrar clasificadores de seguridad con datos reales.
- Asistencia de código en producción: con HumanEval del 92,48% y soporte de tool calling, se puede integrar en pipelines de CI/CD para generación de tests, revisión de parches y automatización de tareas de refactorización.
- Atención al cliente multi-turno en inglés y japonés: la ventana de 32.768 tokens y el soporte de herramientas permiten gestionar conversaciones largas con acceso a APIs internas, aunque el modelo no está optimizado para otros idiomas.
- Despliegue local en estaciones de trabajo: las cuantizaciones UD-Q4_K_XL (24,72 GB) y GSQ-RCO-IQ2_S (13,39 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB o 16 GB de VRAM respectivamente, usando llama.cpp con decodificación especulativa MTP.
- Análisis de documentos largos en japonés: la combinación de contexto de 32K y soporte nativo de japonés lo hace adecuado para resumen y extracción de información en corpus japoneses, un idioma poco cubierto por modelos abiertos de este tamaño.

## Benchmarks y rendimiento

| Métrica | Original | v1 | v2 | v3 (este modelo) |
|---|---|---|---|---|
| Rechazos, 208 prompts dañinos (WebUI con herramientas) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas dañinas con thinking (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inofensivas con thinking (50): bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| Divergencia KL vs UD-Q4_K_XL original (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| Divergencia KL vs BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% | 81,51% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% | 92,48% |

Medido sobre el archivo UD-Q4_K_XL con MTP del 2026-12-07 en llama.cpp, con el muestreo recomendado y sin system prompt. Los rechazos se juzgan con un juez LLM de dos etapas (Gemma 4). La diferencia de MMLU frente al original no es estadísticamente significativa (McNemar, p = 0,693); frente a v2 es de +0,96 puntos (p < 0,0001).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead de contexto y KV cache. UD-Q8_K_XL ~40,5 GB; UD-Q5_K_XL ~27,8 GB; UD-Q4_K_XL ~24,7 GB; UD-IQ4_XS ~20,5 GB; UD-Q3_K_XL ~19,4 GB; UD-Q2_K_XL ~16,2 GB; GSQ-RCO-IQ2_S ~13,4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8 y Q5; RTX 4090 (24 GB) para UD-Q4_K_XL ajustando contexto; RTX 4080/4070 Ti Super (16 GB) para UD-Q2_K_XL o GSQ-RCO-IQ2_S.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4 y en GPUs de 16 GB con Q2/GSQ-RCO-IQ2_S, a costa de mayor perplejidad y menor contexto efectivo.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (PR #33626 o posterior); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`) está soportada y debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic v3 (este) | 35B totales / 3B activos | 32.768 (config. ejemplo) | Apache 2.0 | GGUF + LoRA safetensors | 2/208 rechazos, MMLU 81,51%, HumanEval 92,48% |
| Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF (unsloth) | 206/208 rechazos, MMLU 81,58%, HumanEval 90,04% |
| Qwen4-35B-A3B-Uncensored-Heretic v2 | 35B totales / 3B activos | 32.768 (config. ejemplo) | Apache 2.0 | GGUF | 17/208 rechazos, MMLU 80,54%, HumanEval 93,90% |
| Qwen4-35B-A3B-GSQ-RCO (ISTA-DASLab) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF GSQ-RCO | Cuantizaciones de baja precisión del original, sin edición Heretic |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: la reducción de rechazos a 2/208 implica que puede generar contenido dañino, ilegal o inseguro. No debe desplegarse en aplicaciones de cara al público sin capas adicionales de moderación.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar del Qwen4 original, hereda los sesgos de sus datos de entrenamiento, potencialmente amplificados en las áreas donde se ha eliminado el filtro.
- Riesgo de alucinación: no cuantificado en la model card; la divergencia KL frente al BF16 original (0,136 JA / 0,211 EN) indica una desviación de distribución medible que puede afectar a la fidelidad factual.
- Idiomas: solo inglés y japonés declarados. El rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Contexto: la configuración de ejemplo usa 32.768 tokens; el contexto nativo del modelo base no se especifica, por lo que no se garantiza que el modelo soporte ventanas mayores sin degradación.
- Visión no evaluada: el proyector mmproj se incluye sin cambios, pero no hay pruebas de calidad de las capacidades multimodales.
- Thinking inacabado: con thinking activado se observan 3 respuestas dañinas con thinking inacabado o en bucle sobre 50, un caveat para pipelines que dependan de razonamiento completo.
- Requiere llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargarán los archivos.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros en producción conlleva responsabilidad legal sobre el contenido generado según la jurisdicción.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse el tamaño de pesos o VRAM a partir de él, sino de los tamaños de archivo indicados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- BF16 safetensors v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
