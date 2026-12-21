# ZYT-AI/WorldWalker-1.5-122B-A10B-INT8

## Resumen

WorldWalker-1.5-122B-A10B-INT8 es la version cuantizada a 8 bits del modelo multimodal WorldWalker-1.5-122B-A10B, publicado por ZYT-AI. Se trata de un modelo de tipo mixture-of-experts (MoE) con arquitectura Qwen3.5, disenado para tareas de image-text-to-text y conversacion multimodal, segun los metadatos del repositorio de Hugging Face.

El modelo cuenta con 122.562.817.776 parametros totales (aproximadamente 122,6 mil millones) y, por su nomenclatura "A10B", con unos 10 mil millones de parametros activos por token, lo que lo situa en la categoria de MoE disperso de gran escala. La version INT8 reduce el peso del repositorio a 129,3 GB frente a los pesos en precision completa del modelo base, facilitando su despliegue en infraestructura con memoria limitada.

Su relevancia radica en combinar un modelo base de gran capacidad con una cuantizacion de 8 bits compatible con compressed-tensors y transformers, lo que permite servir el modelo en entornos de produccion con requisitos de VRAM mas asequibles. No obstante, la informacion publicada sobre el modelo es muy escasa: no se detallan idiomas, licencia ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen3.5 (tag `qwen3_5_moe`), transformer multimodal image-text-to-text |
| Parametros totales | 122.562.817.776 (~122,6B) |
| Parametros activos | ~10B (segun nomenclatura A10B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (8-bit, formato compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) identificada en los tags como `qwen3_5_moe`, con capacidad multimodal de entrada image-text-to-text. Con 122,6B parametros totales y aproximadamente 10B activos por token, sigue el patron de MoE disperso en el que solo una fraccion de los expertos se activa en cada paso de inferencia, reduciendo el coste computacional respecto a un modelo denso del mismo tamano.

Esta ficha corresponde a la variante cuantizada a 8 bits del modelo base WorldWalker-1.5-122B-A10B, generada mediante la libreria compressed-tensors. La model card remite al paper de WorldWalker (arXiv:2612.30215) para los detalles de arquitectura y entrenamiento, pero no se incluye en la informacion disponible ningun dato sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo de razonamiento extendido (thinking): no disponible.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener conversaciones multi-turno combinando imagenes y texto, adecuado para interfaces de chat que requieren interpretar capturas, diagramas o fotos junto a preguntas del usuario.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados mediante el pipeline image-text-to-text, integrable en flujos de automatizacion documental.
- Descripcion y etiquetado de imagenes a escala: generacion de descripciones o metadatos textuales para catalogos de imagenes, aprovechando la cuantizacion INT8 para reducir el coste por inferencia en lotes grandes.
- Soporte visual en atencion al cliente: interpretacion de capturas de pantalla o fotos enviadas por usuarios para diagnosticar incidencias, con la ventaja de un modelo MoE que activa solo ~10B parametros por token.
- Prototipado de aplicaciones multimodal en transformers: al estar en formato safetensors y ser compatible con la libreria transformers, permite cargar el modelo directamente en pipelines de investigacion sin conversiones adicionales.
- Despliegue en infraestructura con VRAM limitada: la version INT8 reduce el peso a 129,3 GB, lo que facilita servir el modelo en nodos con menos memoria que los requeridos por los pesos en precision completa del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 129,3 GB en INT8, por lo que se necesita al menos ~130 GB de memoria para cargar los pesos completos, mas overhead de activaciones y cache KV. Con ~10B parametros activos, el coste computacional por token es menor que el de un modelo denso de 122B.
- GPU recomendadas: configuraciones multi-GPU de clase数据中心 como H100 (80 GB) o A100 (80 GB), tipicamente 2 o mas unidades para cubrir los ~130 GB de pesos.
- Cabe en GPU consumer: no de forma directa en una unica GPU consumer (RTX 4090 con 24 GB, etc.); requeriria descarga por capas o cuantizaciones adicionales no publicadas en este repositorio.
- Opciones de despliegue: transformers (libreria declarada), con soporte de compressed-tensors para la carga INT8; compatibilidad con endpoints de inferencia segun los tags. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. A continuacion se comparan unicamente los datos estructurales disponibles frente al modelo base del que deriva:

| Modelo | Parametros totales | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldWalker-1.5-122B-A10B-INT8 | ~122,6B (~10B activos) | INT8 | no disponible | no disponible | Hugging Face (ZYT-AI) |
| WorldWalker-1.5-122B-A10B (base) | ~122,6B (~10B activos) | precision completa | no disponible | no disponible | Hugging Face (ZYT-AI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no es posible estimar su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan especificados en la model card.
- Restricciones de licencia: la licencia figura como "no disponible", por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar los terminos antes de un despliegue en produccion.
- Caveat de cuantizacion: al tratarse de una version INT8, puede existir una degradacion de calidad respecto al modelo base en precision completa; no se publican metricas que cuantifiquen esa perdida.
- Madurez del modelo: el repositorio tiene 11 descargas y 0 likes, y fue creado en diciembre de 2026, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- Parametros activos: el valor de ~10B activos se infiere de la nomenclatura "A10B" y no esta confirmado explicitamente en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ZYT-AI/WorldWalker-1.5-122B-A10B-INT8
- Modelo base: https://huggingface.co/ZYT-AI/WorldWalker-1.5-122B-A10B
- Paper: https://arxiv.org/abs/2612.30215
- Codigo: https://github.com/ZYT-AIM/WorldWalker
