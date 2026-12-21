# radiant-bittensor/embeddinggemma-biomed-mavl-lite

## Resumen

EmbeddingGemma-Biomed MAVL-lite es un bundle de pesos en formato safetensors derivado de google/embeddinggemma-biomed (commit a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56), publicado por radiant-bittensor bajo el identificador radiant-bittensor/embeddinggemma-biomed-mavl-lite. Se distribuye como modelo de sentence-transformers con arquitectura embedding_gemma2 y esta orientado a la generacion de embeddings para imagenes de radiografia de torax (chest-x-ray) y texto biomedico. El repositorio ocupa 0,9 GB y los metadatos del Hub reportan 438.760.472 parametros totales.

El modelo no es un modelo generativo: es un codificador de embeddings que produce representaciones vectoriales para tareas de recuperacion, similitud y clasificacion sobre datos biomedicos y radiografias. Sobre la base de EmbeddingGemma-Biomed, el autor elimina el codificador de audio de 300M de parametros (audio_tower.*, embed_audio.*), anula audio_config en config.json y excluye ficheros restringidos por su politica gate-g5 (canonical_genes.tsv, chat_template.jinja, tokenizer.model). Ademas anade prototipos textuales multi-aspecto MAVL-lite, prototipos visuales Tip-Adapter, una cabeza lineal con debiasing de dominio y tensores de calibracion con prior de clinica del 5% en prototypes.safetensors y mavl_config.json.

Es relevante ahora porque muestra un patron creciente de publicacion de bundles derivados y recortados de modelos medicos de gran tamano para reducir huella de memoria y adaptar el comportamiento a un dominio concreto (radiologia de torax) mediante tecnicas de adaptacion ligera sin reentrenar el backbone completo. La licencia heredada es la de los pesos originales de Google (HAI-DEF Terms of Use), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | embedding_gemma2 (encoder de embeddings, base EmbeddingGemma-Biomed) |
| Parametros totales | 438.760.472 (metadatos del Hub; tras eliminar el audio tower de 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero la ficha no lo documenta) |
| Licencia | other (HAI-DEF Terms of Use de Google) |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura embedding_gemma2 del modelo google/embeddinggemma-biomed, un encoder disenado para generar embeddings densos de texto e imagen. El bundle derivado elimina la torre de audio (audio_tower.*, embed_audio.*) y fija audio_config a null, con lo que el modelo queda restringido a las modalidades texto e imagen. Sobre esa base se anaden componentes de adaptacion ligera: prototipos textuales multi-aspecto MAVL-lite, prototipos visuales Tip-Adapter, una cabeza lineal con debiasing de dominio y tensores de calibracion con un prior de clinica del 5%, todo ello almacenado en prototypes.safetensors y descrito en mavl_config.json.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal; al tratarse de un encoder de embeddings, no aplica generacion autoregresiva. La innovacion principal del bundle es la adaptacion por prototipos (Tip-Adapter y MAVL-lite) y la calibracion con prior clinico, que permiten ajustar el comportamiento al dominio de radiografia de torax sin modificar los pesos del backbone.

## Capacidades

- Generacion de embeddings densos para texto biomedico y radiografias de torax (chest-x-ray).
- Recuperacion y similitud semantica: busqueda por similitud coseno entre embeddings de imagen y texto.
- Clasificacion y agrupamiento sobre representaciones vectoriales mediante la cabeza lineal con debiasing de dominio incluida.
- Adaptacion ligera al dominio clinico mediante prototipos textuales MAVL-lite y prototipos visuales Tip-Adapter.
- Calibracion con prior de clinica del 5% para ajustar la distribucion de predicciones.
- No soporta generacion de texto, tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Capacidades de audio: eliminadas del bundle (audio_tower y embed_audio retirados).
- Capacidades de vision: soportadas a traves de los prototipos visuales Tip-Adapter y la rama de imagen del backbone.

## Casos de uso

- Recuperacion de radiografias similares: el modelo genera embeddings de imagenes de torax que permiten buscar estudios previos con hallazgos parecidos mediante similitud coseno, util para sistemas de apoyo al diagnostico y revision de casos.
- Clasificacion de patologias toracicas: la cabeza lineal con debiasing de dominio y los prototipos visuales Tip-Adapter permiten clasificar radiografias en categorias clinicas sin reentrenar el backbone.
- Busqueda de literatura biomedica asociada: los prototipos textuales MAVL-lite permiten emparejar informes o descripciones clinicas con imagenes mediante espacio de embeddings compartido.
- Sistemas de triaje y priorizacion: la calibracion con prior de clinica del 5% ajusta las puntuaciones para ordenar estudios por probabilidad de hallazgo relevante en flujos de trabajo hospitalarios.
- Agrupamiento de cohortes para investigacion: los embeddings permiten agrupar estudios de torax por similitud para construir cohortes de analisis retrospectivo.
- Integracion en pipelines de sentence-transformers: al seguir la libreria sentence-transformers, el modelo se integra directamente en pipelines existentes de recuperacion y similitud sin cambios de infraestructura.
- Extraccion de caracteristicas para modelos aguas abajo: los embeddings sirven como entrada a clasificadores o modelos de riesgo entrenados sobre datos clinicos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,9 GB en safetensors; en precision completa (fp32) los 438,76M de parametros requieren aproximadamente 1,75 GB de VRAM solo para pesos, mas el overhead de activaciones y del procesador de imagen.
- En fp16/bf16 los pesos ocupan aproximadamente 0,88 GB, por lo que cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia; para lotes grandes o servicio de alto rendimiento se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: sentence-transformers (libreria nativa), y en general cualquier runtime que cargue safetensors; no se documentan variantes GGUF para llama.cpp ni Ollama, ni integracion con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| radiant-bittensor/embeddinggemma-biomed-mavl-lite | 438,76M | no disponible | other (HAI-DEF) | Hugging Face |
| google/embeddinggemma-biomed | no disponible (incluye audio tower de 300M) | no disponible | HAI-DEF Terms of Use | Hugging Face |
| Otros encoders biomedicos de imagen (p. ej. BiomedCLIP) | no disponible en esta ficha | no disponible | no disponible | no disponible |

El bundle derivado reduce el tamano frente al modelo base al eliminar la torre de audio de 300M y anade adaptacion ligera por prototipos y calibracion clinica. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos heredan los HAI-DEF Terms of Use de Google, que imponen condiciones especificas para uso comercial y clinico; es obligatorio revisar los terminos antes de desplegar en produccion.
- Modelo no generativo: no puede generar texto, ejecutar tool calling ni actuar como agente; solo produce embeddings.
- Capacidades de audio eliminadas: el bundle no soporta entrada de audio.
- Ficheros excluidos: canonical_genes.tsv, chat_template.jinja y tokenizer.model no estan incluidos, lo que puede afectar a flujos que dependan de esos recursos.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo biomedico entrenado sobre datos clinicos, puede heredar sesgos de poblacion y de dominio.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder, pero los embeddings pueden producir falsos positivos en recuperacion o clasificacion si la calibracion no se valida en el dominio objetivo.
- Contexto e idiomas: no se documentan la longitud de contexto ni los idiomas soportados.
- Advertencia para produccion: el modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay evidencia publica de validacion clinica ni de benchmarks, por lo que no debe usarse en decisiones clinicas sin evaluacion propia.
- El autor del bundle es radiant-bittensor, no Google; la trazabilidad y el mantenimiento del derivado dependen de ese tercero.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/embeddinggemma-biomed-mavl-lite
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
