# Sorihon/Soft-Light-26B-A4B

## Resumen
Soft-Light-26B-A4B es un modelo multimodal de tipo image-text-to-text resultado de la fusión de cinco modelos previos mediante la herramienta mergekit. Lo publica el usuario Sorihon en Hugging Face y pertenece a la familia gemma4 (según los tags del repositorio), con 26.544.133.710 parámetros totales y un sufijo "A4B" que sugiere una arquitectura MoE con aproximadamente 4.000 millones de parámetros activos, aunque esta cifra no se detalla en la información disponible.

El modelo resuelve la necesidad de obtener un checkpoint combinado que integre las capacidades de cinco variantes del mismo linaje (Luminescent-Moonlight, Incandescent-Sunlight, Soft-Light, Calming-Waters y Favorite-Picks), todas de 26B-A4B. La fusión se realizó con el método Karcher Mean en precisión bfloat16, lo que permite promediar pesos de forma geométrica en el espacio de parámetros y, en teoría, conservar habilidades complementarias de cada modelo base sin necesidad de reentrenamiento.

Su relevancia es limitada dadas las métricas del repositorio: 74 descargas y 2 "likes" desde su creación el 21 de diciembre de 2026, sin benchmarks públicos ni licencia declarada. Aun así, es útil como ejemplo de pipeline de fusión de modelos multimodales con mergekit y como candidato experimental para tareas de imagen-texto en entornos con recursos para un modelo de 26B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia gemma4, segun tags) con posible MoE por el sufijo A4B |
| Parametros totales | 26.544.133.710 |
| Parametros activos | No disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es una fusión de cinco checkpoints del mismo linaje, todos con nomenclatura 26B-A4B y etiqueta gemma4. La técnica empleada es Karcher Mean (referenciada en el paper arXiv:2603.04972), un método de promediado geométrico de pesos que generaliza el average lineal y busca un punto medio en la variedad de parámetros. La configuración YAML del autor indica únicamente `merge_method: karcher`, los cinco modelos fuente y `dtype: bfloat16`, sin pesos por modelo ni hiperparámetros adicionales.

No hay información sobre el entrenamiento original de los modelos base (tokens vistos, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas más allá del propio método de fusión. Al tratarse de un merge sin fine-tuning posterior, las capacidades heredadas dependen por completo de los cinco checkpoints de origen, que el autor no documenta en la model card.

## Capacidades
- Generación de texto a partir de imágenes y texto (pipeline image-text-to-text), según los metadatos del Hub.
- Procesamiento multimodal: entrada de imagen y texto, salida textual.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Razonamiento y generación de código: no verificable sin benchmarks, presumiblemente heredado de los modelos base.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso
- Descripción automática de imágenes en catálogos: el modelo puede generar descripciones textuales a partir de fotografías de producto, aprovechando su naturaleza image-text-to-text para etiquetado semiautomático en comercio electrónico.
- Accesibilidad: generación de texto alternativo para imágenes en plataformas web, integrando el modelo en un pipeline de preprocesado que envíe la imagen y devuelva una descripción breve.
- Moderación de contenido visual: clasificación y descripción de imágenes subidas por usuarios para detectar contenido inapropiado mediante prompts específicos.
- Asistencia a personas con discapacidad visual: conversión de capturas o fotos en explicaciones textuales, desplegando el modelo en un servicio con GPU de gama alta por su tamaño de 26B.
- Extracción de información de documentos escaneados: lectura de facturas, tickets o formularios en imagen y devolución de campos estructurados mediante prompts guiados.
- Investigación experimental en fusión de modelos: uso del checkpoint como referencia para estudiar el efecto del método Karcher Mean en modelos multimodales de 26B frente a merges lineales o SLERP.
- Prototipado de asistentes visuales conversacionales: base para demos de chat con imágenes, dado que las etiquetas indican compatibilidad con endpoints de inferencia gestionados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: alrededor de 53 GB solo para los pesos (26,5B × 2 bytes), más overhead de activaciones y KV cache, por lo que se requiere una GPU con 80 GB (A100, H100) para una ejecución holgada.
- En cuantización de 8 bits la huella sería de unos 27 GB; en 4 bits, unos 14 GB, pero el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 80GB, H100 80GB o H200. En consumer GPU, una RTX 4090 de 24 GB solo sería viable con cuantizaciones agresivas no oficiales.
- Opciones de despliegue: transformers (librería declarada) y, presumiblemente, vLLM o TGI si la arquitectura gemma4 MoE está soportada; llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Soft-Light-26B-A4B | 26,5B | No disponible | No disponible | Merge de 5 variantes 26B-A4B con Karcher Mean |
| Sorihon/Calming-Waters-26B-A4B | 26B-A4B (no detallado) | No disponible | No disponible | Uno de los modelos fuente del merge |
| Sorihon/Favorite-Picks-26B-A4B | 26B-A4B (no detallado) | No disponible | No disponible | Uno de los modelos fuente del merge |
| Sorihon/Luminescent-Moonlight-26B-A4B | 26B-A4B (no detallado) | No disponible | No disponible | Uno de los modelos fuente del merge |

No se dispone de información sobre benchmarks ni sobre modelos comparables fuera de este linaje.

## Limitaciones y advertencias
- Al ser un merge sin evaluación publicada, su rendimiento real es incierto y podría degradar capacidades respecto a los modelos base.
- No hay licencia declarada en el repositorio, lo que impide determinar si su uso comercial es legalmente viable; conviene contactar con el autor o consultar las licencias de los modelos base gemma, que imponen restricciones de uso.
- Riesgo de alucinación no cuantificado; no existen evaluaciones de fidelidad en tareas de imagen-texto.
- Idiomas soportados no declarados; no se recomienda asumirlo multilingüe sin pruebas.
- Longitud de contexto desconocida, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- El repo ocupa 159,3 GB, probablemente por incluir múltiples shards en bfloat16, lo que dificulta su despliegue y descarga.
- La popularidad es muy baja (74 descargas, 2 likes) y no hay garantía de mantenimiento del autor.
- Los sufijos y tags de la model card pueden contener referencias autoreferenciales (el propio Soft-Light-26B-A4B aparece como base), lo que sugiere trazabilidad incompleta de la fusión.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Sorihon/Soft-Light-26B-A4B
- Modelo base Luminescent-Moonlight-26B-A4B: https://huggingface.co/Sorihon/Luminescent-Moonlight-26B-A4B
- Modelo base Incandescent-Sunlight-26B-A4B: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B
- Modelo base Calming-Waters-26B-A4B: https://huggingface.co/Sorihon/Calming-Waters-26B-A4B
- Modelo base Favorite-Picks-26B-A4B: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
- Herramienta de fusión mergekit: https://github.com/cg123/mergekit
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
