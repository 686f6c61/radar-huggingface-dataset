# tomastotoro/Qwen3.5-2B-Base-MED-ChatVector

## Resumen

`tomastotoro/Qwen3.5-2B-Base-MED-ChatVector` es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario tomastotoro el 17 de diciembre de 2026. Se trata de una variante o derivado de la familia Qwen3.5 (etiqueta `qwen3_5` en el Hub) con aproximadamente 2.213 millones de parametros segun los metadatos de pesos completos, lo que lo situa en la categoria de modelos de ~2B de parametros. El repositorio ocupa 4,4 GB, compatible con pesos en `safetensors` en precision de 16 bits.

El modelo esta orientado a conversacion multimodal (pipeline `image-text-to-text`, tag `conversational`) y su nombre sugiere un ajuste especifico sobre la base Qwen3.5-2B con datos medicos ("MED") y algun tipo de vectorizacion de chat, aunque la model card no documenta estos detalles. Es relevante porque los modelos multimodales de ~2B de parametros permiten desplegar capacidades de vision-lenguaje en hardware de consumo, algo que hasta hace poco requeria modelos de 7B o superiores.

La model card del autor es la plantilla automatica de Hugging Face sin rellenar: todos los campos de descripcion, entrenamiento, evaluacion y licencia aparecen como "[More Information Needed]". Por tanto, gran parte de las especificaciones tecnicas no estan disponibles y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `qwen3_5`; presumiblemente transformer multimodal de la familia Qwen3.5) |
| Parametros totales | 2.213.241.664 (~2,21B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo; 4,4 GB sugiere bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |
| Libreria | transformers |
| Region | us |
| Endpoints compatibles | Si (`endpoints_compatible`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura. Los metadatos del Hub etiquetan el modelo con `qwen3_5`, lo que indica que pertenece a la familia Qwen3.5 de Alibaba, y el pipeline `image-text-to-text` confirma que acepta imagenes y texto como entrada y genera texto. El numero de parametros (2,21B) y el tamano del repositorio (4,4 GB) son coherentes con un modelo denso de ~2B en precision de 16 bits, sin indicios de arquitectura MoE.

Respecto al entrenamiento, la model card no documenta datos, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o ajuste supervisado. El sufijo "MED" del nombre sugiere un ajuste con datos medicos y "ChatVector" sugiere una tecnica de vectorizacion de chat, pero no hay documentacion que lo confirme. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`): el modelo puede recibir imagenes acompanadas de instrucciones en lenguaje natural.
- Capacidades de razonamiento, codigo o matematicas: no documentadas, aunque son habituales en la familia Qwen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el Hub no lista idiomas).
- Modo de razonamiento explicito (thinking mode): no disponible.
- Otras capacidades especiales (audio, video): no disponibles.

## Casos de uso

- Analisis de imagenes medicas con descripcion en lenguaje natural: dado el sufijo "MED", el modelo podria emplearse para generar descripciones o responder preguntas sobre imagenes clinicas, siempre que se valide su calidad con datos propios, ya que no hay evaluacion publicada.
- Asistente conversacional multimodal en aplicaciones de atencion al usuario: el pipeline image-text-to-text y el tag `conversational` permiten gestionar dialogos en los que el usuario adjunta capturas o fotos, por ejemplo para soporte tecnico o reclamaciones.
- Extraccion de informacion de documentos escaneados: el modelo puede recibir una imagen de un formulario o recibo y devolver texto estructurado, util en pipelines de digitalizacion.
- Clasificacion y etiquetado de imagenes con instrucciones en texto: al ser un modelo instruccional de ~2B, puede desplegarse para tareas de vision-lenguaje ligeras en entornos con recursos limitados.
- Prototipado rapido de aplicaciones VLM en GPU de consumo: con 2,21B de parametros y pesos safetensors de 4,4 GB, cabe en GPUs de 8-12 GB en fp16 y en GPUs de 6-8 GB con cuantizacion a 8 o 4 bits, lo que facilita experimentacion local.
- Generacion aumentada por recuperacion (RAG) multimodal: el modelo puede combinarse con un indice vectorial para responder preguntas sobre imagenes recuperadas de una base de conocimiento, aunque la longitud de contexto no esta documentada y debe verificarse antes de disenar el pipeline.
- Integracion via endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en Inference Endpoints de Hugging Face sin infraestructura propia, adecuado para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada y no hay datos de MMLU, HumanEval, GSM8K ni de benchmarks multimodales como MMMU o DocVQA.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4,5-5,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada con cuantizacion a 8 bits: ~2,5-3,5 GB; con cuantizacion a 4 bits: ~1,5-2,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para despliegues con concurrencia; tambien RTX 4090 y RTX 3090 para cargas moderadas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), TGI y vLLM si la arquitectura Qwen3.5 esta soportada por esas herramientas; llama.cpp/Ollama solo si existen conversiones a GGUF, que no aparecen en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tomastotoro/Qwen3.5-2B-Base-MED-ChatVector | ~2,21B | No disponible | Imagen + texto | No disponible | Hugging Face |
| Qwen2-VL-2B-Instruct (referencia de la familia) | ~2,2B | 32K (segun documentacion publica de Qwen2-VL) | Imagen + texto | Apache 2.0 (segun documentacion publica) | Hugging Face |
| SmolVLM-2B (HuggingFaceTB) | ~2,2B | 8K (segun documentacion publica) | Imagen + texto | Apache 2.0 (segun documentacion publica) | Hugging Face |
| PaliGemma-3B | ~3B | 8K (segun documentacion publica) | Imagen + texto | Gemma Terms (segun documentacion publica) | Hugging Face |

Nota: los datos de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards. Para el modelo objeto de la ficha no hay datos de rendimiento ni de contexto, por lo que la comparativa se limita a parametros y modalidad.

## Limitaciones y advertencias

- Model card sin completar: todos los campos relevantes (entrenamiento, licencia, idiomas, evaluacion) aparecen como "[More Information Needed]", lo que impide verificar el origen de los datos y el cumplimiento legal.
- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o revisar el repositorio antes de cualquier despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas medicas ni multimodales; el sufijo "MED" no esta respaldado por evaluacion.
- Riesgo de alucinacion: al ser un modelo de ~2B sin evaluacion documentada, la probabilidad de generar contenido incorrecto, especialmente en dominio medico, es alta y requiere validacion humana.
- Sesgos conocidos: no documentados; los modelos de la familia Qwen suelen presentar sesgos derivados de sus datos de entrenamiento, pero no hay informacion especifica para esta variante.
- Longitud de contexto desconocida: limita el diseno de aplicaciones con documentos largos o conversaciones extensas.
- Idiomas no confirmados: aunque la familia Qwen suele ser multilingue, no hay confirmacion para esta variante.
- Repositorio con 0 descargas y 0 likes: no hay senales de uso comunitario ni de mantenimiento; el modelo se creo y actualizo el mismo dia, lo que sugiere un experimento personal.
- Uso medico: cualquier aplicacion clinica debe someterse a validacion regulatoria y no debe confiarse en las capacidades del modelo sin auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/tomastotoro/Qwen3.5-2B-Base-MED-ChatVector
- Articulo citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Repositorio, paper y demo del modelo: no disponibles en la informacion proporcionada.
