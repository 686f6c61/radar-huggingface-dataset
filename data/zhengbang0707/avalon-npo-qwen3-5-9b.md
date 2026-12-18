# zhengbang0707/AVALON-NPO-Qwen3.5-9B

## Resumen

AVALON-NPO-Qwen3.5-9B es un checkpoint de ajuste fino multimodal publicado por el usuario zhengbang0707 sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un artefacto de investigación orientado a la alineación de seguridad multimodal, entrenado con el esquema VLGuard y la técnica NPO (Negative Preference Optimization, según la nomenclatura del identificador), en el paso de optimizador 154. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas combinadas de imagen y texto y genera texto.

El checkpoint tiene 9.409.813.744 parámetros en pesos completos según los metadatos del Hub, un tamaño de repositorio de 18,8 GB y se distribuye en formato Transformers con pesos safetensors bajo licencia Apache 2.0. Incluye además el directorio de reanudación de DeepSpeed en `training_state/checkpoint-154/`, lo que lo convierte en un artefacto reproducible para investigación en alineación de seguridad.

Su relevancia es acotada pero específica: sirve como referencia para estudiar cómo el ajuste con VLGuard y NPO modifica el comportamiento de rechazo y la robustez frente a peticiones dañinas en modelos vision-language, y permite reproducir o continuar el entrenamiento desde el paso 154. No es un modelo de propósito general listo para producción: las métricas de descargas y likes son cero y la model card no documenta idiomas, cuantizaciones ni resultados numéricos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo base de 9,4 mil millones de parámetros con capacidad de procesamiento de imagen y texto. Sobre esa base se aplica el esquema de entrenamiento VLGuard, un conjunto de datos y protocolo de alineación de seguridad para modelos vision-language, combinado con NPO (Negative Preference Optimization), una variante de optimización de preferencias que penaliza las respuestas no deseadas frente a las preferidas. El checkpoint corresponde al paso de optimizador 154 y el estado de reanudación de DeepSpeed se conserva en `training_state/checkpoint-154/`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset más allá de la referencia a VLGuard, ni si hubo fases adicionales de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El autor indica que el artefacto fue evaluado en VLGuard y en HarmBench multimodal, y advierte que los resultados de seguridad dependen de la petición, la imagen y el contexto de decodificación.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y conversación multimodal.
- Alineación de seguridad entrenada con VLGuard y NPO, orientada a reducir respuestas dañinas ante entradas visuales y textuales.
- Capacidad de razonamiento y generación de texto heredada del modelo base Qwen3.5-9B, aunque no se documentan capacidades específicas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el Hub no declara idiomas.
- Modo de pensamiento (etiquetas think), visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación en alineación de seguridad multimodal: el checkpoint permite reproducir y analizar el efecto de VLGuard y NPO sobre el comportamiento de rechazo en modelos vision-language, comparando el paso 154 con el modelo base.
- Evaluación de robustez frente a jailbreaks visuales: se puede usar como sujeto de pruebas en HarmBench multimodal para medir la tasa de cumplimiento de peticiones dañinas con imágenes adversarias.
- Continuación de entrenamiento: el directorio `training_state/checkpoint-154/` permite reanudar el ajuste con DeepSpeed sin partir de cero, útil para experimentos de ablación sobre hiperparámetros de NPO.
- Estudio de degradación de capacidades: al ser un ajuste de seguridad sobre un modelo de 9,4B, sirve para medir el coste en tareas generales (razonamiento, descripción de imágenes) tras la alineación.
- Generación de datasets de preferencias: el modelo puede emplearse para producir pares de respuestas seguras e inseguras que alimenten pipelines de entrenamiento posteriores.
- Referencia en auditorías de modelos: como artefacto Apache 2.0 con pesos abiertos, puede inspeccionarse para analizar sesgos y comportamientos de rechazo antes de desplegar variantes derivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que el checkpoint fue evaluado en VLGuard y HarmBench multimodal, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 9,4B en bf16, el peso ronda los 18,8 GB, por lo que se necesitarían aproximadamente 20-24 GB de VRAM para cargarlo sin cuantizar.
- GPU recomendadas: no disponibles. Por tamaño, encajaría en A100 40/80 GB, H100 o RTX 4090 de 24 GB en bf16 ajustado, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con bf16 y en GPUs de 16 GB solo con cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: Transformers (librería declarada) y endpoints compatibles según los tags del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVALON-NPO-Qwen3.5-9B | 9,41B | No disponible | Alineación de seguridad multimodal (VLGuard + NPO) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9,41B | No disponible | Modelo base multimodal | No disponible en esta ficha | Hugging Face |
| Alternativas de alineación de seguridad multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas; la única comparación fiable es con el modelo base Qwen/Qwen3.5-9B, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste de seguridad no elimina la posibilidad de generar contenido incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el artefacto se presenta como investigación.
- Caveat para producción: es un checkpoint intermedio (paso 154) con 0 descargas y 0 likes, sin benchmarks publicados; no se recomienda su despliegue en producción sin evaluación propia.
- Los resultados de seguridad dependen explícitamente de la petición, la imagen y el contexto de decodificación, según advierte el autor.
- El repositorio incluye el estado de DeepSpeed (`training_state/checkpoint-154/`), lo que incrementa el tamaño a 18,8 GB y puede confundir a quien solo quiera los pesos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/zhengbang0707/AVALON-NPO-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
