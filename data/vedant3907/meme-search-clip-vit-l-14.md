# Vedant3907/Meme-Search-CLIP-ViT-L-14

## Resumen

Meme-Search-CLIP-ViT-L-14 es un modelo de recuperación imagen-texto desarrollado por Vedant Rajpurohit (usuario Vedant3907 en Hugging Face) mediante ajuste fino de OpenAI CLIP ViT-L/14. Su propósito específico es la búsqueda de plantillas de memes: dado un enunciado en inglés que describe una situación cotidiana ("when the game crashes right before saving"), el modelo devuelve la plantilla de meme en blanco que mejor encaja con el tono emocional de esa situación. Frente a CLIP estándar, que asocia palabras a objetos visibles en la imagen, este modelo fue entrenado para asociar la carga afectiva de una situación con la reacción representada en la plantilla.

Técnicamente es un codificador dual contrastivo (torre de imagen + torre de texto) de 428 millones de parámetros, con pesos en FP16 y safetensors, que procesa imágenes de 224 x 224 píxeles y textos de hasta 77 tokens. Se carga mediante la librería open_clip y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales. Su relevancia radica en que aborda una tarea de nicho mal cubierta por los modelos de visión-lenguaje generalistas: la recuperación semántica de plantillas de meme por intención comunicativa, no por contenido literal.

El ajuste se realizó sobre el conjunto MemeCap (6.382 memes de Reddit) con el texto de las imágenes borrado mediante OCR e inpainting, de modo que el modelo aprende de la expresión visual y no de los subtítulos originales. El modelo declara mejoras sustanciales sobre CLIP L/14 sin ajustar y sobre una variante anterior ajustada con CLIP B/16 en las métricas de recuperación por situación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual contrastivo (image encoder + text encoder), basado en CLIP ViT-L/14 |
| Parametros totales | 428 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de entrada 224 x 224 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; open_clip permite conversiones habituales) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (carga via open_clip) |

## Arquitectura y entrenamiento

El modelo parte de OpenAI CLIP ViT-L/14, un transformer de codificador dual con torre de visión ViT-L/14 y torre de texto tipo transformer, entrenado originalmente con objetivo contrastivo imagen-texto. El ajuste fino conserva esa arquitectura y ese objetivo, pero cambia la distribución de datos: se entrena sobre MemeCap (Hwang & Shwartz, 2023), un conjunto de 6.382 memes de Reddit, tras eliminar el texto incrustado en cada imagen mediante OCR (Florence-2) e inpainting (LaMa). De este modo, la torre de visión aprende de la expresión facial y la composición visual de la plantilla, no de los subtítulos que solían acompañarla.

El texto de entrenamiento combina tres fuentes: las captiones humanas de MemeCap (significado del meme, título de Reddit y descripción de la imagen) y aproximadamente cinco frases cortas del tipo "use this meme when ..." por plantilla reutilizable, redactadas por un modelo de lenguaje (GPT via OpenAI Codex) tras observar cada imagen y distribuidas por ámbitos de la vida (escuela, trabajo, dinero, comida, familia, gaming, tecnología). Las imágenes no reutilizables como plantilla (capturas de pantalla, gráficos) se marcaron y excluyeron. La model card no detalla el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al ser un modelo contrastivo, el entrenamiento es de tipo supervisado con pares imagen-texto.

La innovación principal no es arquitectónica sino de datos y de formulación de la tarea: convertir la búsqueda de memes en una recuperación texto-imagen donde el texto describe una situación emocional y la imagen es una plantilla neutra sin texto. La model card menciona además un "bonus" de coincidencia de frases en la aplicación completa, que mejora las métricas de recuperación en el conjunto de prueba.

## Capacidades

- Recuperación texto-imagen (text-to-image retrieval): dada una frase en inglés, devuelve las plantillas de meme ordenadas por adecuación.
- Recuperación imagen-texto y clasificación zero-shot de imágenes, heredadas de la arquitectura CLIP.
- Comprensión de situaciones cotidianas y de su tono emocional (frustración, decepción, sorpresa, sarcasmo) para emparejarlas con reacciones visuales.
- Codificación de imágenes de plantilla en vectores reutilizables: los embeddings de las plantillas pueden precalcularse y almacenarse, de modo que cada búsqueda solo requiere ejecutar el codificador de texto.
- Inferencia en CPU viable para la fase de búsqueda una vez precalculados los embeddings de imagen (milisegundos por consulta según la model card).
- Integración con un pipeline posterior de visión-lenguaje para escribir el texto del meme en las cajas de texto de la plantilla (descrito en el proyecto completo, no como capacidad del propio modelo).
- Capacidades multilingües: limitadas al inglés; no se declara soporte de otros idiomas.
- Tool calling, agentes y razonamiento multi-paso: no disponibles; el modelo no es generativo de texto libre.

## Casos de uso

- Buscador de memes por situación: una aplicación web o bot donde el usuario escribe "when the wifi dies during a presentation" y recibe las cinco plantillas más afines; el modelo es adecuado porque fue entrenado exactamente con ese formato de consulta y supera a CLIP L/14 sin ajustar en recuperación por situación (top 10 de 28,9 frente a 8,3 en el conjunto de prueba de 559 memes).
- Generación automática de memes en dos fases: el buscador devuelve la plantilla y un modelo de visión-lenguaje escribe el setup y el punchline en las cajas de texto; el CLIP ajustado actúa como recuperador y el VLM como redactor, aprovechando que el modelo solo almacena pesos y no las imágenes originales.
- Moderación y organización de comunidades: clasificar memes enviados por usuarios según la plantilla o la emoción que representan, para agrupar, etiquetar o filtrar contenido en foros y canales de Discord.
- Herramientas de marketing en redes sociales: sugerir plantillas de meme adecuadas a un mensaje de campaña ("cuando lanzas el producto y el servidor cae"), con la ventaja de que la licencia MIT permite uso comercial.
- Investigación en recuperación multimodal: servir como baseline ajustado para estudiar la brecha entre recuperación literal y recuperación por intención emocional, ya que la model card publica métricas comparativas con SigLIP 2 y CLIP B/16 sobre los mismos datos.
- Asistente creativo para guionistas y community managers: dado un borrador de texto, recuperar la plantilla que mejor refleja su tono para acompañar la publicación, con latencia baja gracias al precomputado de embeddings de imagen.
- Indexación de bibliotecas de plantillas: construir un índice vectorial de cientos o miles de plantillas en blanco y permitir búsquedas semánticas en tiempo real en CPU, sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan memes no vistos en entrenamiento. "Top 10" indica que la plantilla correcta aparece entre los diez primeros resultados.

Conjunto de prueba MemeCap (559 memes), top 10:

| Tipo de consulta | CLIP L/14 sin ajustar | Este modelo | CLIP B/16 ajustado (AVB) |
|---|---|---|---|
| Significado (lo que dice el meme) | 29,9 | 39,3 | 34,8 |
| Título de Reddit | 16,1 | 19,0 | no disponible |
| Descripción de la imagen | 82,2 | 93,5 | 93,2 |

Búsquedas por situación ("when ..."), top 1 / top 5 / top 10:

| Prueba | CLIP L/14 sin ajustar | Este modelo |
|---|---|---|
| 559 memes de prueba (2.475 situaciones) | 1,8 / 5,6 / 8,3 | 7,2 / 20,2 / 28,9 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 3,0 / 9,1 / 12,9 | 10,8 / 30,6 / 42,2 |
| Mismos 250, con bonus de coincidencia de frases de la app | 2,4 / 8,6 / 15,2 | 12,1 / 37,6 / 50,2 |

Comparación de modelos de partida (mismos datos, misma receta, mismas pruebas; top 10):

| Modelo de partida | Significado | Imagen | Situación (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (este modelo) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los 428 M de parámetros, más el overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo no requiere GPU de datacenter y funciona en CPU para la búsqueda una vez precalculados los embeddings de imagen.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también en CPU para consultas de texto.
- Opciones de despliegue: open_clip (vía `create_model_and_transforms` y `get_tokenizer` desde el Hub), exportación a ONNX o TorchScript para servir en producción; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: la model card indica que la búsqueda por texto tarda milisegundos en CPU una vez precalculados los embeddings de las plantillas; no se publican cifras de throughput por lote ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Recuperación por situación (top 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-CLIP-ViT-L-14 | 428 M | 77 tokens; 224 x 224 | 42,2 (250 retenidos) | MIT | Hugging Face, open_clip |
| OpenAI CLIP ViT-L/14 | 428 M | 77 tokens; 224 x 224 | 12,9 (250 retenidos) | MIT | Hugging Face, open_clip |
| AVB CLIP B/16 ajustado en MemeCap | no disponible | 77 tokens; 224 x 224 | no disponible (34,8 en significado) | no disponible | proyecto Neural Breakdown |
| SigLIP 2 L/16-256 | no disponible | no disponible | 29,4 (250 retenidos) | no disponible | Hugging Face |

La comparación se limita a los modelos evaluados en la propia model card; no se dispone de datos de otros recuperadores de memes especializados.

## Limitaciones y advertencias

- Sesgo cultural: entrenado sobre memes de Reddit (MemeCap), conoce mejor la cultura de internet occidental; las plantillas de otras culturas quedan peor representadas.
- Dificultad con lenguaje técnico: frases de ML o ingeniería ("training loss hits flat") pueden devolver resultados literales no deseados (personas siendo golpeadas); funcionan mejor las situaciones cotidianas de trabajo, escuela, gaming y emociones.
- Ambigüedad inherente a la tarea: varias plantillas pueden encajar en una misma situación, por lo que las métricas de "una única respuesta correcta" subestiman la utilidad real de los resultados.
- Sesgo de procedencia del texto: las frases de situación fueron generadas por un modelo de lenguaje (GPT via OpenAI Codex) tras observar cada imagen, por lo que arrastran el estilo y los puntos ciegos de ese modelo.
- Idioma: solo inglés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede devolver plantillas semánticamente plausibles pero inadecuadas para consultas fuera de su distribución.
- Propiedad intelectual: las imágenes de meme pertenecen a sus creadores originales; el modelo solo almacena pesos aprendidos, no las imágenes. La licencia MIT cubre los pesos, no el uso de las plantillas originales.
- Producción: el modelo no es generativo de texto libre ni soporta tool calling; debe combinarse con un VLM u otro componente para producir el meme final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Perfil del autor: https://huggingface.co/Vedant3907
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Paper de MemeCap (Hwang & Shwartz, 2023): https://arxiv.org/abs/2305.13703
- Librería open_clip: https://github.com/mlfoundations/open_clip
- Proyecto de referencia Neural Breakdown con AVB (mencionado en la model card): no disponible
