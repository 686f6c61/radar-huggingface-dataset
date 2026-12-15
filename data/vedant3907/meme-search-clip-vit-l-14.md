# Vedant3907/Meme-Search-CLIP-ViT-L-14

## Resumen

Meme-Search-CLIP-ViT-L-14 es un modelo de codificador dual (imagen y texto) obtenido mediante ajuste fino de OpenAI CLIP ViT-L/14, desarrollado por Vedant Rajpurohit (Vedant3907). Su proposito no es la clasificacion generica de imagenes, sino la recuperacion de plantillas de memes a partir de una descripcion situacional en ingles: el usuario escribe una situacion cotidiana ("when the game crashes right before saving") y el modelo devuelve las plantillas de meme cuyo gesto o reaccion encaja con esa situacion.

El modelo traslada la coincidencia semantica de CLIP desde la descripcion literal del contenido de la imagen hacia la "sensacion" de una situacion: una partida perdida se asocia a una cara gritando, un plan cancelado a una cara decepcionada. Para ello se ajusto sobre MemeCap con el texto de los memes borrado y con frases de situacion del tipo "use this meme when ..." anadidas por plantilla.

Es relevante porque demuestra que un ajuste fino ligero sobre un CLIP estandar mejora de forma sustancial la recuperacion de memes por situacion frente al CLIP original y frente a alternativas ajustadas sobre el mismo corpus, con un coste de inferencia muy bajo (los embeddings de imagen se calculan una vez y cada busqueda solo requiere el codificador de texto). El modelo tiene 428M parametros, pesos FP16 en safetensors, entrada de imagen 224x224 y texto de hasta 77 tokens, y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual contrastivo (image encoder + text encoder), base OpenAI CLIP ViT-L/14 cargado via open_clip |
| Parametros totales | 428M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (texto de entrada limitado a 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria open_clip) |
| Tamano del repositorio | 0,9 GB |
| Resolucion de imagen | 224 x 224 |
| Modelo base | openai/clip-vit-large-patch14 |
| Pipeline | zero-shot-image-classification |
| Datasets de entrenamiento | Leonardo6/memecap, Vedant3907/Meme-Situations |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de codificador dual de CLIP ViT-L/14: un codificador de vision basado en Vision Transformer con parches de 14x14 y un codificador de texto tipo transformer, ambos proyectando a un espacio comun donde se calcula similitud coseno. No se introduce ninguna modificacion estructural; el cambio esta en los pesos, obtenidos por ajuste fino contrastivo sobre el modelo base de OpenAI cargado a traves de open_clip.

El entrenamiento parte de MemeCap con el texto incrustado en cada meme eliminado de la imagen, de modo que el codificador de vision aprende la expresion o reaccion de la plantilla y no el chiste escrito. A esas plantillas se les anaden frases cortas de situacion del tipo "use this meme when ...", generadas para cada plantilla, que actuan como pares texto-imagen en el objetivo contrastivo. El conjunto resultante (plantillas en blanco y frases de situacion, con el mismo particionado) se publica como Vedant3907/Meme-Situations. El autor indica que el enfoque sigue el proyecto de busqueda de memes de Neural Breakdown con AVB (CLIP ajustado sobre MemeCap), pero partiendo de un modelo base mayor y anadiendo las frases de situacion. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset, la funcion de perdida ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO.

## Capacidades

- Recuperacion texto-a-imagen de plantillas de meme a partir de descripciones de situacion en ingles ("when ...").
- Recuperacion imagen-a-texto y clasificacion zero-shot de imagenes, heredadas del pipeline de CLIP.
- Coincidencia semantica orientada a la emocion o reaccion representada en la imagen, no solo a los objetos presentes.
- Procesamiento de texto en ingles de hasta 77 tokens por consulta.
- Procesamiento de imagenes RGB de 224x224 con el preprocesado estandar de open_clip.
- Generacion de embeddings reutilizables: los vectores de imagen pueden precalcularse y almacenarse para busquedas posteriores solo con el codificador de texto.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Buscador de memes por situacion: el usuario escribe una situacion en ingles y el modelo devuelve las plantillas mas adecuadas ordenadas por similitud coseno; es el caso de uso principal y el que motivó el ajuste fino.
- Aplicacion web de creacion de memes: el modelo actua como etapa de recuperacion (top 5 plantillas) dentro de un flujo en el que despues un modelo de vision-lenguaje escribe el texto del meme en los recuadros de la plantilla, como describe el autor en el proyecto completo.
- Moderacion y organizacion de bibliotecas de imagenes: permite etiquetar o agrupar grandes colecciones de plantillas por la emocion o reaccion que transmiten, usando los embeddings precalculados.
- Sistemas de recomendacion de contenido humoristico: dado el texto de una publicacion o comentario, recuperar plantillas de reaccion coherentes con el tono del mensaje.
- Asistencia a creadores de contenido: sugerir plantillas de meme adecuadas a partir de una idea escrita, reduciendo el tiempo de busqueda manual en bancos de imagenes.
- Clasificacion zero-shot de imagenes: aprovechando el pipeline declarado, asignar categorias definidas por texto a imagenes sin entrenamiento adicional.
- Recuperacion multimodal en aplicaciones de bajo coste: al poder precalcular los embeddings de imagen, la busqueda en tiempo de ejecucion solo ejecuta el codificador de texto, lo que permite despliegue en CPU con latencias de milisegundos segun el autor.

## Benchmarks y rendimiento

Los resultados publicados por el autor se miden sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los 10 primeros resultados.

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

Comparativa de modelos de partida (mismos datos, misma receta y mismos tests), top 10:

| Modelo de partida | Significado | Imagen | Situacion (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 (version ajustada del autor) | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 (version ajustada del autor) | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (este modelo) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB con pesos FP16 para el modelo completo; en la practica, al precalcular los embeddings de imagen, la busqueda en tiempo de ejecucion solo necesita el codificador de texto, con un consumo muy inferior.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cargar el modelo completo en FP16; el autor indica que el codificador de texto de cada busqueda tarda unos pocos milisegundos incluso en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores con 2 GB o mas de VRAM.
- Opciones de despliegue: la libreria open_clip con carga desde Hugging Face Hub (hf-hub:Vedant3907/Meme-Search-CLIP-ViT-L-14) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo de codificador dual.
- Latencia y throughput: no se publican cifras concretas; el autor afirma que cada busqueda con los embeddings de imagen precalculados tarda unos pocos milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Rendimiento situacional (top 10, 250 retenidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-CLIP-ViT-L-14 (este modelo) | 428M | 77 tokens | 42,2 | MIT | Hugging Face, open_clip |
| Meme-Search-CLIP-ViT-B-16 | 150M | No disponible | 33,2 | No disponible en la informacion | Hugging Face, open_clip |
| Meme-Search-SigLIP2-L-16 | 882M | No disponible | 29,4 | No disponible en la informacion | Hugging Face, open_clip |
| CLIP L/14 (DFN-2B) | No disponible | No disponible | 28,6 | No disponible en la informacion | Hugging Face |
| OpenAI CLIP ViT-L/14 original | 428M | 77 tokens | 12,9 | No disponible en la informacion | Hugging Face |

El modelo de 150M (CLIP B/16 ajustado) es la alternativa ligera para CPU o portatil; el de 882M (SigLIP 2 L/16) obtiene mejor resultado en descripcion literal de la imagen (95,8 frente a 93,5) pero peor en busquedas por situacion. Este modelo es el mejor de la comparativa en significado (39,3) y en situacion (42,2).

## Limitaciones y advertencias

- Sesgo cultural: entrenado con memes de Reddit (MemeCap), conoce mejor la cultura de memes de internet occidental; las plantillas de otras culturas rinden peor.
- Vocabulario tecnico y de machine learning: el autor advierte que frases tecnicas siguen siendo dificiles ("training loss hits flat" puede devolver personas siendo golpeadas).
- Riesgo de alucinacion o falsos positivos: al basarse en la emocion o reaccion de la imagen, una consulta puede devolver plantillas visualmente coherentes pero semanticamente incorrectas para la situacion.
- Idioma: solo ingles; las consultas en castellano no estan soportadas de forma fiable.
- Contexto de texto limitado a 77 tokens, insuficiente para descripciones largas.
- Licencia MIT: permite uso comercial, pero el modelo base OpenAI CLIP tiene sus propios terminos que conviene revisar antes de un despliegue comercial.
- Sin datos publicados de cuantizacion, throughput ni latencia medidos de forma sistematica.
- El modelo no genera texto ni memes completos; en el flujo completo del autor se combina con un modelo de vision-lenguaje para escribir el texto del meme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Demo en Spaces: https://huggingface.co/spaces/Vedant3907/meme-search
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Coleccion Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo ligero CLIP ViT-B/16: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Modelo SigLIP2-L-16: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Modelo base OpenAI CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Perfil del autor: https://huggingface.co/Vedant3907
- Paper de referencia (arXiv 2305.13703): https://arxiv.org/abs/2305.13703
