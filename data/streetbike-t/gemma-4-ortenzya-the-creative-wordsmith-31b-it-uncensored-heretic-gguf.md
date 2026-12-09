# streetbike-T/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic-GGUF

## Resumen

Gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic es un ajuste fino (finetune) del modelo Gemma 4 de 31B de Google, orientado a escritura creativa, rol (roleplay) y traducción. El modelo parte de una versión "decensurada" del Gemma 4 31B instruct original, obtenida mediante la técnica de abliteración Hereetic v1.2.0 con el método Arbitrary-Rank Ablation (ARA), y posteriormente afinada con Unsloth Studio v0.1.39-beta. El autor de la ficha de Hugging Face es streetbike-T, que publica las cuantizaciones GGUF del trabajo original de llmfan46.

El objetivo declarado del ajuste es eliminar el tono corporativo y mecánico del modelo base, mejorando la naturalidad de la prosa en inglés y la calidad de las traducciones y del rol. Según la model card, el modelo reduce los rechazos (refusals) de 99/100 a 9/100 en una prueba de 100 prompts, lo que lo hace adecuado para tareas creativas que el modelo original rechazaría. El modelo conserva la arquitectura multimodal (image-text-to-text) del Gemma 4 base, con cerca de 30.700 millones de parámetros.

El modelo se distribuye en formato GGUF con múltiples niveles de cuantización (de BF16 a Q3_K_M), lo que facilita su despliegue en entornos con VRAM limitada mediante llama.cpp u Ollama. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia específica de Gemma 4 de Google, lo que introduce cierta ambigüedad sobre los términos reales de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Gemma 4 31B |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de 232,1 GB con todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 de Google, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó primero un proceso de abliteración con Hereetic v1.2.0 usando Arbitrary-Rank Ablation (ARA), que elimina selectivamente la dirección de rechazo en las capas 30 a 48, apuntando específicamente al componente attn.o_proj. Los parámetros de abliteración publicados son: start_layer_index 30, end_layer_index 48, preserve_good_behavior_weight 0,5437, steer_bad_behavior_weight 0,0005, overcorrect_relative_weight 0,9949 y neighbor_count 15.

Posteriormente, el modelo decensurado se afinó con Unsloth Studio v0.1.39-beta para mejorar la escritura creativa, la traducción y el rol. El autor declara que el finetune elimina la neutralidad mecánica y la prosa rígida del modelo base, produciendo un inglés más natural y menos "escrito por máquina". No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas de RLHF o DPO en esta fase de ajuste.

## Capacidades

- Generación de texto creativo: narrativa, prosa, diálogos y escritura de ficción con un tono más humano y menos corporativo que el modelo base.
- Roleplay (RP): conversaciones multi-turno con personajes, orientado a juegos de rol y novelas visuales.
- Traducción: especialmente entre inglés y japonés, con énfasis en naturalidad.
- Procesamiento multimodal: al heredar el pipeline image-text-to-text de Gemma 4, puede procesar entradas de imagen junto con texto.
- Reducción de rechazos: 9/100 refusals frente a 99/100 del modelo original en la prueba del autor, lo que amplía el espacio de respuestas para contenido creativo sensible.
- Soporte de conversación: formato conversacional (conversational) y compatible con endpoints.
- Idiomas: inglés y japonés declarados; no se garantiza un rendimiento equivalente en otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa y narrativa: el modelo está específicamente afinado para producir prosa natural y menos mecánica, por lo que resulta adecuado para generar relatos, capítulos de novela o guiones con un estilo más humano.
- Roleplay y novelas visuales: su entrenamiento en RP y su reducción de rechazos lo hacen útil para motores de diálogo de personajes en videojuegos narrativos y novelas visuales, donde el modelo base tendería a rechazar ciertos contenidos.
- Traducción inglés-japonés: el ajuste busca mejorar la naturalidad de las traducciones, por lo que puede emplearse en localización de contenido creativo entre ambos idiomas.
- Asistente de escritura para autores: generación de borradores, reescritura de pasajes y sugerencias de estilo con un tono menos corporativo.
- Generación de contenido para comunidades de ficción: foros, fanfiction y proyectos colaborativos que requieran un modelo con menos restricciones de contenido.
- Despliegue local con GGUF: gracias a las cuantizaciones Q4_K_M y Q3_K_M, puede ejecutarse en estaciones de trabajo consumer para prototipado de aplicaciones creativas sin depender de la nube.
- Procesamiento de imágenes con descripción textual: al conservar el pipeline image-text-to-text, puede emplearse para generar descripciones creativas de imágenes en flujos de trabajo multimodales.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (gemma-4-31B-it) |
|---|---|---|
| Refusals (100 prompts) | 9/100 | 99/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la tasa de rechazos, que mide la reducción de restricciones de contenido, no la calidad general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 62 GB; Q8_0 en torno a 33 GB; Q6_K unos 25 GB; Q5_K_M unos 21 GB; Q4_K_M unos 18 GB; Q3_K_M unos 14 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 3090 (24 GB) para cuantizaciones Q4/Q5.
- Cabe en GPU consumer: sí, con cuantizaciones Q4_K_M o inferiores en GPUs de 24 GB; Q3_K_M puede caber en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo también declara compatibilidad con text-generation-inference y transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Ortenzya 31B) | ~30,7B | No disponible | 9/100 | Apache 2.0 | GGUF |
| gemma-4-31B-it (original) | ~30,7B | No disponible | 99/100 | Licencia Gemma 4 | Safetensors |
| gemma-4-31B-it-uncensored-heretic | ~30,7B | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros finetunes creativos de 30B). La comparación se limita al modelo base y a la versión intermedia decensurada.

## Limitaciones y advertencias

- El proceso de abliteración elimina las direcciones de rechazo, lo que puede producir contenido inapropiado, ofensivo o no seguro sin filtros; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- La abliteración puede degradar capacidades generales del modelo (razonamiento, matemáticas, código) al modificar pesos en las capas 30 a 48; no se han publicado evaluaciones que cuantifiquen esta posible degradación.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa con apariencia de veracidad, especialmente en tareas factuales.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano u otros idiomas no está garantizado.
- Ambigüedad de licencia: se declara Apache 2.0 pero se enlaza a la licencia Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial; conviene verificar los términos antes de un despliegue en producción.
- El modelo está orientado a escritura creativa y rol, no a tareas de precisión (código, matemáticas, extracción de datos); su uso en esos dominios no está validado.
- La model card indica que el autor original (llmfan46) ha alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que podría afectar a la disponibilidad futura de los archivos.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/streetbike-T/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic-GGUF
- Modelo base (finetune): https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Versión decensurada intermedia: https://huggingface.co/google/gemma-4-31B-it-uncensored-heretic
- Herramienta Hereetic: https://github.com/p-e-w/heretic
- Método Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
