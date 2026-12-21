# ZYT-AI/WorldWalker-122B-A10B-INT8

## Resumen

WorldWalker-122B-A10B-INT8 es la versión cuantizada a 8 bits del modelo multimodal WorldWalker-122B-A10B, desarrollado por ZYT-AI. Se trata de un modelo de arquitectura MoE (Mixture of Experts) basado en la familia Qwen 3.5, con 122.562.817.776 parámetros totales en los pesos y aproximadamente 10.000 millones de parámetros activos por token (según indica el sufijo A10B del nombre). El modelo acepta entradas de imagen y texto y genera texto, lo que lo sitúa en la categoría image-text-to-text.

El modelo está pensado para tareas conversacionales multimodales y viene acompañado de un artículo científico (arXiv:2612.30215) y un repositorio de código en GitHub. Su relevancia radica en que ofrece una ventana de razonamiento multimodal de gran escala en un formato cuantizado INT8 que reduce el espacio en disco y los requisitos de memoria respecto al modelo base en precisión completa, facilitando su despliegue en infraestructura con GPUs de memoria limitada.

La cuantización se ha realizado con la librería compressed-tensors en formato INT8, y el repositorio ocupa 129,3 GB. No se dispone de información sobre la licencia, los idiomas soportados ni la longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en qwen3_5_moe (transformer con mezcla de expertos) |
| Parametros totales | 122.562.817.776 |
| Parametros activos | ~10.000 millones (según sufijo A10B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuantización INT8 con compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de tipo qwen3_5_moe, lo que implica un transformer con capas de atención y bloques de expertos dispersos. El modelo cuenta con 122.562.817.776 parámetros totales, de los cuales aproximadamente 10.000 millones se activan por token, lo que permite un coste de inferencia mucho menor que el de un modelo denso del mismo tamaño. Al ser un modelo image-text-to-text, incorpora un codificador visual que proyecta las imágenes al espacio de embeddings del modelo de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detallan innovaciones técnicas específicas más allá de la propia arquitectura MoE y la cuantización INT8. El artículo asociado (arXiv:2612.30215) podría contener estos detalles, pero no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento multimodal: descripción de imágenes, respuesta a preguntas visuales y diálogo sobre contenido visual.
- Capacidad de razonamiento y generación de código inferida por su base en la familia Qwen 3.5, aunque no confirmada explícitamente en la documentación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener conversaciones multi-turno en las que el usuario adjunta imágenes y formula preguntas sobre ellas, gracias a su pipeline image-text-to-text y su naturaleza conversacional.
- Análisis de documentos visuales: extracción de información de capturas de pantalla, diagramas o fotografías en un flujo de trabajo de atención al usuario, combinando la entrada visual con instrucciones textuales.
- Generación de descripciones y etiquetado automático de imágenes: el modelo puede producir descripciones detalladas o metadatos textuales a partir de imágenes para sistemas de gestión de contenidos.
- Asistencia en entornos de desarrollo con contexto visual: integración en herramientas de desarrollo que necesiten interpretar diagramas de arquitectura, errores en capturas de pantalla o interfaces de usuario, siempre que se confirme el soporte de código.
- Despliegue en infraestructura con memoria limitada: al estar cuantizado en INT8 (129,3 GB en disco), puede ejecutarse en servidores con GPUs de 80 GB mediante paralelización de tensores, reduciendo el coste frente al modelo base en precisión completa.
- Investigación en modelos MoE multimodales: el modelo sirve como referencia para estudiar el comportamiento de la cuantización INT8 en arquitecturas MoE de gran escala, dado que acompaña a un artículo científico y a un repositorio de código público.
- Chatbot de atención al cliente con soporte de imágenes: el modelo puede gestionar solicitudes en las que el cliente envía una foto de un producto o de un error y el sistema responde con texto, aprovechando la naturaleza conversacional del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo cuantizado INT8 con 122.562.817.776 parámetros, los pesos ocupan aproximadamente 122,6 GB (1 byte por parámetro). El repositorio en disco es de 129,3 GB. Se necesita VRAM adicional para la caché KV y las activaciones, por lo que se estima un mínimo de 140-160 GB de VRAM total para inferencia.
- GPU recomendadas: para ejecutar el modelo completo se requiere paralelización de tensores en varias GPUs. Configuraciones típicas serían 2x H100 80GB, 2x A100 80GB o 4x RTX 4090 24GB (esta última con cuantizaciones adicionales o descarga parcial de capas).
- Cabe en GPU de consumo: no en una sola GPU de consumo con 24 GB de VRAM en INT8; sería necesario aplicar cuantizaciones más agresivas (4 bits) o usar técnicas de offloading a CPU/RAM.
- Opciones de despliegue: al estar en formato transformers y safetensors, es compatible con vLLM, TGI y transformers. Para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, lo cual no está documentado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE multimodal de ~120B parámetros) en la documentación proporcionada. Como referencia estructural, el modelo se basa en la arquitectura qwen3_5_moe, pero no se han facilitado datos de rendimiento ni especificaciones de modelos alternativos para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WorldWalker-122B-A10B-INT8 | 122,6B totales / ~10B activos | no disponible | no disponible | Hugging Face (15 descargas) |
| Modelo base WorldWalker-122B-A10B | 122,6B totales / ~10B activos | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia antes de desplegarlo en producción.
- Idiomas no especificados: no se conoce el soporte multilingüe real del modelo.
- Longitud de contexto no disponible: no se puede planificar el uso en escenarios que requieran ventanas largas sin verificar este dato.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar información incorrecta o inventada, especialmente en tareas de razonamiento visual complejo; se recomienda validación humana en aplicaciones críticas.
- Sesgos conocidos: no se dispone de información sobre sesgos evaluados; los modelos entrenados con datos web suelen presentar sesgos de género, raza y cultura.
- Cuantización INT8: la cuantización a 8 bits puede introducir degradación en la precisión respecto al modelo base en tareas sensibles, como el razonamiento matemático o la comprensión visual fina.
- Repositorio con pocas descargas (15) y fecha de creación reciente (diciembre de 2026): el ecosistema de soporte, documentación comunitaria y validación independiente es limitado.
- Requisitos de hardware elevados: con ~122,6 GB de pesos en INT8, no es viable en una sola GPU de consumo; requiere infraestructura de servidor con múltiples GPUs.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/ZYT-AI/WorldWalker-122B-A10B-INT8
- Modelo base: https://huggingface.co/ZYT-AI/WorldWalker-122B-A10B
- Artículo (arXiv): https://arxiv.org/abs/2612.30215
- Código (GitHub): https://github.com/ZYT-AIM/WorldWalker
