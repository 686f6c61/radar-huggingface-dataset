# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una versión "decensored" (abliterated) del modelo Qwen4-35B-A3B de Alibaba Qwen, distribuida en formato GGUF para llama.cpp por el usuario OS-Software. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B de parámetros totales y 3B activos por token, lo que permite inferencia relativamente ligera pese al tamaño total. Esta variante concreta aplica una edición quirúrgica sobre las proyecciones de atención y el experto compartido para reducir drásticamente las negativas a responder, manteniendo intactos los 40 expertos enrutados y los tensores MTP.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning selectivo (edición OT-Ridge sobre BF16 nativo) orientado a eliminar el comportamiento de rechazo del modelo original, con métricas explícitas de tasa de rechazo, divergencia KL y rendimiento en MMLU y HumanEval. Es un ejemplo interesante de cómo se puede modular el comportamiento de un MoE sin reentrenar los expertos, y de los compromisos que ello implica.

El repositorio incluye múltiples cuantizaciones (desde UD-Q8_K_XL de 40,53 GB hasta GSQ-RCO-IQ2_S de 13,39 GB), una tabla n-gram auxiliar para decodificación especulativa, un LoRA de 200 MB y el proyector de visión del modelo original. La licencia es Apache 2.0 y los idiomas declarados son inglés y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atención lineal híbrida y MTP (multi-token prediction) |
| Parametros totales | 35B (nombre del modelo); 49.909.760 en safetensors del repo (dato del campo de parámetros) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se especifica máximo oficial) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors disponible en repo separado; LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parámetros totales y 3B activos por token, que combina capas de atención estándar con capas de atención lineal (linear-attention) y dispone de un experto compartido además de 40 expertos enrutados. Incluye además tensores MTP (multi-token prediction) en `blk.40.*` para decodificación especulativa. La variante Heretic se construye mediante dos etapas de edición OT-Ridge sobre BF16 nativo: la etapa 1 modifica las proyecciones de salida de atención y atención lineal de las capas 18–39 y las proyecciones down del experto compartido de las capas 27–39, con prompts en inglés y japonés; la etapa 2 aplica tres componentes OT-Ridge desacoplados (43 tensores para alineación de prefijos multi-token, 34 para neutralidad y 22 para cierre de razonamiento on-policy) con un conjunto de preservación de 7 capas y amortiguación Gram ligera.

El punto técnico más destacable es que la edición no toca ninguno de los 40 tensores de expertos enrutados ni los 30 tensores MTP, que permanecen bit-idénticos al modelo original. Solo se modifican 44 tensores 2D de proyección. Los pesos se recuantizan por formato con la importance matrix de unsloth. No se documenta el volumen de tokens de entrenamiento del modelo base ni la composición exacta del dataset; la model card se centra en el proceso de edición.

## Capacidades

- Generación de texto y razonamiento en inglés y japonés.
- Razonamiento multi-paso con modo "thinking" activable o desactivable mediante `enable_thinking` en los kwargs de la plantilla de chat, y control de esfuerzo con `reasoning_effort` (por ejemplo `low`).
- Generación de código: HumanEval pass@1 del 92,48 % en la versión evaluada (UD-Q4_K_XL).
- Tool calling y function calling, con soporte de contexto WebUI con herramientas.
- Decodificación especulativa mediante MTP (`--spec-type draft-mtp`).
- Capacidades de visión a través del proyector mmproj de unsloth (no evaluadas según la model card).
- Comportamiento "uncensored": reducción de rechazos a 2/208 en el conjunto de prompts dañinos evaluado.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo con sesgo de rechazo reducido de forma controlada, comparando métricas de rechazo, KL y MMLU frente al original.
- Evaluación de técnicas de edición de pesos: sirve como caso de referencia para reproducir ediciones OT-Ridge sobre MoE sin tocar expertos, útil en laboratorios que investigan abliteration y decensoring.
- Generación de código en pipelines locales: con HumanEval pass@1 del 92,48 % y soporte de tool calling, puede integrarse en entornos de CI/CD o asistentes de código autoalojados en llama.cpp.
- Asistencia conversacional multi-turno en japonés e inglés: el contexto de 32K tokens y el soporte de plantilla de chat con herramientas permiten gestionar conversaciones largas en atención al cliente o soporte técnico interno.
- Despliegue en hardware de consumo: las cuantizaciones GSQ-RCO-IQ2_S (13,39 GB) y UD-Q2_K_XL (16,16 GB) permiten ejecución en GPUs con 16–24 GB de VRAM, útil para prototipado local.
- Generación de contenido creativo sin restricciones editoriales: para escritura de ficción, guiones o material que el modelo original rechazaría por políticas de contenido.
- Investigación lingüística comparada inglés-japonés: permite analizar diferencias de comportamiento entre ambos idiomas con un mismo checkpoint.

## Benchmarks y rendimiento

Datos publicados en la model card para la versión evaluada (UD-Q4_K_XL, actualización MTP 2026-12-07, sin system prompt, thinking off salvo indicación):

| Metrica | Original | v1 | v2 | v3 (referencia) |
|---|---|---|---|---|
| Rechazos en 208 prompts dañinos (WebUI con tools) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos con thinking on (50) | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas dañinas con thinking on: bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inocuas con thinking on: bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| KL vs original UD-Q4_K_XL (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| KL vs original BF16 (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14.042 preguntas) | 81,58 % | 81,04 % | 80,54 % | 81,51 % |
| HumanEval pass@1 | 90,04 % | 93,09 % | 93,90 % | 92,48 % |

Nota: la model card del repositorio etiquetado como v2 describe internamente la versión v3; los datos de la tabla corresponden a esa versión de referencia. La diferencia de MMLU frente al original es de −0,07 pt (p = 0,693, no significativa) y frente a v2 de +0,96 pt (p < 0,0001). No se han publicado resultados de benchmarks adicionales (GSM8K, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: UD-Q8_K_XL ~40,53 GB; UD-Q5_K_XL ~27,84 GB; UD-Q4_K_XL ~24,72 GB; UD-IQ4_XS ~20,52 GB; UD-Q3_K_XL ~19,36 GB; UD-Q2_K_XL ~16,16 GB; GSQ-RCO-IQ3_S ~16,61 GB; GSQ-RCO-IQ3_XXS ~15,54 GB; GSQ-RCO-Q2_K_XL ~14,46 GB; GSQ-RCO-IQ2_S ~13,39 GB. Añadir espacio para la tabla n-gram (11,52–21,76 GB según formato) si se usa decodificación especulativa.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q8, Q5); RTX 4090 (24 GB) o A6000 (48 GB) para Q4 y Q3; GPUs de 16 GB para IQ2/IQ3.
- Cabe en GPU de consumo: sí, en RTX 4090 con UD-Q4_K_XL o inferiores, y en GPUs de 16 GB con GSQ-RCO-IQ2_S o UD-Q2_K_XL.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (PR #33626 o posterior), con `-ngl 99 -fa on -c 32768 --jinja`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. La model card no proporciona tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF | MMLU 81,58 %, HumanEval 90,04 %, 206/208 rechazos |
| Qwen4-35B-A3B-Uncensored-Heretic v1 | 35B / 3B | no disponible | Apache 2.0 | GGUF | MMLU 81,04 %, HumanEval 93,09 %, 52/208 rechazos |
| Qwen4-35B-A3B-Uncensored-Heretic v2 (este repo) | 35B / 3B | no disponible | Apache 2.0 | GGUF | MMLU 80,54 %, HumanEval 93,90 %, 17/208 rechazos |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones de referencia usadas como base |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones GSQ-RCO de referencia |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada para una comparación cruzada.

## Limitaciones y advertencias

- Modelo "uncensored": la reducción de rechazos (2/208) implica que puede generar contenido dañino, ilegal o inseguro; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad; el proceso de edición puede alterar comportamientos fuera de los conjuntos evaluados.
- Idiomas limitados a inglés y japonés; no se garantiza calidad en castellano ni en otros idiomas.
- La model card advierte de bucles y thinking inacabado con thinking on (0/3 en respuestas dañinas y 0/1 en inocuas en la versión de referencia).
- La visión no ha sido evaluada; el proyector mmproj se incluye sin validación.
- Requiere llama.cpp con soporte Qwen4 (PR #33626 o posterior); versiones anteriores no cargarán el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo puede contravenir políticas de plataformas o legislación según el contenido generado.
- El repositorio ocupa 493,1 GB; es necesario descargar solo los archivos de la cuantización deseada y la tabla n-gram correspondiente.
- Los datos de benchmarks corresponden a la versión v3 de referencia descrita en la model card; el repositorio etiquetado como v2 puede diferir en comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
