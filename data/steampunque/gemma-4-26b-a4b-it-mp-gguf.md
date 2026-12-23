# steampunque/gemma-4-26B-A4B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-26B-A4B-it-MP-GGUF` es una cuantización GGUF de precisión mixta del modelo `google/gemma-4-26B-A4B-it`, un modelo MoE (mixture of experts) de Google con capacidad de visión e instrucción (it). El autor, steampunque, aplica una estrategia de cuantización por capas con niveles K (Q3_K, Q4_K, Q5_K, Q6_K) para reducir el tamaño de los pesos manteniendo la calidad, evitando cuantizaciones IQ que penalizan el rendimiento en CPU u GPU antiguas.

El repositorio ofrece varias variantes (Q4_E_H, Q4_P_H, Q6_K_H y un asistente MTP para decodificación especulativa) con tamaños que van de aproximadamente 16,1e9 a 22,6e9 bytes de pesos efectivos, según los datos del autor. La variante Q6_K_H se dimensiona para caber en 24 GB de VRAM con el mayor contexto posible, lo que la hace relevante para despliegue local en GPU de consumo.

La licencia declarada es Apache 2.0 y el repositorio incluye el archivo `mmproj` necesario para el procesamiento de imágenes. La información sobre arquitectura interna, idiomas y benchmarks proviene exclusivamente de la model card del cuantizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) híbrido con capas SSM y atención; modelo base Gemma 4 26B A4B |
| Parámetros totales | 26B (según el nombre del modelo base) |
| Parámetros activos | A4B (aproximadamente 4B activos, según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con precisión mixta por capas: Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, F16, F32; variantes Q4_E_H, Q4_P_H, Q6_K_H y asistente MTP Q4_E_H |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamaños de pesos declarados por el autor:

| Variante | Tamaño (bytes de pesos) | PPL modificada |
|---|---|---|
| Q4_K_M (referencia) | 16,8e9 | 15,1 |
| Q4_E_H | 16,1e9 | 14,5 |
| Q4_P_H | 16,7e9 | 14,5 |
| Q6_K (referencia) | 22,6e9 | 13,7 |
| Q6_K_H | 17,5e9 | 14,2 |

## Arquitectura y entrenamiento

El modelo base es un MoE de Google con capas de atención y capas SSM (state space model), según los tipos de capa declarados en la receta de cuantización (`attn_q`, `attn_k`, `attn_v`, `attn_o`, `ssm`, `ffn_g`, `ffn_u`, `ffn_d`). El nombre indica 26B parámetros totales con aproximadamente 4B activos. El autor menciona que el modelo es de tipo RL (refuerzo/razonamiento) y con capacidad de visión, y que debe usarse junto con las capas del proyector multimedia (`mmproj`) para procesar imágenes y texto.

La cuantización emplea niveles K por capa con definiciones extendidas (`Q4_K_554`, `Q5_K_665`, etc.), embeddings en Q5_K o Q6_K y tensor de salida en Q6_K. La variante Q4_P_H aplica padding a los tensores FFN para eliminar por completo las cuantizaciones Q3_K, con longitudes de experto ajustadas a 768 y de FFN a 2304. El autor también publica un asistente MTP (multi-token prediction) que comparte contexto con el modelo principal, sin sobrecarga de KV cache, y ocupa aproximadamente 0,3B de VRAM adicionales para habilitar decodificación especulativa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento opcional: el modelo emite por defecto un bloque de razonamiento vacío y solo lo rellena si el prompt de sistema incluye el token especial de pensamiento como primer token.
- Procesamiento de imágenes y texto con salida de texto, mediante el archivo `mmproj` incluido en el repositorio.
- Generación de código, según las pruebas del autor con prompts de generación de código.
- Razonamiento multi-paso con el bloque de pensamiento activado.
- Decodificación especulativa mediante el asistente MTP publicado en el mismo repositorio.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo de 24 GB: la variante Q6_K_H (17,5e9 bytes de pesos) está dimensionada por el autor para caber en 24 GB de VRAM con el mayor contexto posible, lo que permite ejecutar un MoE de 26B con calidad cercana a Q6_K en una RTX 4090 o similar.
- Asistente multimodal en local: combinando el GGUF con el `mmproj` del repositorio, se pueden procesar imágenes y texto para tareas de descripción, extracción de información o preguntas sobre documentos escaneados sin enviar datos a la nube.
- Generación de código asistida: el autor reporta buen rendimiento en generación de código con las variantes Q6_K_H y Q4_P_H, adecuadas para integrarse en editores o pipelines locales con llama.cpp.
- Razonamiento con modo de pensamiento: para tareas que requieren cadenas de razonamiento, se activa el bloque de pensamiento mediante el token especial en el prompt de sistema, útil en problemas matemáticos o de lógica.
- Inferencia acelerada con decodificación especulativa: cargando el asistente MTP (aproximadamente 0,3B de VRAM adicional) junto al modelo principal, se reduce la latencia de generación sin sobrecarga de KV cache.
- Evaluación y benchmarking de cuantizaciones: el repositorio documenta recetas completas de capas y métricas de perplejidad modificada, lo que permite reproducir y comparar variantes Q4_E_H, Q4_P_H y Q6_K_H en hardware propio.
- Servidores compatibles con endpoints: el tag `endpoints_compatible` indica que el GGUF puede servirse en infraestructuras de inferencia compatibles con endpoints, útil para pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta perplejidad modificada (PPL) para las variantes:

| Variante | Tamaño (bytes de pesos) | PPL modificada |
|---|---|---|
| Q4_K_M | 16,8e9 | 15,1 |
| Q4_E_H | 16,1e9 | 14,5 |
| Q4_P_H | 16,7e9 | 14,5 |
| Q6_K | 22,6e9 | 13,7 |
| Q6_K_H | 17,5e9 | 14,2 |

El autor indica que la PPL es modificada y remite a una discusión no incluida en la información proporcionada. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada: según los tamaños de pesos declarados, Q4_E_H requiere aproximadamente 16,1 GB solo para pesos; Q4_P_H, unos 16,7 GB; Q6_K_H, unos 17,5 GB; Q6_K, unos 22,6 GB. A esto hay que sumar KV cache y buffers de contexto, no cuantificados en la información disponible.
- GPU recomendadas: el autor dimensiona Q6_K_H para 24 GB de VRAM (por ejemplo, RTX 4090 o A5000). Las variantes Q4 caben en GPU de 24 GB con margen para contexto.
- GPU de consumo: sí, las variantes Q4 y Q6_K_H están pensadas para GPU de 24 GB; no hay datos para GPU de 16 GB o menos.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF y endpoints; el autor evita cuantizaciones IQ para no penalizar CPU o GPU antiguas.
- Latencia y throughput: no disponible. El asistente MTP permite decodificación especulativa con aproximadamente 0,3B de VRAM adicional y sin sobrecarga de KV cache, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-MP-GGUF (Q6_K_H) | 26B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | Cuantización mixta; 17,5e9 bytes de pesos; PPL 14,2 |
| gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original de Google; sin cuantizar |
| Q4_K_M del mismo modelo | 26B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | Referencia estándar; 16,8e9 bytes; PPL 15,1 |
| Q6_K del mismo modelo | 26B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | 22,6e9 bytes; PPL 13,7; mayor tamaño |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La información sobre el modelo base (contexto, idiomas, datos de entrenamiento) no está disponible en esta ficha; debe consultarse la model card de `google/gemma-4-26B-A4B-it`.
- El modo de pensamiento requiere el token especial de pensamiento como primer token del prompt de sistema, tokenizado correctamente; sin él, el modelo emite un bloque de razonamiento vacío.
- Las métricas de calidad son perplejidad modificada sobre un conjunto reducido de prompts curados por el autor, no benchmarks estandarizados; el rendimiento en producción puede diferir.
- La variante Q4_E_H emplea capas Q3_K en varias capas intermedias, lo que puede degradar tareas sensibles a precisión; el autor recomienda Q4_P_H o Q6_K_H cuando el margen de VRAM lo permite.
- La cuantización Q4_P_H aplica padding a tensores FFN, lo que aumenta el tamaño hasta aproximadamente el de Q4_K_M.
- El asistente MTP añade aproximadamente 0,3B de VRAM y debe cargarse como modelo separado para la decodificación especulativa.
- Licencia Apache 2.0 declarada por el cuantizador; deben verificarse las condiciones de uso del modelo base de Google antes de uso comercial.
- No hay información sobre sesgos, riesgo de alucinación ni restricciones idiomáticas específicas.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/gemma-4-26B-A4B-it-MP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
