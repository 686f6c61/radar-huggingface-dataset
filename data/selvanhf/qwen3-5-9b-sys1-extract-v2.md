# selvanhf/qwen3.5-9b-sys1-extract-v2

## Resumen

`selvanhf/qwen3.5-9b-sys1-extract-v2` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-9B-Base`, publicado por el usuario selvanhf. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (image-text-to-text) orientado, por el nombre del repositorio, a tareas de extraccion de informacion estructurada a partir de documentos o imagenes. El modelo hereda la arquitectura hibrida de Qwen3.5, que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa, y un codificador de vision para el procesamiento de imagenes.

El modelo base Qwen3.5-9B, desarrollado por el equipo Qwen (Alibaba), incorpora un entrenamiento de fusion temprana multimodal, una arquitectura hibrida eficiente y soporte para 201 idiomas y dialectos. Cuenta con 9.653 millones de parametros totales y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. El fine-tune publicado mantiene la licencia Apache 2.0 del modelo original.

La relevancia de este modelo radica en su especializacion: mientras que el modelo base es un modelo generalista, esta version parece estar orientada a la extraccion de campos estructurados desde documentos, un caso de uso muy demandado en automatizacion de procesos empresariales. Sin embargo, al tratarse de un repositorio sin descargas ni interacciones, no hay evidencia publica sobre la calidad del ajuste ni sobre los datos utilizados para el mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Gated Attention, mas codificador de vision |
| Parametros totales | 9.653.104.368 (9B) |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el fine-tune; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-9B es un transformer hibrido con 32 capas organizadas en un patron de 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet (atencion lineal) seguidos de 1 sub-bloque de Gated Attention (atencion completa). La dimension oculta es de 4096, con una dimension intermedia de la red feed-forward de 12288. El Token Embedding y la salida LM tienen un tamano de 248320 (con padding). La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza de 128. La Gated Attention emplea 16 cabezas para Q y 4 para KV, con dimension de cabeza de 256 y dimension de Rotary Position Embedding de 64. El modelo incluye un codificador de vision y fue entrenado con prediccion multi-token (MTP) en varios pasos.

El modelo base fue entrenado en dos fases: pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales y escalado de aprendizaje por refuerzo en entornos multi-agente. No se dispone de informacion sobre el proceso de ajuste fino especifico de esta version `sys1-extract-v2`: no se conocen los datos utilizados, el numero de tokens de entrenamiento, ni si se emplearon tecnicas como RLHF o DPO. El nombre del repositorio sugiere una especializacion en extraccion de informacion, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-9B, con resultados destacados en MMLU-Pro (82,5) y MMLU-Redux (91,0).
- Procesamiento de imagenes: pipeline image-text-to-text, con codificador de vision integrado para tareas que combinan imagen y texto.
- Extraccion de informacion: por el nombre del repositorio (`sys1-extract-v2`), se infiere una especializacion en extraccion de datos estructurados, aunque no hay documentacion que lo detalle.
- Soporte multilingue: el modelo base declara 201 idiomas y dialectos; el fine-tune no especifica idiomas.
- Tool calling y function calling: no confirmado en la informacion disponible, aunque el modelo base Qwen3.5 esta orientado a agentes y razonamiento multi-paso.
- Razonamiento multi-paso y agentes: el modelo base fue entrenado con RL escalado en entornos multi-agente, lo que sugiere capacidades agenticas.
- Modo thinking: no confirmado para este fine-tune; el modelo base Qwen3.5 incluye variantes Thinking.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo puede procesar imagenes de documentos y extraer campos estructurados (importes, fechas, proveedores) gracias a su codificador de vision y su especializacion aparente en extraccion.
- Digitalizacion de formularios manuscritos: con capacidad image-text-to-text, puede transcribir y estructurar informacion de formularios escaneados, reduciendo la intervencion manual en procesos de digitalizacion.
- Procesamiento de contratos y documentos legales: la ventana de contexto de 262.144 tokens permite analizar documentos extensos y extraer clausulas o metadatos relevantes en una sola pasada.
- Automatizacion de atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o imagenes, combinando comprension visual y generacion de texto.
- Analisis de documentos tecnicos y manuales: extraccion de especificaciones, tablas y diagramas de manuales escaneados para alimentar bases de conocimiento o sistemas de gestion documental.
- Enriquecimiento de datos en pipelines ETL: integracion del modelo en flujos de extraccion, transformacion y carga para convertir documentos no estructurados en registros estructurados listos para bases de datos.
- Moderacion de contenido visual con contexto textual: analisis de imagenes acompanadas de texto para clasificar o extraer informacion sensible en entornos de moderacion.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base Qwen3.5-9B, no al fine-tune. Se presentan a continuacion los resultados publicados en la model card del modelo base:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 91,0 | no disponible |

No se han publicado resultados de benchmarks especificos para el fine-tune `selvanhf/qwen3.5-9b-sys1-extract-v2` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653 millones de parametros, en precision FP16 se requieren aproximadamente 19,3 GB de VRAM (coincide con el tamano del repo). En cuantizacion de 8 bits, unos 10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 (40 GB u 80 GB), H100, L40S o RTX 4090 (24 GB) para FP16. Para cuantizaciones de 4 bits, tarjetas consumer como RTX 3090, RTX 4080 o RTX 4070 Ti con 12-16 GB podrian ser suficientes.
- Cabe en GPU consumer: si, en configuraciones cuantizadas. En FP16 requiere al menos 24 GB, por lo que una RTX 4090 es el minimo recomendado para precision completa.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card del modelo base. No se confirma soporte para llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. La arquitectura hibrida con Gated DeltaNet esta disenada para inferencia de alto rendimiento y baja latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | 262.144 tokens (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE, 3B activos) | no disponible | 80,9 | no disponible | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | 79,1 | Apache 2.0 | Hugging Face |

El fine-tune `selvanhf/qwen3.5-9b-sys1-extract-v2` comparte las especificaciones del modelo base Qwen3.5-9B en parametros, contexto y licencia, pero no dispone de benchmarks propios publicados.

## Limitaciones y advertencias

- Ausencia de documentacion: el repositorio no incluye model card propia ni detalles sobre el proceso de ajuste fino, los datos utilizados o las metricas de evaluacion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion inexacta, especialmente en tareas de extraccion donde los campos no esten claramente presentes en la imagen.
- Sesgos conocidos: no documentados para este fine-tune; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Limitaciones de idioma: el fine-tune no especifica idiomas soportados; aunque el modelo base declara 201 idiomas, el ajuste fino podria haber reducido el rendimiento en idiomas no representados en sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de ajuste fino, no documentados.
- Falta de validacion externa: con 0 descargas y 0 likes, no hay evidencia de que el modelo haya sido probado por la comunidad.
- Contexto extensible: la extension hasta 1.010.000 tokens puede requerir configuracion adicional y no esta garantizada su calidad en todos los casos.
- Compatibilidad: aunque se indica compatibilidad con vLLM, SGLang y KTransformers, no se ha verificado para este fine-tune concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/selvanhf/qwen3.5-9b-sys1-extract-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
