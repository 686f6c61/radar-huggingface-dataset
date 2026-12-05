# studio-rizi/Qwen4-35B-A3B-Uncensored-ja-fixed-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-oQ4e-mtp es una cuantización en 4 bits del modelo japonés sin censura `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed`, publicada por el usuario studio-rizi. El modelo original parte de la arquitectura Qwen4-35B-A3B, un transformer multimodal de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, al que se le ha aplicado un ajuste supervisado (SFT) sobre datasets en japonés. Esta versión concreta emplea el formato de cuantización oQ4e de oMLX v0.8.5, que preserva las cabezas MTP (multi-token prediction), el encoder de visión, las tablas de embeddings N-gram y el tokenizador original.

La relevancia de esta ficha radica en que documenta un caso de cuantización para el ecosistema Apple Silicon (MLX), orientada a ejecución local en hardware de consumo con memoria unificada. El modelo conserva capacidades multimodales (image-text-to-text) y está especializado en japonés, con datasets de instrucción como magpie-sft-v1.0, oasst1/oasst2 en japonés, dolly-15k-ja, datos de razonamiento de llm-jp y un conjunto de function calling japonés.

Se trata de un modelo derivado con licencia de solo uso no comercial, heredada del modelo fuente, lo que condiciona fuertemente su aplicabilidad en producción. El repositorio ocupa 35,2 GB y se distribuye en siete shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Qwen4-35B-A3B) con encoder de visión, atención mixta lineal/completa en 40 capas, 256 expertos (8 activos por token), cabezas MTP híbridas y embeddings N-gram con tabla PLE |
| Parametros totales | 56.823.261.843 (según safetensors); la model card indica 35B totales |
| Parametros activos | ~3B por token (8 de 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4-bit enhanced, imatrix-weighted); dtype no cuantizado bfloat16 |
| Idiomas soportados | Japonés (ja) |
| Licencia | other (solo uso no comercial; licencia heredada del modelo fuente, con Apache-2.0 del modelo base upstream preservada en LICENSE-APACHE-2.0-BASE) |
| Formato de pesos | safetensors (7 shards, ~35 GB), formato MLX |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Calibracion | 1024 muestras × 512 tokens (dataset oqe_code_multilingual), reutilización de imatrix |
| Version de cuantizacion | oMLX v0.8.5 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con encoder de visión. La arquitectura consta de 40 capas con atención mixta (lineal y completa), 256 expertos de los cuales 8 se activan por token, una cabeza MTP (multi-token prediction) híbrida de una capa basada en Lightning MTP, y embeddings N-gram de orden 3 con tabla PLE. Esta combinación busca reducir el coste de inferencia manteniendo capacidad, y la cabeza MTP permite decodificación especulativa para acelerar la generación.

El ajuste japonés se realizó sobre el modelo sin censura `Qwen4-35B-A3B-Uncensored`, empleando datasets de instrucción y conversación en japonés: llm-jp/magpie-sft-v1.0, llm-jp/oasst2-33k-ja, llm-jp/oasst1-21k-ja, llm-jp/databricks-dolly-15k-ja, llm-jp/llm-jp-4.1-thinking-sft-data y Tonari-no-usagi/Japanese_Function_Calling_Dataset. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO. La cuantización oQ4e se aplicó con calibración imatrix ponderada sobre 1024 muestras de 512 tokens, preservando explícitamente las cabezas MTP, las tablas N-gram, el encoder de visión, el tokenizador y la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en japonés.
- Razonamiento y resolución de problemas, con datos de entrenamiento de tipo thinking (llm-jp-4.1-thinking-sft-data).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, encoder de visión preservado).
- Function calling / tool calling, con dataset específico japonés de function calling.
- Capacidades de agente y razonamiento multi-paso (inferidas del entrenamiento con datos de thinking y function calling).
- Decodificación especulativa mediante cabezas MTP preservadas.
- Modelo sin censura (uncensored), orientado a reducir rechazos en dominios sensibles.
- Soporte multilingüe limitado: el ajuste se centra en japonés; no se documentan otras lenguas.

## Casos de uso

- Asistente conversacional en japonés: el modelo puede mantener diálogos multi-turno con contexto y matices culturales japoneses, gracias a su ajuste sobre oasst1/oasst2 y magpie en japonés.
- Análisis de documentos e imágenes en japonés: al conservar el encoder de visión, puede extraer información de capturas, formularios o diagramas y responder en japonés.
- Automatización de function calling en aplicaciones japonesas: integrable como motor de tool calling para APIs internas, aprovechando el dataset específico de function calling japonés.
- Prototipado de agentes locales en Apple Silicon: con MLX y las cabezas MTP, permite ejecutar un MoE multimodal de 35B en equipos con memoria unificada para pruebas de flujos agénticos.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento, sesgos y límites de seguridad en entornos controlados y no comerciales.
- Generación de contenido creativo en japonés: redacción de textos, guiones o material editorial donde se requiera un modelo menos restrictivo, siempre en contexto no comercial.
- Evaluación de cuantizaciones oQ4e: sirve como referencia para medir la pérdida de calidad de la cuantización 4-bit frente al BF16 original en tareas multimodales japonesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 35,2 GB en safetensors de 4 bits; se necesita al menos esa cantidad de memoria unificada más overhead para contexto y caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada (MLX); encaja en equipos con 48 GB o 64 GB de memoria unificada. No está pensado para GPUs CUDA convencionales en este formato.
- GPU de consumo: no aplica de forma directa al ser formato MLX; en GPUs NVIDIA requeriría conversión a otro formato (no documentada).
- Despliegue: oMLX v0.8.5 (auto-descubrimiento en ~/.omlx/models/), mlx-lm y mlx-vlm con soporte Qwen4 y trust_remote_code.
- Latencia y throughput: no disponibles; la presencia de cabezas MTP sugiere aceleración por decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| studio-rizi/Qwen4-35B-A3B-Uncensored-ja-fixed-oQ4e-mtp | 56,8B totales / ~3B activos | no disponible | other (no comercial) | MLX safetensors 4-bit | Cuantización oQ4e con MTP y visión |
| soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed | 35B totales / ~3B activos | no disponible | other (no comercial) | BF16 | Modelo fuente sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo base upstream, sin ajuste japonés |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Licencia de solo uso no comercial: prohibido el uso comercial; hereda términos del modelo fuente y de datasets con licencias CC-BY-SA-3.0 y CC-BY-NC-4.0.
- Modelo sin censura: puede generar contenido sensible, ofensivo o inapropiado; requiere filtrado y supervisión en cualquier despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad.
- Especialización en japonés: el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta.
- Cuantización 4-bit: posible degradación de calidad frente al BF16 original, especialmente en tareas de razonamiento o visión.
- Formato MLX: no es directamente portable a ecosistemas CUDA sin conversión adicional.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- La discrepancia entre los 35B declarados y los 56,8B reales en safetensors debe tenerse en cuenta al planificar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/studio-rizi/Qwen4-35B-A3B-Uncensored-ja-fixed-oQ4e-mtp
- Modelo fuente: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX: https://github.com/jundot/omlx
