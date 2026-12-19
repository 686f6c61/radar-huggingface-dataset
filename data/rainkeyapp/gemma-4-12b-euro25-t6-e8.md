# RainKeyApp/gemma-4-12b-euro25-t6-e8

## Resumen

RainKeyApp/gemma-4-12b-euro25-t6-e8 es una conversión cuantizada para MLX del modelo Gemma 4 12B Base de Google, publicada por el usuario RainKeyApp. Se trata de una variante «text-only» derivada de un modelo multimodal original, en la que se han eliminado las capacidades de visión y se ha aplicado una poda de vocabulario conocida como Euro-25, que reduce el vocabulario canónico a 179.712 tokens. El resultado es un checkpoint orientado a inferencia local en Apple Silicon mediante la librería MLX.

La cuantización emplea un esquema mixto: el tronco (trunk) en Q6 con grupos de 32 y los embeddings y la cabeza de salida (tied embed_tokens/lm_head) en Q8 con grupos de 64, ambos con cuantización afín de MLX. El repositorio ocupa 10,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del propio modelo base.

El interés de esta ficha radica en que documenta una variante de cuantización muy específica (poda de vocabulario y precisión mixta) de un modelo Gemma 4 de 12 mil millones de parámetros, pensada para reducir el tamaño en disco y en memoria sin renunciar a la precisión del vocabulario de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, tipo gemma4_text); detalles internos no disponibles |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6-g32 (tronco) y Q8-g64 (embeddings y lm_head), cuantización afín de MLX; 6-bit indicado en tags |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Base de Google, un transformer de la familia Gemma 4. La información disponible no detalla el número de capas, la dimensión de los estados ocultos, el mecanismo de atención ni los datos de entrenamiento (tokens, composición del corpus, uso de RLHF o DPO). Tampoco se indica si el modelo base incorpora innovaciones como atención lineal o decodificación especulativa.

La variante publicada por RainKeyApp introduce dos modificaciones sobre el modelo base: por un lado, elimina el componente multimodal para dejar únicamente el submodelo de texto (gemma4_text); por otro, aplica una poda de vocabulario denominada Euro-25, que fija el vocabulario canónico en 179.712 tokens. Sobre esa base se aplica una cuantización mixta en MLX: el tronco se cuantiza a 6 bits con grupos de 32 y los embeddings y la cabeza de salida (con pesos atados) a 8 bits con grupos de 64. No se especifica el método de calibración ni el impacto medido de la poda en la perplejidad.

## Capacidades

- Generación de texto en modo text-only (las capacidades multimodales del modelo base han sido eliminadas).
- Razonamiento y generación de código: capacidades esperables de un modelo Gemma 4 de 12B, aunque no se documentan evaluaciones específicas en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la poda de vocabulario Euro-25 sugiere un sesgo hacia idiomas europeos, pero no se detalla.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización Q6/Q8 permiten ejecutar el modelo en Macs con memoria unificada, aprovechando la aceleración nativa de MLX sin necesidad de GPUs dedicadas.
- Prototipado de aplicaciones de texto en entornos de desarrollo con macOS: el checkpoint de 10,3 GB cabe en equipos con 16-24 GB de memoria unificada, lo que facilita pruebas de generación de texto y asistentes locales.
- Evaluación de técnicas de poda de vocabulario: la variante Euro-25 sirve como caso de estudio para medir el efecto de reducir el vocabulario a 179.712 tokens sobre la calidad de generación en distintos idiomas.
- Despliegue de asistentes de texto sin componente visual: al haberse eliminado el módulo multimodal, el modelo es adecuado para pipelines donde solo se necesita texto y se quiere ahorrar memoria frente al modelo base completo.
- Investigación sobre cuantización mixta: la combinación Q6-g32 en el tronco y Q8-g64 en embeddings permite analizar el compromiso entre tamaño y precisión de la cabeza de salida.
- Generación de texto en aplicaciones con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integración en productos comerciales sin obligaciones de atribución adicionales más allá de las estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 10,3 GB en disco; en inferencia se necesita aproximadamente esa cantidad más el overhead de ejecución (estimación orientativa de 11-13 GB de memoria unificada o VRAM).
- GPU recomendadas: no se especifican; el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4).
- Compatibilidad con GPU consumer: en Macs con memoria unificada de 16 GB o superior es viable; en GPUs NVIDIA no es el formato nativo (requeriría conversión).
- Opciones de despliegue: MLX (librería nativa del checkpoint); no se documentan conversiones a GGUF, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RainKeyApp/gemma-4-12b-euro25-t6-e8 | 12B (no verificado) | No disponible | Apache 2.0 | safetensors (MLX) | Text-only, vocabulario podado a 179.712, Q6/Q8 |
| Gemma 4 12B Base (Google) | 12B | No disponible | Apache 2.0 | safetensors | Modelo base multimodal original |
| Otras cuantizaciones de Gemma 4 12B | 12B | No disponible | Apache 2.0 | GGUF, MLX, etc. | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (12B) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño exacto de pesos ni los requisitos de VRAM a partir de él.
- La poda de vocabulario Euro-25 puede degradar la calidad en idiomas no europeos o con alfabetos poco representados en el vocabulario resultante; no se aportan métricas al respecto.
- Al eliminar el componente multimodal, el modelo no puede procesar imágenes, audio ni vídeo.
- No se documentan datos de entrenamiento, calibración de cuantización ni evaluaciones de seguridad; el riesgo de alucinación es el propio de un modelo de 12B sin ajuste específico documentado.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base de Google; conviene revisar los términos de Gemma 4 si existen restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en producción.
- No se especifican idiomas soportados ni longitud de contexto; ambos datos son críticos para planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/gemma-4-12b-euro25-t6-e8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
