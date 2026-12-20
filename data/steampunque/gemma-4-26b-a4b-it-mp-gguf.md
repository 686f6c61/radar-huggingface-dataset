# steampunque/gemma-4-26B-A4B-it-MP-GGUF

## Resumen

`steampunque/gemma-4-26B-A4B-it-MP-GGUF` es una cuantización GGUF de precisión mixta del modelo `google/gemma-4-26B-A4B-it`, un modelo de Google de arquitectura MoE con capacidades de visión y razonamiento. El autor, steampunque, aplica un esquema de cuantización híbrido por capas (denominado MP, mixed precision) que combina niveles K de cuantización distintos en cada capa para reducir el tamaño del fichero manteniendo el rendimiento.

El modelo base es un MoE con 26B de parámetros totales y 4B activos (de ahí la nomenclatura A4B), con soporte multimodal (texto e imagen mediante un proyector multimedia incluido en el repositorio) y un modo de razonamiento activable mediante la etiqueta think. El repositorio distribuye varias variantes cuantizadas (Q4_E_H, Q4_P_H, Q6_K_H) más un asistente MTP para decodificación especulativa, con tamaños que van de 16,1e9 a 22,6e9 bytes según la variante.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 26B en GPUs de consumo (24 GB de VRAM) gracias a las variantes Q4 y Q6_K_H, con cuantizaciones que el autor reporta como superiores a Q4_K_M estándar en perplejidad modificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capas de atención y SSM, multimodal (visión) |
| Parametros totales | 26B (según nomenclatura del modelo base); el recuento no está verificado |
| Parametros activos | 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF K-quants por capa: Q3_K, Q4_K, Q5_K, Q6_K, Q8_0; embeddings Q5_K/Q6_K; output tensor Q6_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes Q4_E_H, Q4_P_H, Q6_K_H y asistente MTP Q4_E_H) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un modelo MoE (mixture of experts) con 26B de parámetros totales y 4B activos por token. La definición de capas del cuantizador revela la presencia de capas de atención (`attn_q`, `attn_k`, `attn_v`, `attn_o`), capas SSM (`ssm`) y capas de feed-forward con expertos (`ffn_g`, `ffn_u`, `ffn_d`), lo que indica una arquitectura híbrida atención/SSM con expertos. El modelo es multimodal: incluye un proyector multimedia (mmproj) para procesar imágenes y texto.

El autor describe el modelo base como un "vision capable moe RL model", es decir, con entrenamiento mediante aprendizaje por refuerzo. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre el proceso de RLHF/DPO. La cuantización MP aplica niveles K distintos por capa (por ejemplo, Q3_K en capas intermedias y Q5_K/Q6_K en las capas finales y embeddings) para equilibrar tamaño y calidad, evitando cuantizaciones IQ que ralentizan CPU y GPUs antiguas. La variante Q4_P_H añade padding a los tensores FFN para eliminar todos los tensores Q3_K.

## Capacidades

- Generación de texto y razonamiento con modo think activable mediante la etiqueta think como primer token del system prompt.
- Procesamiento multimodal: entrada de imágenes y texto mediante el proyector multimedia (mmproj) incluido en el repositorio.
- Generación de código: el autor reporta buen rendimiento en code gen con la variante Q6_K_H.
- Razonamiento multi-paso: el autor indica que las variantes resuelven un conjunto de prompts de razonamiento curado, en su mayoría sin usar el bloque think.
- Decodificación especulativa mediante el asistente MTP disponible en el repositorio (comparte contexto con el modelo principal, sin overhead de KV, ~0,3B de parámetros adicionales).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: las variantes Q4_E_H (16,1e9 bytes) y Q6_K_H (17,5e9 bytes) caben en una GPU de 24 GB de VRAM con contexto amplio, permitiendo ejecutar un MoE de 26B en equipos con RTX 4090 o similares.
- Análisis de imágenes con razonamiento: el modelo puede procesar imágenes junto con texto gracias al proyector multimedia y generar respuestas razonadas, útil para tareas de descripción, extracción de información o QA visual.
- Generación de código asistida: el autor reporta buen rendimiento en code gen con Q6_K_H, adecuado para autocompletado y generación de código en entornos locales.
- Razonamiento complejo con modo think: activando la etiqueta think en el system prompt, el modelo genera un bloque de razonamiento interno útil para problemas matemáticos o de lógica que requieren cadena de pensamiento.
- Despliegue con decodificación especulativa: el asistente MTP permite acelerar la generación sin overhead de KV, útil en aplicaciones interactivas con latencia sensible.
- Evaluación comparativa de cuantizaciones: el repositorio incluye varias variantes con métricas de perplejidad modificada, útil para investigadores que quieran comparar el impacto de la cuantización por capas en un MoE multimodal.

## Benchmarks y rendimiento

El autor proporciona una tabla comparativa de perplejidad modificada (PPL) entre variantes de cuantización:

| Cuantización | Tamaño (bytes) | PPL modificada | Comentario |
|---|---|---|---|
| Q4_K_M | 16,8e9 | 15,1 | Referencia estándar |
| Q4_E_H | 16,1e9 | 14,5 | 0,7B más pequeño que Q4_K_M |
| Q4_P_H | 16,7e9 | 14,5 | Tamaño ~ Q4_K_M, todos los tensores K |
| Q6_K | 22,6e9 | 13,7 | Referencia Q6_K |
| Q6_K_H | 17,5e9 | 14,2 | 5G más pequeño que Q6_K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_E_H ~16,1 GB de pesos; Q4_P_H ~16,7 GB; Q6_K_H ~17,5 GB; Q6_K ~22,6 GB. Añadir overhead de contexto KV y el proyector multimedia.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes Q4 y Q6_K_H con contexto amplio; A100/H100 para despliegues de mayor escala o contexto extendido.
- Cabe en GPU de consumo: sí, las variantes Q4_E_H, Q4_P_H y Q6_K_H caben en 24 GB de VRAM con offload completo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El asistente MTP permite decodificación especulativa para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-26B-A4B-it-MP-GGUF (esta ficha) | 26B totales / 4B activos (MoE) | no disponible | apache-2.0 | GGUF en HF |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos (MoE) | no disponible | no disponible | HF |
| Q4_K_M estándar de gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | apache-2.0 | GGUF en HF |

No se dispone de datos de benchmarks estándar para comparar el rendimiento con alternativas de la misma categoría; la única comparación disponible es la tabla de perplejidad modificada entre variantes de cuantización del propio repositorio.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- La perplejidad reportada es "modificada" y no equivale a benchmarks estándar; los resultados de evaluación del autor se basan en un conjunto curado de prompts de razonamiento, no en benchmarks públicos.
- El modo think requiere tokenizar la etiqueta think como primer token del system prompt; sin ella, el modelo no genera bloque de razonamiento.
- La cuantización Q4_E_H incluye tensores Q3_K en capas intermedias, lo que puede degradar la calidad en tareas sensibles; Q4_P_H elimina Q3_K pero iguala el tamaño de Q4_K_M.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de licencia más allá de apache-2.0.
- El modelo es multimodal y requiere el proyector multimedia (mmproj) para entradas de imagen; sin él, solo procesa texto.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/gemma-4-26B-A4B-it-MP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
