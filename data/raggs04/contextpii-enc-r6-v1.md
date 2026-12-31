# Raggs04/contextpii-enc-r6-v1

## Resumen

`contextpii-enc-r6-v1` es un modelo encoder de clasificación de tokens (token classification) publicado por el usuario Raggs04 en Hugging Face. Se trata de un fine-tuning de `microsoft/deberta-v3-large` que etiqueta fragmentos de información personal identificable (PII) en un contexto y, además, indica su relevancia respecto a una pregunta del usuario mediante cinco etiquetas BIO: `O`, `B-LOW`, `I-LOW`, `B-HIGH`, `I-HIGH`. Forma parte del pipeline de inferencia de una submission a la competición ContextPII.

El modelo recibe como entrada el par `[TRACK] pregunta` y el contexto asociado, procesado en ventanas de 512 tokens con un desplazamiento (stride) de 128, según el fichero `contextpii_config.json` incluido en el repositorio. Con 434 millones de parámetros en pesos safetensors (1,7 GB de repositorio), es un encoder grande pensado para tareas de etiquetado secuencial, no para generación de texto.

Su relevancia radica en que combina dos señales en una única cabeza de clasificación: detección de PII y gradación de relevancia frente a una consulta. El repositorio contiene únicamente los pesos ajustados, con licencia MIT, y está congelado en su primera revisión; no se publican datos de entrenamiento, código de entrenamiento ni material de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (encoder transformer con atención desacoplada) |
| Parametros totales | 434.017.285 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con stride de 128 (configuración de inferencia en `contextpii_config.json`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 1.736.118.156 bytes) |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v3-large de Microsoft (revisión `64a8c8ea`), un encoder transformer que emplea atención desacoplada (disentangled attention) y una capa de embeddings mejorada respecto a DeBERTa-v2. Sobre esa base se ha añadido una cabeza de clasificación de tokens con cinco clases BIO (`O`, `B-LOW`, `I-LOW`, `B-HIGH`, `I-HIGH`), de modo que cada token del contexto recibe una etiqueta que indica si pertenece a un span de PII y si ese span es de relevancia baja o alta para la pregunta.

La entrada durante la inferencia es el par formado por `[TRACK]` seguido de la pregunta y el contexto, troceado en ventanas de 512 tokens con solapamiento de 128 tokens. No se dispone de información sobre el volumen de datos de entrenamiento, su composición, el número de épocas ni si se aplicaron técnicas de ajuste como RLHF o DPO; la model card indica explícitamente que los datos, el código y la evaluación no están incluidos en el repositorio. Tampoco se documentan innovaciones técnicas adicionales más allá del esquema de ventanas y del par pregunta-contexto.

## Capacidades

- Etiquetado de spans de PII en texto de contexto, con distinción entre relevancia baja (`LOW`) y alta (`HIGH`) respecto a una pregunta.
- Clasificación de tokens con esquema BIO de cinco etiquetas, apta para extracción de entidades y trazabilidad de spans.
- Procesamiento de pares pregunta-contexto mediante la marca `[TRACK]` en la entrada.
- Manejo de contextos largos mediante ventanas de 512 tokens con stride de 128.
- Integración con la librería `transformers` y pipeline `token-classification`; el repositorio está marcado como compatible con endpoints.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Redacción y anonimización de documentos: el modelo etiqueta los spans de PII en un contexto para que un post-procesado los enmascare o sustituya antes de exponer el texto a terceros.
- Filtrado de contexto en sistemas RAG: dado un par pregunta-contexto, las etiquetas `HIGH` permiten priorizar los fragmentos con PII relevante para la consulta y descartar los irrelevantes.
- Auditoría de cumplimiento de privacidad: integrado en un pipeline de revisión, marca qué porciones de un corpus contienen datos personales y con qué grado de relevancia respecto a una consulta dada.
- Construcción de datasets de evaluación de privacidad: sirve para generar anotaciones automáticas de spans PII y relevancia sobre textos nuevos antes de una revisión humana.
- Enrutado de consultas sensibles: en un sistema de atención al cliente, el modelo señala si la pregunta del usuario requiere acceder a PII de relevancia alta, lo que permite aplicar controles adicionales.
- Preprocesado en pipelines de extracción de información: al emitir etiquetas BIO por token, la salida se recompone en spans que alimentan bases de datos o índices de entidades.
- Clasificación de contexto en entornos de competición o benchmarking: reproduce el esquema de inferencia de la submission ContextPII con ventanas de 512 y stride de 128.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,7 GB para los pesos de `model.safetensors`, más overhead de activaciones y del tokenizador; el tamaño del repositorio es de 1,7 GB.
- VRAM estimada en fp16/bf16: aproximadamente la mitad del peso en fp32, si se convierte el checkpoint.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp32 en inferencia por lotes pequeños; GPU de clase A100, H100 o RTX 4090 ofrecen margen sobrado y mayor throughput con batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060 y superiores) en fp32, y con menos margen en fp16.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), endpoints compatibles del Hub, y servidores de inferencia estándar para encoders; no se documenta soporte nativo en llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La inferencia se realiza por ventanas de 512 tokens con stride de 128, por lo que el coste escala con el número de ventanas del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raggs04/contextpii-enc-r6-v1 | 434.017.285 | Ventanas de 512 con stride 128 | Token classification (PII + relevancia) | MIT | Hugging Face, pesos safetensors |
| microsoft/deberta-v3-large | 434.000.000 aprox. (modelo base) | 512 tokens | Encoder generalista (fine-tuning) | MIT | Hugging Face |
| Modelos de detección de PII basados en BERT/DeBERTa | no disponible | no disponible | Token classification de PII | variable | variable |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas concretas de detección de PII en la información proporcionada.

## Limitaciones y advertencias

- No se publican datos de entrenamiento, código ni evaluación, por lo que no es posible verificar el rendimiento ni la cobertura del modelo.
- No se documentan los idiomas soportados; la model card no indica la distribución lingüística del entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en la etiquetación de spans PII: al ser un clasificador de tokens, los errores se manifiestan como spans mal delimitados o etiquetas de relevancia incorrectas.
- La longitud de contexto efectiva está limitada por el esquema de ventanas de 512 tokens con stride de 128; contextos muy largos requieren múltiples pasadas y una estrategia de agregación no documentada.
- El repositorio está congelado en su primera revisión y no incluye `contextpii_config.json` documentado más allá de los parámetros de ventana; cualquier cambio futuro se publicará como nuevo repositorio.
- La licencia MIT permite uso comercial, pero el modelo base DeBERTa-v3-large también es MIT según la model card; conviene verificar los términos del modelo base en su repositorio original.
- No se documenta calibración de confianza ni umbrales recomendados para las etiquetas `LOW`/`HIGH`, lo que exige validación propia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Raggs04/contextpii-enc-r6-v1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
