# shbv/lfm3-structextract-sft-model

## Resumen

El modelo `shbv/lfm3-structextract-sft-model` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario shbv, derivado de la familia LFM3 (Liquid Foundation Models, tercera generación) de Liquid AI. El identificador y la etiqueta `lfm3` indican que el modelo base pertenece a la arquitectura de Liquid AI, aunque la model card no confirma explícitamente el modelo original ni los detalles del entrenamiento. El nombre sugiere una especialización en extracción de estructuras (structextract), es decir, la conversión de texto libre en datos estructurados como JSON, tablas o esquemas predefinidos.

El modelo cuenta con aproximadamente 1.728 millones de parámetros (1,73 mil millones), lo que lo sitúa en la categoría de modelos pequeños, adecuados para despliegue en hardware de consumo y para tareas de extracción de información de baja latencia. El repositorio ocupa 3,5 GB, coherente con pesos en safetensors en precisión de 16 bits. Se distribuye con la librería `transformers` y requiere `custom_code`, lo que implica que la arquitectura no es estándar y necesita confiar en código remoto para cargarse.

La relevancia de este modelo radica en su especialización: los modelos pequeños afinados para extracción estructurada son útiles en pipelines de procesamiento documental, donde se prioriza el coste y la latencia sobre el razonamiento general. No obstante, la ausencia de documentación, benchmarks y licencia explícita limita seriamente su evaluación rigurosa y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI, segun tag `lfm3`; detalles no disponibles) |
| Parametros totales | 1.728.801.536 (aprox. 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `custom_code` / trust_remote_code) |
| Tamano del repo | 3,5 GB |
| Pipeline | text-generation |
| Finetuning | SFT (supervised fine-tuning) con TRL |

## Arquitectura y entrenamiento

La arquitectura exacta no está documentada en la model card, que es una plantilla autogenerada por Hugging Face sin contenido sustantivo. La etiqueta `lfm3` sugiere que el modelo base pertenece a la familia Liquid Foundation Models de Liquid AI, que combina capas de atención con componentes de estado recurrente (arquitectura híbrida). El requisito de `custom_code` confirma que la implementación no es un transformer estándar de `transformers`. El número de parámetros (1,73 mil millones) es consistente con una variante pequeña de dicha familia, pero no se dispone de confirmación oficial.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) usando la librería TRL, según las etiquetas del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO, ni los hiperparámetros. El nombre `structextract` sugiere que los datos de ajuste consisten en pares de texto libre y su representación estructurada (probablemente JSON), pero esto es una inferencia a partir del identificador y no un dato confirmado. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el pipeline es `text-generation` y las etiquetas incluyen `conversational`, por lo que soporta diálogo multi-turno.
- Extracción de estructuras: el nombre del modelo indica especialización en convertir texto libre en datos estructurados (JSON, esquemas), aunque no hay ejemplos ni documentación que lo confirmen.
- Ajuste fino supervisado: el modelo ha sido entrenado con SFT, lo que típicamente mejora la adherencia a instrucciones y el formato de salida.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Extracción de campos en documentos: dado un texto de factura, contrato o correo, generar un JSON con los campos predefinidos. El tamaño de 1,73 mil millones permite ejecutarlo en local con latencia baja, adecuado para procesamiento por lotes.
- Normalización de datos de formularios: convertir respuestas de texto libre en registros estructurados para bases de datos, aprovechando el ajuste SFT orientado a formato.
- Enriquecimiento de pipelines ETL: integrar el modelo como paso de parseo de texto no estructurado a tablas antes de cargar en un almacén de datos.
- Procesamiento de correos entrantes: clasificar y extraer entidades (remitente, importe, fecha, referencia) de mensajes para sistemas de gestión.
- Asistente de conversión de notas: transformar notas de reunión o apuntes en listas de tareas o esquemas JSON para herramientas de productividad.
- Prototipado rápido de extracción: al ser un modelo pequeño y con pesos safetensors, sirve para validar pipelines de extracción antes de escalar a modelos mayores o servicios en la nube.
- Despliegue en el borde: con 1,73 mil millones de parámetros, puede ejecutarse en GPUs de consumo o incluso CPU con cuantización, útil para aplicaciones con requisitos de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los pesos de 1,73 mil millones ocupan aproximadamente 3,5 GB; con overhead de activaciones y caché KV, se estiman 5-7 GB para contextos moderados. En cuantización de 8 bits, unos 2 GB; en 4 bits, alrededor de 1 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4, A100. Cabe en GPUs de consumo con al menos 8 GB de VRAM en fp16.
- Cabe en consumer GPU: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por `custom_code`); vLLM, TGI y llama.cpp solo si existe soporte para la arquitectura LFM3 (no confirmado). Ollama no está confirmado.
- Latencia y throughput estimados: no disponible (no hay datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shbv/lfm3-structextract-sft-model | 1,73 mil millones | no disponible | no disponible | Hugging Face (repo publico) |
| Qwen2.5-1.5B-Instruct | 1,54 mil millones | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente soportado |
| Llama-3.2-1B-Instruct | 1,24 mil millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ecosistema amplio |
| SmolLM2-1.7B-Instruct | 1,71 mil millones | 8.192 tokens | Apache 2.0 | Hugging Face, soportado en llama.cpp |

La comparación se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados para el modelo de shbv. Frente a las alternativas, la falta de licencia y de documentación es una desventaja significativa; los modelos citados ofrecen contextos declarados y licencias claras.

## Limitaciones y advertencias

- Model card autogenerada y sin contenido: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto.
- Licencia no disponible: no se puede confirmar el uso comercial; en la práctica, esto impide su adopción en producción sin aclaración del autor.
- Riesgo de alucinación: al ser un modelo pequeño afinado para extracción, puede inventar campos o valores no presentes en el texto de entrada; requiere validación posterior.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable en castellano u otros idiomas distintos del inglés.
- Longitud de contexto desconocida: limita el diseño de pipelines con documentos largos.
- Requiere `trust_remote_code=True`: implica ejecutar código del autor, con el riesgo de seguridad asociado.
- Sin benchmarks ni evaluación independiente: no hay evidencia de calidad frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: no hay señal de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-14) en los metadatos: posible inconsistencia que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shbv/lfm3-structextract-sft-model
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
