# Vedant3907/Meme-Search-CLIP-ViT-B-16

## Resumen

Meme-Search-CLIP-ViT-B-16 es un modelo de doble codificador (imagen y texto) basado en OpenAI CLIP ViT-B/16 y afinado por Vedant Rajpurohit para la búsqueda de plantillas de memes a partir de una descripción textual de una situación. El usuario escribe una frase en inglés ("when the game crashes right before saving") y el modelo devuelve la plantilla de meme en blanco que mejor encaja, mediante recuperación texto-a-imagen y clasificación de imagen zero-shot.

Es la variante pequena y rapida del proyecto Meme Search: con 150 millones de parametros es aproximadamente tres veces menor que el modelo principal CLIP ViT-L/14, lo que permite ejecutarlo en CPU o en un portatil. El afinado se realizo sobre MemeCap con el texto eliminado de cada imagen, junto con frases cortas del tipo "use this meme when ..." generadas para cada plantilla.

Su relevancia practica radica en que mejora de forma notable la recuperacion por situacion frente a CLIP B/16 sin afinar (top 10 de 7,4 a 24,8 en el conjunto de test de 559 memes) y se acerca al modelo de referencia AVB en consultas de significado (33,6 frente a 34,8), con una licencia MIT permisiva y pesos en safetensors de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador contrastivo (image encoder + text encoder), CLIP ViT-B/16 |
| Parametros totales | 150 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Texto de hasta 77 tokens; imagen de entrada de 224 x 224 pixeles |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | open_clip |
| Modelo base | openai/clip-vit-base-patch16 |
| Dataset de entrenamiento | Leonardo6/memecap y Vedant3907/Meme-Situations |
| Tamano del repositorio | 0,3 GB |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo es un doble codificador contrastivo estandar de CLIP: un codificador de imagen ViT-B/16 con parches de 16 x 16 sobre entradas de 224 x 224 y un codificador de texto tipo transformer con ventana de 77 tokens. Ambos producen embeddings normalizados en un espacio comun, de modo que la similitud coseno entre el vector de texto y el vector de imagen actua como puntuacion de relevancia.

El afinado parte de `openai/clip-vit-base-patch16` cargado mediante `open_clip`. Los datos de entrenamiento combinan las imagenes de MemeCap con el texto borrado de cada meme y anotaciones de situacion ("use this meme when ...") del dataset Meme-Situations, con el objetivo de alinear situaciones cotidianas con plantillas de meme. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un modelo contrastivo, el entrenamiento tipico es de tipo contrastivo supervisado, no de ajuste por preferencias. La inferencia recomendada consiste en precalcular los embeddings de la biblioteca de plantillas una sola vez y usar solo el codificador de texto en cada busqueda.

## Capacidades

- Recuperacion texto-a-imagen: devuelve las plantillas de meme mas relevantes para una situacion descrita en ingles.
- Recuperacion imagen-texto: permite ordenar imagenes frente a una consulta textual mediante similitud coseno.
- Clasificacion de imagen zero-shot, que es el pipeline declarado en Hugging Face.
- Busqueda por significado del meme, por titulo de Reddit y por descripcion de la imagen.
- Busqueda por situacion ("when ..."), el caso de uso principal del proyecto.
- Codificacion de imagenes y de texto por separado, lo que permite indexar una biblioteca una vez y consultar solo con texto.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado en ingles.
- No es un modelo generativo: no produce texto, codigo ni razonamiento, y no soporta tool calling ni agentes.

## Casos de uso

- Buscador de memes en una aplicacion web o bot: se indexan las plantillas en blanco una sola vez y cada consulta del usuario se resuelve codificando unicamente la frase de situacion, con una latencia muy baja al usar solo el codificador de texto.
- Autocompletado de memes en un editor o red social: al escribir una situacion o un estado de animo, el modelo sugiere las plantillas mas adecuadas del catalogo, aprovechando su buen rendimiento en situaciones cotidianas, trabajo, estudios, gaming y emociones.
- Moderacion y organizacion de una biblioteca de memes: el modelo permite etiquetar y agrupar plantillas por descripcion de imagen (91,4 de top 10 en descripcion de imagen) para construir un catalogo navegable.
- Clasificacion zero-shot de imagenes en categorias definidas por texto: al ser un CLIP afinado, puede usarse para asignar etiquetas textuales a imagenes sin entrenamiento adicional en la tarea.
- Despliegue en portatil o servidor CPU: con 150 millones de parametros y 0,3 GB de pesos en FP16, es adecuado para entornos sin GPU, como una demo local o un servicio interno de bajo trafico.
- Filtrado previo en un pipeline de generacion de memes: el modelo selecciona la plantilla y despues otro sistema (un LLM o un generador de imagenes) coloca el texto, reduciendo el espacio de busqueda del resto del pipeline.
- Investigacion sobre recuperacion multimodal: sirve como punto de partida reproducible y ligero para comparar estrategias de recuperacion texto-imagen con CLIP y SigLIP 2.

## Benchmarks y rendimiento

Todos los resultados se miden sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los diez primeros resultados.

Conjunto de test de MemeCap (559 memes), top 10:

| Tipo de consulta | CLIP B/16 sin afinar | Este modelo | CLIP B/16 afinado de AVB |
|---|---|---|---|
| Significado (lo que dice el meme) | 26,5 | 33,6 | 34,8 |
| Titulo de Reddit | 15,9 | 17,4 | No disponible |
| Descripcion de la imagen | 80,1 | 91,4 | 93,2 |

Busquedas por situacion ("when ..."), top 1 / top 5 / top 10:

| Prueba | CLIP B/16 sin afinar | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 1,6 / 5,2 / 7,4 | 6,7 / 17,5 / 24,8 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 1,8 / 6,5 / 12,4 | 8,2 / 24,2 / 33,2 |
| Los mismos 250, con el bonus de coincidencia de frase de la aplicacion | 2,0 / 6,0 / 11,9 | 10,7 / 29,4 / 42,2 |

Comparativa de todos los modelos de partida (mismos datos, misma receta y mismas pruebas), top 10:

| Modelo de partida | Significado | Imagen | Situacion (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (modelo principal) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 a 1 GB en FP16 para los pesos; el uso real depende del tamano del lote de imagenes indexadas. La indexacion de una biblioteca grande requiere memoria proporcional al numero de plantillas codificadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo esta pensado para CPU y portatiles, y funciona en GPU consumer como una RTX 3060 o superior sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: la libreria `open_clip` (carga directa desde el Hub con `open_clip.create_model_and_transforms` y `open_clip.get_tokenizer`); tambien es posible exportar a ONNX u otros runtimes, aunque no se documenta en la informacion disponible. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de doble codificador.
- Latencia y throughput estimados: no disponible de forma numerica. El autor indica que es la version "pequena y rapida" y que el coste por busqueda se reduce a codificar el texto si los embeddings de imagen se precalculan.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Mejor para | Licencia |
|---|---|---|---|---|
| Meme-Search-CLIP-ViT-B-16 (este modelo) | 150 M | CLIP ViT-B/16 afinado | Pequeno y rapido, CPU o portatil | MIT |
| Meme-Search-CLIP-ViT-L-14 | 428 M | CLIP ViT-L/14 afinado | Busquedas por situacion ("when ..."), modelo principal | No disponible en la informacion |
| Meme-Search-SigLIP2-L-16 | 882 M | SigLIP 2 L/16 afinado | Describir la imagen ("a cat in sunglasses") | No disponible en la informacion |
| CLIP ViT-B/16 de AVB (referencia) | 150 M aprox. | CLIP B/16 afinado en MemeCap | Significado del meme | No disponible en la informacion |

En la comparativa interna del proyecto, este modelo obtiene 33,6 en significado frente a 34,8 de AVB, 91,4 frente a 93,2 en descripcion de imagen y 33,2 en situacion sobre los 250 memes retenidos. El modelo principal L/14 alcanza 39,3 en significado y 42,2 en situacion, a costa de triplicar el tamano.

## Limitaciones y advertencias

- Sesgo cultural: entrenado con memes de Reddit (MemeCap), conoce mejor la cultura de memes occidental; las plantillas de otras culturas rinden peor.
- Frases tecnicas y de machine learning: siguen siendo dificiles; los mejores resultados se dan en situaciones cotidianas, trabajo, estudios, gaming y emociones.
- Ambiguedad intrinseca: muchas plantillas pueden encajar en una misma situacion, por lo que las metricas estrictas de "una unica respuesta correcta" subestiman la utilidad real de los resultados.
- Idioma: solo ingles; las consultas en castellano no estan soportadas de forma nativa.
- Contexto: el codificador de texto admite como maximo 77 tokens, insuficiente para descripciones largas o conversaciones multi-turno.
- No es generativo: no produce texto ni respuestas conversacionales; solo devuelve puntuaciones de similitud y rankings.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede devolver plantillas poco adecuadas cuando la situacion no tiene una correspondencia clara en el catalogo.
- Licencia MIT: permisiva para uso comercial, sin restricciones conocidas mas alla de la atribucion habitual; conviene revisar igualmente las condiciones del modelo base CLIP de OpenAI.
- Caveat de produccion: los resultados dependen de que la biblioteca de plantillas este limpia de texto y sea representativa del dominio de uso; conviene precalcular los embeddings de imagen y validar el umbral de similitud antes de exponer el buscador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Vedant3907/meme-search
- Blog del autor sobre el proyecto: https://www.veedant.dev/blog/meme-search-clip
- Modelo principal CLIP ViT-L/14: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Modelo SigLIP 2 L/16: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Dataset Meme-Situations: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Coleccion Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo base OpenAI CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- Paper de referencia (arXiv 2305.13703): https://arxiv.org/abs/2305.13703
