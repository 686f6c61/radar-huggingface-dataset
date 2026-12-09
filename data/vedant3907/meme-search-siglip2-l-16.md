# Vedant3907/Meme-Search-SigLIP2-L-16

## Resumen

Meme-Search-SigLIP2-L-16 es un modelo de recuperación imagen-texto (dual encoder) afinado a partir de Google SigLIP 2 L/16 a 256 píxeles, desarrollado por Vedant Rajpurohit. Su propósito es la búsqueda semántica de plantillas de memes: el usuario describe en inglés lo que busca y el modelo devuelve la plantilla de meme que mejor encaja, comparando el embedding del texto con los embeddings de las imágenes. Resuelve el problema de encontrar la plantilla adecuada dentro de un catálogo cuando el usuario no conoce el nombre del meme.

Se trata de un par de codificadores (imagen y texto) con entrenamiento contrastivo sigmoide (SigLIP), de 882 millones de parámetros, pesos en FP16 y formato safetensors, empaquetado para la librería `open_clip`. Admite imágenes de 256×256 y textos de hasta 64 tokens. Es relevante dentro de un proyecto comparativo de modelos de búsqueda de memes: este es el mejor de la familia describiendo la imagen en sí ("un gato con gafas de sol"), mientras que el modelo principal del proyecto (CLIP ViT-L/14) es superior para búsquedas por situación ("cuando...").

El modelo se distribuye con licencia Apache 2.0 y está entrenado únicamente en inglés sobre memes de Reddit. Su utilidad práctica es la construcción de motores de búsqueda de plantillas de memes, sistemas de recomendación de imágenes y clasificación zero-shot de imágenes por descripción visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual encoder (codificador de imagen + codificador de texto), SigLIP 2 (contrastivo sigmoide) |
| Parámetros totales | 882M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; imagen de entrada 256×256 píxeles |
| Tipos de cuantización | no disponible (pesos publicados en FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo es un dual encoder basado en SigLIP 2: un codificador de imagen ViT-L/16 que procesa imágenes de 256×256 píxeles y un codificador de texto que procesa hasta 64 tokens, ambos proyectados a un espacio común mediante un objetivo contrastivo sigmoide (en lugar del softmax de CLIP). Se parte de los pesos de `timm/ViT-L-16-SigLIP2-256` (Google SigLIP 2) cargados a través de `open_clip`, y se afina sobre el conjunto MemeCap con el texto borrado de cada imagen, más frases cortas del tipo "usa este meme cuando..." escritas para cada plantilla. Las situaciones de entrenamiento se generaron con un modelo de lenguaje (GPT vía OpenAI Codex) tras observar cada imagen, y se publican en el dataset `Vedant3907/Meme-Situations`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables a un modelo de recuperación). La innovación principal es el uso de SigLIP 2 como base y el borrado del texto de las plantillas para forzar al modelo a representar el contenido visual, no el texto incrustado en el meme.

## Capacidades

- Recuperación texto-imagen (text-to-image retrieval): dada una descripción en inglés, devuelve las plantillas de meme más afines.
- Recuperación imagen-texto y clasificación zero-shot de imágenes (pipeline `zero-shot-image-classification`).
- Descripción visual precisa: 95,8% de acierto en top-10 sobre descripciones de imagen en el test de MemeCap.
- Búsqueda por significado del meme (lo que dice el meme): 36,9% en top-10.
- Búsqueda por situación ("when..."): 23,7% en top-10 sobre el test de 559 memes; 29,4% sobre 250 memes retenidos del split de entrenamiento.
- Codificación eficiente por lotes: los embeddings de imagen pueden precalcularse y guardarse, de modo que cada búsqueda solo requiere el codificador de texto.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking; es un modelo de representación, no generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Motor de búsqueda de plantillas de memes: se precalculan los embeddings de un catálogo de plantillas y se consulta con descripciones en inglés; es el caso de uso central y para el que el modelo está optimizado.
- Descripción visual de imágenes en catálogos: usar el modelo para etiquetar o clasificar imágenes por su contenido visual ("hombre con traje señalando una pantalla"), aprovechando su 95,8% en top-10 sobre descripciones de imagen.
- Clasificación zero-shot de imágenes: asignar categorías a imágenes sin entrenamiento específico, comparando el embedding de la imagen con descripciones textuales de cada clase.
- Recomendación de memes en aplicaciones de chat: dado el contexto de una conversación, generar una descripción de situación y recuperar plantillas candidatas para sugerir al usuario.
- Moderación y organización de bibliotecas de imágenes: agrupar o filtrar imágenes por descripción visual en lugar de por metadatos.
- Investigación en recuperación multimodal: servir como baseline afinado de SigLIP 2 para experimentos de fine-tuning contrastivo sobre dominios específicos (memes, imágenes con texto).
- Sistemas de búsqueda interna en equipos de marketing o contenido: localizar plantillas por descripción cuando el equipo no recuerda el nombre del meme.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre memes no vistos en entrenamiento. "Top 10" = el meme correcto está entre los 10 primeros resultados.

MemeCap test set (559 memes), top-10:

| Tipo de consulta | SigLIP 2 L sin afinar | Este modelo | CLIP B/16 afinado (AVB) |
|---|---|---|---|
| Significado (lo que dice el meme) | 27,7 | 36,9 | 34,8 |
| Título de Reddit | 14,5 | 15,2 | – |
| Descripción de imagen | 90,0 | 95,8 | 93,2 |

Búsquedas por situación ("when..."), top-1 / top-5 / top-10:

| Test | SigLIP 2 L sin afinar | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 0,8 / 3,3 / 6,1 | 5,6 / 16,6 / 23,7 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 1,5 / 5,4 / 8,6 | 7,9 / 19,3 / 29,4 |
| Los mismos 250, con bonus de coincidencia de frase de la app | 1,6 / 5,6 / 9,0 | 10,6 / 26,8 / 37,1 |

Comparativa de modelos de partida (mismos datos, receta y tests; top-10):

| Modelo de partida | Significado | Imagen | Situación (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 (este modelo) | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (modelo principal) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 1,8 GB en FP16 (882M parámetros); en la práctica, con activaciones y lotes pequeños, cabe en torno a 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para indexar catálogos grandes conviene una GPU con buena capacidad de lote.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volúmenes pequeños, aunque con mayor latencia.
- Opciones de despliegue: `open_clip` (librería oficial del modelo), PyTorch con `transformers`/`timm` para el codificador de imagen, y exportación a ONNX para servir en producción. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de embeddings de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda precalcular los embeddings de imagen una sola vez y guardarlos, de modo que cada búsqueda solo ejecute el codificador de texto, lo que reduce drásticamente el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Mejor para | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-SigLIP2-L-16 | 882M | 64 tokens, 256×256 | Descripción de imagen (95,8 top-10) | Apache 2.0 | Hugging Face |
| Meme-Search-CLIP-ViT-L-14 | 428M | no disponible | Búsquedas por situación (42,2 top-10) | no disponible | Hugging Face |
| Meme-Search-CLIP-ViT-B-16 | 150M | no disponible | Rápido y ligero en CPU | no disponible | Hugging Face |
| SigLIP 2 L/16-256 (base) | ~882M | 64 tokens, 256×256 | Base sin afinar; peor en todas las métricas de memes | Apache 2.0 (según modelo base) | Hugging Face / timm |

Dentro de la familia Meme-Search, este modelo es el más grande y el mejor en descripción visual, pero el CLIP ViT-L/14 es superior en búsquedas por situación (42,2 frente a 29,4 en top-10 sobre los 250 memes retenidos). La elección depende del tipo de consulta predominante.

## Limitaciones y advertencias

- Sesgo cultural: entrenado sobre memes de Reddit (MemeCap), conoce mejor la cultura de memes occidental; las plantillas de otras culturas rinden peor.
- Dificultad con lenguaje técnico y de machine learning: las frases cotidianas, de trabajo, escuela, gaming y emociones funcionan mejor que las consultas técnicas.
- Ambigüedad inherente: muchos memes pueden encajar en una misma situación, por lo que las métricas estrictas de "una única respuesta correcta" subestiman la utilidad real de los resultados.
- Las frases de situación se generaron con un modelo de lenguaje (GPT vía OpenAI Codex) tras observar cada imagen, lo que puede introducir sesgos o descripciones poco naturales.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otras lenguas.
- Contexto de texto corto (64 tokens) y resolución de imagen limitada (256×256), lo que puede perder detalles en memes con texto pequeño.
- Riesgo de alucinación: al ser un modelo de recuperación, no genera texto, pero puede devolver plantillas irrelevantes con puntuaciones altas cuando la consulta queda fuera de su dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias del modelo base (SigLIP 2) y de los datasets de entrenamiento antes de explotarlo en producción.
- El modelo se publicó con 0 descargas y 1 like en el momento de la consulta; su validación por la comunidad es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Modelo principal (CLIP ViT-L/14): https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Modelo ligero (CLIP ViT-B/16): https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Colección del proyecto: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo base: https://huggingface.co/timm/ViT-L-16-SigLIP2-256
- Perfil del autor: https://huggingface.co/Vedant3907
- Paper de referencia (arXiv 2305.13703): https://arxiv.org/abs/2305.13703
