# Vedant3907/Meme-Search-CLIP-ViT-L-14

## Resumen

Meme-Search-CLIP-ViT-L-14 es un modelo de doble codificador (imagen + texto) obtenido por ajuste fino de OpenAI CLIP ViT-L/14 sobre plantillas de memes sin texto y frases de situacion del estilo "when ...". Lo desarrolla Vedant Rajpurohit (usuario Vedant3907 de Hugging Face) y su objetivo es resolver la recuperacion texto-imagen en el dominio concreto de memes: el usuario describe una situacion en ingles llano y el modelo devuelve la plantilla de meme cuyo gesto o reaccion encaja mejor.

La diferencia frente a CLIP estandar es que este modelo no empareja palabras con objetos visibles ("game" con un mando), sino el tono emocional de la situacion con la reaccion de la imagen. Se distribuye con licencia MIT en formato safetensors (FP16), con 428 millones de parametros, entrada de imagen de 224 x 224 y textos de hasta 77 tokens. La libreria de inferencia es open_clip.

Es relevante porque demuestra que un ajuste fino especifico de dominio sobre un CLIP grande mejora de forma clara la recuperacion por situacion (top 10 del 8,3 % al 28,9 % en el conjunto de test de MemeCap) frente al CLIP original, y porque publica en abierto tanto el dataset de situaciones como los modelos comparados de la misma coleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador contrastivo (encoder de imagen ViT-L/14 + encoder de texto), base openai/clip-vit-large-patch14 |
| Parametros totales | 428 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de entrada 224 x 224 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16, formato safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), tamano del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura CLIP de dos torres: un ViT-L/14 para imagenes y un transformer de texto, ambos proyectados a un espacio comun donde se calcula similitud coseno. No hay cambios estructurales respecto al modelo base; el ajuste es de pesos mediante entrenamiento contrastivo.

El ajuste fino se realizo sobre el dataset MemeCap (Leonardo6/memecap) con el texto superpuesto eliminado de cada imagen, combinado con frases cortas de situacion ("use this meme when ...") escritas para cada plantilla y publicadas en Vedant3907/Meme-Situations. El autor indica que el planteamiento sigue el proyecto de busqueda de memes de Neural Breakdown con AVB (CLIP ajustado sobre MemeCap), pero partiendo de un modelo base mayor (ViT-L/14 en lugar de ViT-B/16) y anadiendo las frases de situacion. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo que no aplica a un modelo contrastivo de este tipo.

## Capacidades

- Recuperacion texto-imagen y imagen-texto en el dominio de memes: dado un texto de situacion, devuelve las plantillas mas afines por similitud coseno.
- Clasificacion de imagen zero-shot (pipeline declarado: zero-shot-image-classification).
- Busqueda por descripcion literal de la imagen ("a cat in sunglasses"), con top 10 del 93,5 % en el test de MemeCap.
- Busqueda por significado o mensaje del meme ("what the meme says"), con top 10 del 39,3 %.
- Busqueda por titulo de Reddit, con top 10 del 19,0 %.
- Codificacion de imagenes reutilizable: los vectores de las plantillas se calculan una vez y se guardan, de modo que cada consulta solo requiere el encoder de texto.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente; es un modelo de representacion, no generativo.
- No soporta vision generativa ni audio; la entrada de imagen esta fijada a 224 x 224.

## Casos de uso

- Buscador de plantillas de memes en una aplicacion web: el usuario escribe "when the game crashes right before saving" y el modelo devuelve las cinco plantillas mas adecuadas ordenadas por similitud. Es el caso principal y el que se demuestra en el Space publico del autor.
- Motor de recomendacion de memes en un bot de chat o foro: con los vectores de las plantillas precalculados, cada consulta solo ejecuta el encoder de texto, con latencia de milisegundos incluso en CPU, lo que permite responder en tiempo real.
- Etiquetado y organizacion automatica de una biblioteca de memes: el modelo permite agrupar plantillas por situacion o recuperar plantillas por descripcion visual, util para moderacion y catalogacion de contenido.
- Generacion de memes completos en un pipeline multimodal: el modelo selecciona la plantilla y un modelo vision-lenguaje posterior escribe el texto (setup y punchline) en las cajas de texto de la plantilla, como describe el proyecto del autor.
- Clasificacion zero-shot de imagenes en dominios de humor y cultura de internet: permite asignar categorias a imagenes nuevas sin entrenamiento adicional, aprovechando el pipeline zero-shot-image-classification.
- Investigacion sobre recuperacion multimodal de dominio especifico: sirve como referencia reproducible, ya que el autor publica el dataset de situaciones y compara cinco modelos de partida con la misma receta de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los diez primeros resultados.

Conjunto de test de MemeCap (559 memes), top 10:

| Tipo de consulta | CLIP L/14 original | Este modelo | CLIP B/16 ajustado de AVB |
|---|---|---|---|
| Significado (lo que dice el meme) | 29,9 | 39,3 | 34,8 |
| Titulo de Reddit | 16,1 | 19,0 | no disponible |
| Descripcion de la imagen | 82,2 | 93,5 | 93,2 |

Busquedas por situacion ("when ..."), top 1 / top 5 / top 10:

| Test | CLIP L/14 original | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 1,8 / 5,6 / 8,3 | 7,2 / 20,2 / 28,9 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 3,0 / 9,1 / 12,9 | 10,8 / 30,6 / 42,2 |
| Los mismos 250, con el bonus de coincidencia de frase de la app | 2,4 / 8,6 / 15,2 | 12,1 / 37,6 / 50,2 |

Comparacion de modelos de partida (mismos datos, misma receta y mismos tests), top 10:

| Modelo de partida | Significado | Imagen | Situacion (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (este modelo) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los 428 M de parametros, mas el overhead de activaciones y del preprocesado de imagen; el repositorio ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. En la practica esta sobredimensionado para GPUs de centro de datos.
- Cabe en GPU de consumo y tambien en CPU: el autor indica que, con los vectores de las plantillas precalculados, cada busqueda solo ejecuta el encoder de texto y tarda unos pocos milisegundos incluso en CPU.
- Opciones de despliegue: open_clip (via hf-hub), con pesos safetensors; no se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de representacion.
- Latencia y throughput: no se publican cifras medidas de latencia ni de throughput; solo la indicacion cualitativa de milisegundos por consulta de texto con los vectores precalculados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (situacion, top 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-CLIP-ViT-L-14 (este) | 428 M | 77 tokens, 224 x 224 | 42,2 (250 retenidos) | MIT | Hugging Face, open_clip |
| Meme-Search-CLIP-ViT-B-16 | 150 M | 77 tokens, 224 x 224 | 33,2 | MIT | Hugging Face, open_clip |
| Meme-Search-SigLIP2-L-16 | 882 M | no disponible | 29,4 | MIT | Hugging Face |
| OpenAI CLIP ViT-L/14 (base sin ajustar) | 428 M | 77 tokens, 224 x 224 | 12,9 | MIT (segun el modelo base) | Hugging Face |

El modelo de este ficha es el de mayor rendimiento en busqueda por situacion de la coleccion, a costa de un tamano intermedio entre el B/16 y el SigLIP 2 L/16. El SigLIP 2 L/16 es mejor en descripcion literal de la imagen (95,8 frente a 93,5), por lo que la eleccion depende del tipo de consulta.

## Limitaciones y advertencias

- Entrenado sobre memes de Reddit (MemeCap): conoce la cultura de memes de internet occidental y puede fallar con referencias locales, no anglosajonas o posteriores a la fecha de los datos.
- Solo soporta ingles; las consultas en castellano no estan cubiertas por el entrenamiento.
- Riesgo de recuperacion incorrecta en consultas ambiguas: incluso en el mejor escenario, el top 1 por situacion es del 7,2 % en el test de MemeCap, por lo que conviene presentar varios resultados al usuario en lugar de uno solo.
- El texto superpuesto en las imagenes debe eliminarse antes de indexar; las plantillas con texto pueden degradar la calidad de la recuperacion.
- La entrada de imagen esta fijada a 224 x 224 y el texto a 77 tokens, lo que limita descripciones largas.
- Licencia MIT: permite uso comercial, pero el modelo deriva de openai/clip-vit-large-patch14, cuyos terminos deben respetarse igualmente.
- No es un modelo generativo: no produce texto ni imagenes, solo representaciones; cualquier flujo completo de generacion de memes requiere un modelo adicional.
- No se documentan sesgos especificos mas alla de la advertencia generica del autor sobre el origen Reddit de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Vedant3907/meme-search
- Blog del autor sobre el dataset y la comparacion CLIP frente a SigLIP 2: https://www.veedant.dev/blog/meme-search-clip
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Coleccion Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo hermano CLIP ViT-B/16: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Modelo hermano SigLIP 2 L/16: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Articulo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2305.13703
