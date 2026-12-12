# Vedant3907/Meme-Search-CLIP-ViT-L-14

## Resumen

Meme-Search-CLIP-ViT-L-14 es un modelo de recuperación imagen-texto desarrollado por Vedant Rajpurohit (usuario Vedant3907 en Hugging Face) mediante ajuste fino supervisado de OpenAI CLIP ViT-L/14. Su propósito no es el emparejamiento convencional entre palabras y objetos visibles, sino la alineación entre la descripción de una situación cotidiana en inglés y la emoción o reacción que representa una plantilla de meme. Por ejemplo, la consulta "when the game crashes right before saving" debería devolver una plantilla con una cara de frustración o grito.

El modelo es un codificador dual contrastivo de 428 millones de parámetros con pesos en FP16 y safetensors, cargado a través de la librería `open_clip`. Acepta imágenes de 224x224 píxeles y textos de hasta 77 tokens. Se entrenó sobre el conjunto MemeCap con el texto de los memes borrado, complementado con frases de situación del tipo "use this meme when..." publicadas como dataset independiente.

La relevancia actual del modelo reside en su especialización: mejora sustancialmente a CLIP original en búsqueda por situación (top 10 del 8,3 % al 28,9 % en el conjunto de test estándar de MemeCap), un caso de uso que los sistemas de recuperación multimodal genéricos resuelven mal. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (image encoder + text encoder) contrastivo, basado en Vision Transformer ViT-L/14 |
| Parametros totales | 428 millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de entrada 224x224 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | openai/clip-vit-large-patch14 |
| Libreria de carga | open_clip |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

La arquitectura es la de CLIP ViT-L/14: un codificador de imagen basado en Vision Transformer con parches de 14x14 y un codificador de texto tipo transformer, entrenados de forma contrastiva para proyectar imágenes y textos a un espacio latente compartido. El ajuste fino parte de los pesos de OpenAI CLIP ViT-L/14 cargados mediante `open_clip` y conserva la estructura de codificador dual, de modo que la inferencia consiste en calcular productos escalares normalizados entre embeddings de texto y de imagen.

El entrenamiento se realizó sobre los memes del dataset MemeCap con el texto incrustado en las imágenes eliminado, junto con frases cortas de situación escritas específicamente para cada plantilla. El dataset resultante (plantillas en blanco más frases de situación, con el mismo split que el proyecto original) se publica como Vedant3907/Meme-Situations. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un modelo contrastivo, el objetivo de entrenamiento es la pérdida de similitud coseno entre pares imagen-texto, no un ajuste por preferencias.

## Capacidades

- Recuperación texto-a-imagen: dada una frase de situación en inglés, devuelve las plantillas de meme más afines semánticamente.
- Recuperación imagen-a-texto y clasificación zero-shot de imágenes, heredadas de la arquitectura CLIP.
- Alineación semántica de "sensación" o emoción, no solo de objetos visibles en la imagen.
- Búsqueda por descripción literal de la imagen (top 10 del 93,5 % en el conjunto de test de MemeCap).
- Búsqueda por título de Reddit (top 10 del 19,0 %), útil para consultas breves y coloquiales.
- Codificación eficiente: los embeddings de imagen pueden precalcularse una vez, de modo que cada consulta de texto se resuelve en milisegundos incluso en CPU.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo de pensamiento; no es un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Buscador de memes por situación: el usuario escribe "when the game crashes right before saving" y el sistema devuelve las cinco plantillas más adecuadas; el modelo está entrenado específicamente para este tipo de consulta y supera a CLIP original en un factor de más de tres en top 10.
- Integración en aplicaciones de creación de memes: tras seleccionar la plantilla, un modelo visión-lenguaje escribe el texto en las cajas de la imagen; el proyecto original documenta este flujo completo situación → plantilla → meme terminado.
- Moderación y etiquetado de contenido en plataformas de memes: clasificación zero-shot de plantillas por temática o tono emocional sin necesidad de reentrenar un clasificador.
- Organización automática de bibliotecas de imágenes: indexación de grandes colecciones de plantillas mediante embeddings de imagen precalculados y búsqueda posterior por texto en milisegundos.
- Asistentes conversacionales con respuesta visual: selección automática de una imagen de reacción adecuada al mensaje del usuario en chats o bots.
- Investigación en recuperación multimodal: el modelo y su dataset asociado permiten reproducir y comparar experimentos de ajuste fino de CLIP sobre dominios culturales específicos.
- Filtrado previo en pipelines de generación: descartar plantillas irrelevantes antes de invocar un modelo generativo más costoso, reduciendo latencia y consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los diez primeros resultados.

| Consulta | CLIP L/14 original | Este modelo | CLIP B/16 ajustado (AVB) |
|---|---|---|---|
| Significado (lo que dice el meme), top 10 | 29,9 | 39,3 | 34,8 |
| Título de Reddit, top 10 | 16,1 | 19,0 | no disponible |
| Descripción de la imagen, top 10 | 82,2 | 93,5 | 93,2 |

Búsqueda por situación ("when ..."), formato top 1 / top 5 / top 10:

| Conjunto de test | CLIP L/14 original | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 1,8 / 5,6 / 8,3 | 7,2 / 20,2 / 28,9 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 3,0 / 9,1 / 12,9 | 10,8 / 30,6 / 42,2 |
| Los mismos 250, con bonificación de coincidencia de frase de la app | 2,4 / 8,6 / 15,2 | 12,1 / 37,6 / 50,2 |

Comparación de modelos de partida con el mismo recetario y tests (top 10):

| Modelo de partida | Significado | Imagen | Situación (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (este modelo) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 para los 428 millones de parámetros; menos de 1 GB si se cuantiza a int8, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobradas para este modelo. El cuello de botella es la codificación de imágenes, no el texto.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecución en CPU viable: el autor indica que la búsqueda por texto tarda milisegundos en CPU si los embeddings de imagen están precalculados.
- Opciones de despliegue: `open_clip` con `create_model_and_transforms` y `get_tokenizer` desde el Hub; exportación a ONNX o TorchScript posible pero no documentada por el autor; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no se publican cifras concretas más allá de la indicación de "unos pocos milisegundos" por consulta de texto en CPU con embeddings precalculados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Situación top 10 (250 retenidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-CLIP-ViT-L-14 (este) | 428 M | 77 tokens | 42,2 | MIT | Hugging Face |
| Meme-Search-CLIP-ViT-B-16 | 150 M | 77 tokens | 33,2 | MIT | Hugging Face |
| Meme-Search-SigLIP2-L-16 | 882 M | 64 tokens (SigLIP) | 29,4 | MIT | Hugging Face |
| OpenAI CLIP ViT-L/14 (sin ajustar) | 428 M | 77 tokens | 12,9 | MIT | Hugging Face |

Dentro de la propia colección del autor, el modelo ViT-L/14 es el más preciso para consultas por situación; el ViT-B/16 es la opción ligera para CPU y el SigLIP2-L/16 destaca en descripción literal de la imagen (95,8 en top 10 frente a 93,5).

## Limitaciones y advertencias

- Sesgo cultural: entrenado sobre memes de Reddit (MemeCap), conoce mejor la cultura de internet occidental; las plantillas de otras culturas funcionan peor.
- Dificultad con jerga técnica y de machine learning: consultas como "training loss hits flat" pueden devolver imágenes de personas siendo golpeadas por una interpretación literal.
- Riesgo de recuperación irrelevante: al tratarse de un modelo de recuperación y no generativo, no alucina texto, pero puede ordenar plantillas sin relación semántica real con la consulta.
- Idioma: solo inglés; las consultas en castellano no están soportadas de forma fiable.
- Contexto de texto corto: 77 tokens, suficiente para frases de situación pero no para párrafos largos.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución al autor y al modelo base de OpenAI.
- Sin datos publicados sobre cuantización, versiones ONNX ni latencia en GPU; la integración en producción requiere validación propia.
- El modelo está pensado para plantillas de meme sin texto incrustado; el rendimiento puede degradarse con imágenes que ya contienen texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Colección Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo ligero CLIP ViT-B/16: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Modelo SigLIP2-L/16: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Perfil del autor: https://huggingface.co/Vedant3907
- Modelo base OpenAI CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Paper de referencia (arXiv 2305.13703): https://arxiv.org/abs/2305.13703
