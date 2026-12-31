# tensorwire/Qwen4-35B-A3B-UD-Q4_K_S

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba Cloud), con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica su nombre comercial. Esta ficha corresponde a una conversión realizada por tensorwire a partir de la cuantización UD-Q4_K_S publicada por Unsloth, adaptada al formato propietario del motor Tensorwire.

El modelo resuelve tareas de generación de texto, razonamiento y conversación con un coste computacional reducido gracias a su arquitectura MoE. La versión aquí descrita reorganiza los pesos en un fichero por capa (40 ficheros `L00000.safetensors` a `L00039.safetensors`) y añade una tabla de n-gramas (`ple-iq4nl-open`, 11,5 GB) ordenada por frecuencia de consulta sobre textos públicos. El conjunto completo ocupa 34,58 GB (22,42 GB sin la tabla de n-gramas).

Es relevante ahora porque demuestra un nuevo formato de empaquetado de pesos cuantizados orientado a motores de inferencia específicos, distinto del estándar GGUF de llama.cpp, y porque permite ejecutar un modelo MoE de 35B con requisitos de memoria muy inferiores a los de un modelo denso equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags `qwen4_moe`; detalles no disponibles) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q5_K, IQ4_XS, Q8_0, Q6_K, IQ4_NL, F32, BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (layout Tensorwire, un fichero por capa) + tabla de n-gramas `ple-iq4nl-open` |

Distribución de tensores por tipo almacenado:

| Tipo | Tensores | GB |
|---|---|---|
| Q4_K | 16384 | 9,66 |
| Q5_K | 10240 | 7,38 |
| IQ4_XS | 4096 | 2,28 |
| Q8_0 | 552 | 1,86 |
| Q6_K | 1 | 0,42 |
| IQ4_NL | 1 | 0,29 |
| F32 | 325 | 0,09 |
| BF16 | 12 | 0,07 |

## Arquitectura y entrenamiento

La arquitectura es MoE según la etiqueta `qwen4_moe` del repositorio. Los expertos están cuantizados en Q4_K, IQ4_XS y Q5_K; la cabeza de salida en Q6_K; el embedding en IQ4_NL. La mayoría de las matrices restantes están en Q8_0 y doce matrices pequeñas en BF16. Las normas, los routers y otros tensores pequeños están en FP32. Cada experto tiene sus propios tres tensores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que la model card de esta conversión no los detalla.

La innovación técnica principal de esta conversión es el empaquetado en un fichero por capa y la tabla de n-gramas `ple-iq4nl-open`, con 160.003.584 filas de 128 pesos en IQ4_NL (11,5 GB), ordenada por frecuencia de consulta sobre C4 (allenai/c4, ODC-BY-1.0), OpenAssistant OASST2 (Apache-2.0) y código fuente de Go, Rust, TypeScript, CPython, React y Kubernetes. Cada fila conserva sus bytes originales y `remap.bin` indica su nueva posición. Los códigos y escalas se copiaron de Unsloth sin recuantizar. El modelo original incluye un tower de visión y una capa de draft que no están presentes en esta conversión.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y matemáticas: capacidad esperada por el tipo de modelo, aunque no hay datos de benchmarks en la información disponible.
- Generación de código: no confirmada explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Capacidades especiales: la conversión es solo de texto; el tower de visión y la capa de draft del original no están incluidos. No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Generación de texto conversacional en local: el modelo puede servir como backend de chat en un motor Tensorwire, aprovechando la cuantización 4-5 bits para reducir la memoria necesaria frente a los pesos originales.
- Evaluación de motores de inferencia alternativos: útil para comparar el rendimiento del formato Tensorwire frente a GGUF en llama.cpp con el mismo modelo base cuantizado por Unsloth.
- Despliegue en entornos con memoria limitada: al ser MoE con aproximadamente 3B parámetros activos, la inferencia es más rápida que la de un modelo denso de 35B, lo que permite servir texto en GPUs de gama media.
- Investigación sobre tablas de n-gramas y factorización de embeddings: la tabla `ple-iq4nl-open` ordenada por frecuencia de consulta permite estudiar el impacto del orden de filas en el rendimiento de la inferencia.
- Procesamiento de código y documentación técnica: la tabla de n-gramas se ordenó con corpus de código (Go, Rust, TypeScript, CPython, React, Kubernetes), lo que sugiere un sesgo hacia ese dominio, aunque no hay benchmarks que lo confirmen.
- Integración en pipelines de generación de texto por lotes: el formato de un fichero por capa facilita la carga selectiva de capas y la gestión de memoria en servidores con almacenamiento rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones del modelo original pertenecen a los pesos originales en el software del fabricante, no a esta conversión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 34,58 GB con la tabla de n-gramas y 22,42 GB sin ella; el tamaño en memoria durante la inferencia depende del motor y del formato de caché, que la model card indica que puede ser menor que en otro software.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamaño del conjunto (22,42 GB sin tabla) sugiere que no cabe en GPUs de 16 GB o menos, pero no hay datos oficiales.
- Opciones de despliegue: requiere el motor Tensorwire (versión posterior a 1.0.3). No es compatible con llama.cpp, transformers ni vLLM en este layout; para esos programas debe usarse el repositorio original `unsloth/Qwen4-35B-A3B-GGUF`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen4-35B-A3B-UD-Q4_K_S | 35B totales / 3B activos (según nombre) | No disponible | Apache-2.0 | Safetensors (layout Tensorwire) | Solo motor Tensorwire |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (según nombre) | No disponible | Apache-2.0 | GGUF | llama.cpp y compatibles |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (según nombre) | No disponible | Apache-2.0 | Pesos originales | transformers, vLLM |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes. La diferencia principal es el formato y el motor de ejecución, no los pesos subyacentes, que provienen de la misma cuantización de Unsloth.

## Limitaciones y advertencias

- Los pesos de 4 a 8 bits son aproximados a los originales; las respuestas pueden diferir de las del modelo original.
- La conversión solo procesa texto: no incluye el tower de visión ni la capa de draft del modelo original.
- El motor puede almacenar la caché en un formato numérico más pequeño que otro software, lo que puede producir respuestas distintas a las de Unsloth en llama.cpp.
- Los benchmarks del modelo original no son aplicables a esta conversión.
- Requiere Tensorwire posterior a 1.0.3; no carga en llama.cpp, transformers ni vLLM.
- Riesgo de alucinación y sesgos: no se detallan en la información disponible, pero la model card remite a las limitaciones y riesgos del modelo original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la tabla de n-gramas se construyó con C4 (ODC-BY-1.0), cuyos usuarios quedan sujetos también a los términos de uso de Common Crawl.
- La ordenación de la tabla de n-gramas se basa en corpus públicos (C4, OASST2 y código fuente), lo que puede introducir sesgos hacia esos dominios.
- Qwen y Unsloth no han revisado esta conversión; es trabajo de tensorwire.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/Qwen4-35B-A3B-UD-Q4_K_S
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Licencia ODC-BY-1.0: https://opendatacommons.org/licenses/by/1-0/
