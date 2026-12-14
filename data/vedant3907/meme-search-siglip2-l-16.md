# Vedant3907/Meme-Search-SigLIP2-L-16

## Resumen

Meme-Search-SigLIP2-L-16 es un modelo de recuperación imagen-texto (dual encoder) desarrollado por Vedant Rajpurohit, afinado a partir de Google SigLIP 2 L/16 a resolución de 256 píxeles. Su propósito es la búsqueda de plantillas de memes: el usuario describe en inglés lo que busca y el modelo devuelve la plantilla de meme que mejor encaja. Resuelve un problema concreto de recuperación semántica multimodal en un dominio muy específico (cultura de memes de Reddit), donde los modelos CLIP genéricos fallan por la naturaleza irónica y contextual de este tipo de imágenes.

El modelo tiene 882 millones de parámetros, se distribuye en FP16 con safetensors, usa una ventana de texto de 64 tokens y entrada de imagen de 256x256. Según la model card, destaca especialmente en la descripción literal de la imagen (95,8% de acierto en top-10 sobre el conjunto de test de MemeCap), mientras que para búsquedas por situación ("when ...") es superado por el modelo principal del mismo proyecto, basado en CLIP ViT-L/14 (42,2 frente a 29,4 en top-10 sobre 250 memes retenidos).

Es relevante por su carácter especializado y por formar parte de una colección comparativa de modelos (CLIP B/16, CLIP L/14, SigLIP 2 B/16 y SigLIP 2 L/16) entrenados con la misma receta y datos, lo que permite evaluar con rigor qué backbone funciona mejor en recuperación de memes. La licencia Apache 2.0 facilita su uso comercial y su integración en demos y aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder (encoder de imagen + encoder de texto), transformer ViT-L/16 con objetivo sigmoid contrastive (SigLIP) |
| Parametros totales | 882 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; imagen de entrada 256x256 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), cargable vía open_clip |
| Modelo base | timm/ViT-L-16-SigLIP2-256 (Google SigLIP 2 L/16-256) |
| Librería | open_clip |
| Tamaño del repositorio | 1,8 GB |
| Pipeline | zero-shot-image-classification |
| Datasets de entrenamiento | Leonardo6/memecap, Vedant3907/Meme-Situations |

## Arquitectura y entrenamiento

El modelo es un dual encoder de tipo SigLIP: un encoder de imagen basado en ViT-L/16 (parche de 16x16, resolución 256x256) y un encoder de texto independiente, entrenados con una pérdida sigmoid contrastive en lugar de softmax contrastive. Esta elección permite tratar cada par imagen-texto como una clasificación binaria independiente, lo que facilita el entrenamiento con lotes grandes y pares ruidosos. La carga se realiza a través de open_clip, que gestiona el preprocesado de imagen y el tokenizador.

El afinamiento se hizo sobre los memes de MemeCap con el texto incrustado en las imágenes eliminado, y se añadieron frases cortas del tipo "use this meme when ..." para cada plantilla, generadas por un modelo de lenguaje (GPT vía OpenAI Codex) tras inspeccionar cada imagen. El conjunto de situaciones vive en el dataset Vedant3907/Meme-Situations. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO (no aplicable en un modelo de recuperación). La innovación principal es la receta de limpieza de texto en imágenes y la generación automática de descripciones situacionales para alinear el espacio texto-imagen con el uso real de búsqueda de memes.

## Capacidades

- Recuperación texto-a-imagen: dada una consulta en inglés, devuelve las plantillas de meme más afines mediante similitud coseno en el espacio latente compartido.
- Recuperación imagen-a-texto y clasificación zero-shot de imágenes (pipeline declarado: zero-shot-image-classification).
- Descripción literal de la imagen: es el mejor modelo del proyecto en consultas del tipo "a cat wearing sunglasses" o "man in a suit pointing at a screen" (95,8% top-10 en MemeCap).
- Búsqueda por situación ("when the game crashes right before saving"): funciona, pero con menor calidad que el modelo CLIP ViT-L/14 del mismo proyecto.
- Soporte de búsqueda semántica bilingüe: no disponible; solo inglés.
- Tool calling / function calling: no aplicable (no es un modelo generativo).
- Agentes y razonamiento multi-paso: no aplicable.
- Capacidades especiales: embeddings normalizados reutilizables (se pueden precalcular los vectores de las plantillas y ejecutar solo el encoder de texto en cada búsqueda).

## Casos de uso

- Buscador de memes en una aplicación web o bot: el usuario escribe una situación y el modelo devuelve las plantillas candidatas. El demo oficial (Hugging Face Spaces) implementa exactamente este flujo; conviene precalcular los embeddings de las plantillas y usar solo el encoder de texto por consulta para reducir latencia.
- Moderación y catalogación de memes: clasificar automáticamente imágenes subidas por usuarios contra un catálogo de plantillas conocidas, detectando duplicados o variantes mediante similitud de embeddings de imagen.
- Organización de una biblioteca personal de memes: indexar una carpeta local de imágenes y permitir búsquedas por descripción visual ("gato con gafas de sol", "hombre traje señalando pantalla") gracias a su buen rendimiento en descripción de imagen.
- Enriquecimiento de datasets de memes: generar etiquetas o descripciones automáticas para cada plantilla comparando su embedding con un vocabulario de descripciones candidatas (clasificación zero-shot).
- Investigación en recuperación multimodal: servir como baseline especializado frente a CLIP y SigLIP genéricos en experimentos sobre dominio de memes, con la ventaja de compartir receta y datos con los otros modelos de la colección.
- Filtrado en pipelines de generación de contenido: dado un texto generado, recuperar la plantilla de meme más adecuada para ilustrarlo en un sistema de publicación automática o de respuesta en redes.
- Recomendación contextual en chats: integrar el encoder de texto para sugerir memes relevantes a la conversación, usando los embeddings precalculados de un catálogo curado.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los 10 primeros resultados.

Conjunto de test de MemeCap (559 memes), top-10:

| Tipo de consulta | SigLIP 2 L sin afinar | Este modelo | CLIP B/16 afinado (AVB) |
|---|---|---|---|
| Significado (lo que dice el meme) | 27,7 | 36,9 | 34,8 |
| Título de Reddit | 14,5 | 15,2 | no disponible |
| Descripción de la imagen | 90,0 | 95,8 | 93,2 |

Búsquedas por situación ("when ..."), top-1 / top-5 / top-10:

| Test | SigLIP 2 L sin afinar | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 0,8 / 3,3 / 6,1 | 5,6 / 16,6 / 23,7 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 1,5 / 5,4 / 8,6 | 7,9 / 19,3 / 29,4 |
| Los mismos 250, con el bonus de coincidencia de frase de la app | 1,6 / 5,6 / 9,0 | 10,6 / 26,8 / 37,1 |

Comparativa de todos los modelos de partida (mismos datos, receta y tests), top-10:

| Modelo de partida | Significado | Imagen | Situación (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 (este modelo) | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (modelo principal) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,5 GB en FP16 para los pesos (882 M de parámetros), más memoria para activaciones y lote de imágenes; con cuantización a FP16/INT8 el consumo baja, aunque no se publican recetas de cuantización oficiales.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para FP16; A100, H100 o L40S para indexación masiva por lotes. Una RTX 4090 procesa lotes grandes con holgura.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- Despliegue: open_clip (referencia oficial), exportación a ONNX o TorchScript para servir con Triton o FastAPI; también es posible usar el encoder de texto por separado para búsquedas de baja latencia. No hay soporte documentado de vLLM, llama.cpp ni Ollama (no es un modelo generativo).
- Latencia y throughput: no se publican cifras oficiales. En la práctica, precalcular los embeddings de las plantillas y ejecutar solo el encoder de texto reduce la latencia por consulta a decenas de milisegundos en GPU moderna; la codificación de imágenes es la parte más costosa y se hace una sola vez por catálogo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Fortaleza principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-SigLIP2-L-16 (este) | 882 M | 64 tokens, imagen 256x256 | Descripción de imagen (95,8 top-10) | Apache 2.0 | Hugging Face, open_clip |
| Meme-Search-CLIP-ViT-L-14 | 428 M | 77 tokens, imagen 224x224 | Búsqueda por situación (42,2 top-10) | Apache 2.0 | Hugging Face, open_clip |
| Meme-Search-CLIP-ViT-B-16 | 150 M | 77 tokens, imagen 224x224 | Rápido en CPU y portátiles | Apache 2.0 | Hugging Face, open_clip |
| SigLIP 2 L/16-256 (base, sin afinar) | 882 M | 64 tokens, imagen 256x256 | Modelo generalista; peor en memes | Apache 2.0 (según modelo base) | Hugging Face, timm |

## Limitaciones y advertencias

- Sesgo cultural: entrenado con memes de Reddit (MemeCap), conoce mejor la cultura de memes occidental; plantillas de otras culturas funcionan peor.
- Frases técnicas y de machine learning: el modelo rinde peor con vocabulario especializado; funciona mejor con situaciones cotidianas, trabajo, escuela, gaming y emociones.
- Ambigüedad inherente: muchas plantillas pueden encajar en una misma situación, por lo que las métricas estrictas de "una única respuesta correcta" subestiman la utilidad real de los resultados.
- Origen de los datos de situación: las frases "use this meme when ..." fueron generadas por un modelo de lenguaje (GPT vía OpenAI Codex) tras inspeccionar cada imagen, lo que puede introducir sesgos o errores de descripción.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otras lenguas.
- Alucinación: no aplica en el sentido generativo (no produce texto libre), pero puede devolver plantillas poco adecuadas si la consulta cae fuera de su dominio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de los datasets de origen (MemeCap) y de las imágenes de memes, cuyos derechos pueden no estar cubiertos por la licencia del modelo.
- Producción: no hay cifras publicadas de latencia ni de cuantización; validar el rendimiento en el catálogo concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Vedant3907/meme-search
- Modelo principal (CLIP ViT-L/14): https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Modelo ligero (CLIP ViT-B/16): https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Colección Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Modelo base SigLIP 2 L/16-256 (timm): https://huggingface.co/timm/ViT-L-16-SigLIP2-256
- Paper de SigLIP (arXiv:2305.13703): https://arxiv.org/abs/2305.13703
- Perfil del autor: https://huggingface.co/Vedant3907
