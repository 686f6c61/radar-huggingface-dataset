# Vedant3907/Meme-Search-SigLIP2-L-16

## Resumen

Meme-Search-SigLIP2-L-16 es un modelo de vision-lenguaje de doble codificador (dual encoder) desarrollado por Vedant Rajpurohit, afinado a partir de Google SigLIP 2 L/16-256 (882M parametros) para busqueda de plantillas de memes. El modelo recibe una descripcion textual en ingles y devuelve la plantilla de meme cuyo contenido visual encaja mejor, funcionando como un sistema de recuperacion imagen-texto y clasificacion zero-shot.

Su relevancia radica en que aborda un problema practico poco cubierto por los modelos genericos: la recuperacion semantica sobre memes, un dominio con vocabulario visual muy especifico (caras reconocibles, expresiones exageradas, plantillas iconicas). Segun la model card, destaca especialmente en descripciones literales de la imagen ("un gato con gafas de sol"), donde alcanza un 95,8% de acierto en top-10 sobre el conjunto de test de MemeCap, superando a SigLIP 2 L sin afinar (90,0%) y a CLIP B/16 afinado (93,2%).

El modelo se distribuye en formato safetensors con pesos en FP16, bajo licencia Apache 2.0, y se carga mediante la libreria open_clip. Es uno de los tres modelos de la coleccion Meme Search del autor, junto a dos variantes basadas en CLIP (ViT-L/14 y ViT-B/16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder (encoder de imagen ViT-L/16 + encoder de texto), contraste sigmoide (SigLIP) |
| Parametros totales | 882M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Texto hasta 64 tokens; imagen de entrada 256 x 256 px |
| Tipos de cuantizacion | FP16 (pesos safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SigLIP 2, un dual encoder con encoder de imagen basado en ViT-L/16 y encoder de texto, entrenado con funcion de perdida de contraste sigmoide en lugar del softmax clasico de CLIP. Parte de los pesos de `timm/ViT-L-16-SigLIP2-256` de Google, cargados a traves de open_clip, y se afina sobre memes del dataset MemeCap con el texto eliminado de cada imagen, junto con situaciones cortas del tipo "use this meme when ..." escritas para cada plantilla.

Los datos de entrenamiento proceden de dos fuentes: `Leonardo6/memecap` (memes de Reddit) y `Vedant3907/Meme-Situations` (situaciones anotadas por el autor). La model card no detalla el numero exacto de tokens ni la composicion completa del dataset, ni menciona el uso de RLHF o DPO. El proceso de afinado sigue la misma receta que el resto de modelos de la coleccion Meme Search, lo que permite comparaciones controladas entre arquitecturas base (SigLIP 2 B/16, SigLIP 2 L/16, CLIP B/16, CLIP L/14).

## Capacidades

- Recuperacion imagen-texto y texto-imagen: dado un texto en ingles, devuelve las plantillas de meme mas relevantes ordenadas por similitud.
- Clasificacion zero-shot de imagenes: la pipeline declarada es `zero-shot-image-classification`.
- Descripcion literal de la imagen: mejor modelo de la coleccion para consultas del tipo "a cat wearing sunglasses" o "man in a suit pointing at a screen".
- Busqueda por situacion: soporta consultas "when ..." aunque con menor rendimiento que la variante CLIP ViT-L/14 del mismo autor.
- Codificacion de imagenes y textos por separado, lo que permite precalcular los embeddings de la biblioteca de memes y ejecutar solo el encoder de texto en cada busqueda.
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo de razonamiento: es un modelo de embeddings, no un LLM.

## Casos de uso

- Motor de busqueda de memes en una aplicacion web: el usuario escribe una situacion y el modelo devuelve las plantillas candidatas. Los embeddings de las plantillas se precalculan una vez y cada consulta solo ejecuta el encoder de texto, con latencia baja.
- Moderacion y clasificacion de contenido visual: al ser un clasificador zero-shot, permite etiquetar imagenes con categorias definidas en texto sin reentrenamiento.
- Organizacion automatica de bibliotecas de imagenes: agrupar plantillas de memes por tematica o expresion visual dominante usando similitud entre embeddings de imagen.
- Filtrado de resultados en pipelines de generacion: descartar imagenes generadas que no correspondan a la descripcion solicitada, comparando el embedding de la imagen con el del prompt.
- Sistemas de recomendacion de plantillas: sugerir memes similares a uno dado calculando la similitud coseno entre embeddings de imagen.
- Anotacion asistida de datasets: proponer descripciones cortas para imagenes nuevas y validar su coherencia con el contenido visual.
- Busqueda dentro de un chatbot o asistente: integrar el modelo como herramienta de recuperacion cuando el usuario pide un meme para una situacion concreta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los 10 primeros resultados.

Conjunto de test de MemeCap (559 memes), top 10:

| Tipo de consulta | SigLIP 2 L sin afinar | Este modelo | CLIP B/16 afinado (AVB) |
|---|---|---|---|
| Significado (lo que dice el meme) | 27,7 | 36,9 | 34,8 |
| Titulo de Reddit | 14,5 | 15,2 | no disponible |
| Descripcion de la imagen | 90,0 | 95,8 | 93,2 |

Busquedas por situacion ("when ..."), top 1 / top 5 / top 10:

| Test | SigLIP 2 L sin afinar | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 0,8 / 3,3 / 6,1 | 5,6 / 16,6 / 23,7 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 1,5 / 5,4 / 8,6 | 7,9 / 19,3 / 29,4 |
| Los mismos 250, con el bonus de coincidencia de frase de la app | 1,6 / 5,6 / 9,0 | 10,6 / 26,8 / 37,1 |

Comparativa de todos los modelos base probados (mismos datos, misma receta, mismos tests), top 10:

| Modelo base | Significado | Imagen | Situacion (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 (este modelo) | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (modelo principal) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en FP16 para los pesos completos; el repo ocupa 1,8 GB. En la practica, con overhead de activaciones y procesamiento de imagenes, se recomienda reservar entre 2,5 y 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores. Para lotes grandes o despliegue en servidor, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas consumer con 4 GB o mas. Tambien es viable en CPU para busquedas puntuales, aunque con mayor latencia.
- Opciones de despliegue: open_clip (libreria oficial), exportacion a ONNX o TorchScript para servidores de inferencia; no se documenta soporte nativo en vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card sugiere precalcular los embeddings de la biblioteca de memes para que cada busqueda solo ejecute el encoder de texto, lo que reduce drasticamente el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-SigLIP2-L-16 (este) | 882M | Texto 64 tokens, imagen 256 px | Mejor en descripcion de imagen (95,8 top-10) | Apache 2.0 | Hugging Face |
| Meme-Search-CLIP-ViT-L-14 | 428M | No disponible en la informacion | Mejor en situaciones (42,2 top-10) y significado (39,3) | No disponible en la informacion | Hugging Face |
| Meme-Search-CLIP-ViT-B-16 | 150M | No disponible en la informacion | Rapido en CPU, 33,2 en situaciones | No disponible en la informacion | Hugging Face |
| SigLIP 2 L/16-256 sin afinar | 882M | Texto 64 tokens, imagen 256 px | Base: 90,0 en descripcion de imagen | Apache 2.0 (modelo base de Google) | Hugging Face / timm |

## Limitaciones y advertencias

- Sesgo cultural: entrenado sobre memes de Reddit (MemeCap), conoce mejor la cultura de memes occidental; las plantillas de otras culturas rinden peor.
- Frases tecnicas y de machine learning: siguen siendo dificiles para el modelo; funciona mejor con situaciones cotidianas, trabajo, escuela, gaming y emociones.
- Ambiguedad: muchas plantillas pueden encajar en una misma situacion, por lo que la evaluacion estricta de un unico resultado correcto penaliza al modelo.
- Idioma: solo ingles; las consultas en castellano no estan soportadas de forma nativa.
- Alucinacion: al ser un modelo de recuperacion, no genera texto, pero puede devolver plantillas poco relacionadas cuando la consulta esta fuera de dominio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (MemeCap y Meme-Situations) si se redistribuyen datos derivados.
- Para busquedas por situacion ("when ...") el autor recomienda explicitamente usar Meme-Search-CLIP-ViT-L-14 en lugar de este modelo.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Vedant3907/meme-search
- Blog del autor sobre la preparacion del dataset y la comparativa CLIP vs SigLIP 2: https://www.veedant.dev/blog/meme-search-clip
- Modelo principal de la coleccion (CLIP ViT-L/14): https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Variante ligera (CLIP ViT-B/16): https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Coleccion Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo base SigLIP 2: https://huggingface.co/timm/ViT-L-16-SigLIP2-256
- Paper de referencia (arXiv:2305.13703): https://arxiv.org/abs/2305.13703
