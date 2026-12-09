# Vedant3907/Meme-Search-CLIP-ViT-B-16

## Resumen

Meme-Search-CLIP-ViT-B-16 es un modelo de recuperación imagen-texto desarrollado por Vedant Rajpurohit, consistente en un ajuste fino del codificador dual CLIP ViT-B/16 de OpenAI. Su propósito es resolver un problema concreto: dada una situación descrita en inglés coloquial ("when the game crashes right before saving"), devolver la plantilla de meme en blanco que mejor encaja. El modelo se entrenó sobre los memes de MemeCap con el texto de cada imagen eliminado, complementados con frases de uso ("use this meme when ...") generadas por un modelo de lenguaje para cada plantilla.

Se trata de la variante pequeña del proyecto Meme Search: con 150 millones de parámetros, es aproximadamente tres veces más pequeña que el modelo principal CLIP ViT-L/14 del mismo autor, lo que la hace apta para portátil o servidor con CPU. Aun así, casi iguala al modelo de referencia AVB en búsquedas por significado sobre MemeCap (33,6 frente a 34,8 en top-10) y supera ampliamente a CLIP sin ajustar en búsquedas por situación. La relevancia actual reside en que demuestra que un ajuste fino ligero y específico sobre un codificador CLIP pequeño puede mejorar de forma sustancial la recuperación semántica en un dominio tan particular como la cultura de memes.

El modelo se publica bajo licencia MIT con pesos en safetensors FP16 (0,3 GB de repositorio) y se carga mediante la librería open_clip. Su entrada admite imágenes de 224 x 224 y textos de hasta 77 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual contrastivo (image encoder + text encoder), basado en CLIP ViT-B/16 |
| Parametros totales | 150M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen 224 x 224 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), cargable con open_clip |
| Modelo base | openai/clip-vit-base-patch16 (finetune) |
| Pipeline | zero-shot-image-classification |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es la de CLIP ViT-B/16: un transformer de visión con parches de 16 x 16 y un transformer de texto, ambos proyectados a un espacio latente común mediante entrenamiento contrastivo. El ajuste fino parte de los pesos de OpenAI cargados a través de open_clip y mantiene el esquema de similitud coseno entre embeddings normalizados de imagen y de texto. La imagen se procesa a 224 x 224 y el texto se trunca a 77 tokens.

El entrenamiento se realizó sobre los memes del dataset MemeCap con el texto incrustado en cada imagen eliminado, junto con frases de situación del tipo "use this meme when ..." escritas para cada plantilla. Estas frases fueron generadas por un modelo de lenguaje (GPT a través de OpenAI Codex) tras observar cada imagen, por lo que arrastran el estilo y los sesgos de ese generador. El autor indica que todos los modelos de la familia comparten datos, receta de entrenamiento y pruebas, lo que permite comparaciones controladas entre arquitecturas de partida (CLIP B/16, CLIP L/14, SigLIP 2 B/16 y L/16).

La innovación principal no es arquitectónica sino de dominio: separar el texto de la imagen del meme y entrenar la asociación entre plantilla visual y situación de uso, en lugar de entre imagen y pie de foto. El flujo de uso recomendado precalcula los embeddings de las plantillas una sola vez y, en cada búsqueda, solo ejecuta el codificador de texto, lo que reduce el coste por consulta.

## Capacidades

- Recuperación texto-a-imagen: dada una frase de situación, devuelve las plantillas de meme ordenadas por similitud.
- Recuperación imagen-a-texto y clasificación zero-shot de imágenes, heredadas de la pipeline CLIP.
- Comprensión de situaciones cotidianas en inglés: trabajo, escuela, videojuegos y emociones.
- Descripción de la imagen en sí ("a cat in sunglasses"), aunque el autor recomienda para esa tarea la variante SigLIP 2 L/16.
- Búsqueda por significado del meme (qué dice o representa), con rendimiento cercano al modelo AVB de referencia.
- Búsqueda por título de Reddit, con mejora moderada frente a CLIP sin ajustar.
- Embeddings reutilizables: los vectores de las plantillas pueden almacenarse y consultarse con el codificador de texto únicamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking; es un codificador dual, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Buscador de memes para aplicación de chat: el usuario escribe una situación y la app devuelve la plantilla adecuada; los embeddings de las plantillas se precalculan y cada consulta solo requiere el codificador de texto, con latencia baja en CPU.
- Sugerencia automática de reacciones en foros o comunidades: al detectar el tono de un mensaje, el sistema consulta el modelo con una frase de situación y propone una plantilla de respuesta.
- Herramienta de creación de contenido para redes: un redactor describe la situación que quiere ilustrar y obtiene candidatos de plantilla para montar el meme con su propio texto.
- Moderación y organización de bibliotecas de memes: clasificación zero-shot de imágenes existentes por temática o situación de uso, útil para etiquetar y deduplicar colecciones.
- Prototipado en portátil o servidor sin GPU: al ser la variante pequeña (150M parámetros, 0,3 GB), permite iterar en local antes de pasar al modelo principal CLIP ViT-L/14.
- Enseñanza e investigación sobre recuperación multimodal: sirve como caso de estudio de ajuste fino de CLIP en un dominio estrecho, con comparativas publicadas frente a SigLIP 2 y CLIP de mayor tamaño bajo la misma receta.
- Filtro previo en un pipeline de búsqueda más amplio: usar esta variante para un primer cribado rápido de candidatos y reordenar después con el modelo L/14.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los diez primeros resultados.

Conjunto de test MemeCap (559 memes), top-10:

| Tipo de consulta | CLIP B/16 sin ajustar | Este modelo | CLIP B/16 ajustado de AVB |
|---|---|---|---|
| Significado (qué dice el meme) | 26,5 | 33,6 | 34,8 |
| Título de Reddit | 15,9 | 17,4 | no disponible |
| Descripción de la imagen | 80,1 | 91,4 | 93,2 |

Búsquedas por situación ("when ..."), top-1 / top-5 / top-10:

| Prueba | CLIP B/16 sin ajustar | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 1,6 / 5,2 / 7,4 | 6,7 / 17,5 / 24,8 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 1,8 / 6,5 / 12,4 | 8,2 / 24,2 / 33,2 |
| Los mismos 250, con el bonus de coincidencia de frase de la app | 2,0 / 6,0 / 11,9 | 10,7 / 29,4 / 42,2 |

Comparativa de todos los modelos de partida (mismos datos, receta y pruebas), top-10:

| Modelo de partida | Significado | Imagen | Situación (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 (este modelo) | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (modelo principal) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 para los pesos (150M parámetros); con activaciones y preprocesado, un entorno de 2-4 GB es suficiente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque no necesita hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU.
- Despliegue: open_clip en PyTorch es la vía oficial; también puede exportarse a ONNX o TorchScript para servir en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma explícita. El autor destaca que es apto para portátil y servidor con CPU, y que precalculando los embeddings de las plantillas cada búsqueda solo ejecuta el codificador de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Significado (top-10) | Situación (top-10, 250 retenidos) | Licencia |
|---|---|---|---|---|---|
| Meme-Search-CLIP-ViT-B-16 (este) | 150M | 77 tokens | 33,6 | 33,2 | MIT |
| Meme-Search-CLIP-ViT-L-14 | 428M | 77 tokens | 39,3 | 42,2 | MIT |
| Meme-Search-SigLIP2-L-16 | 882M | no disponible | 36,9 | 29,4 | MIT |
| CLIP ViT-B/16 de OpenAI (sin ajustar) | 150M | 77 tokens | 26,5 | 12,4 | MIT |

Este modelo ocupa el punto de equilibrio entre tamaño y rendimiento de la familia: es el más pequeño, el más rápido en CPU y el mejor en búsquedas por situación entre las variantes pequeñas y medianas, solo superado por el modelo principal L/14, que triplica su tamaño. Frente a CLIP B/16 sin ajustar, la mejora en situación es de más del doble en top-10.

## Limitaciones y advertencias

- Sesgo cultural: entrenado sobre memes de Reddit (MemeCap), conoce mejor la cultura de internet occidental; las plantillas de otras culturas rinden peor.
- Dificultad con frases técnicas o de machine learning; funciona mejor con situaciones cotidianas, laborales, escolares, de videojuegos y emocionales.
- Ambigüedad inherente: varias plantillas pueden encajar en una misma situación, por lo que las métricas de "una única respuesta correcta" subestiman la utilidad real.
- Las frases de situación fueron generadas por un modelo de lenguaje, con el estilo y los puntos ciegos de ese generador.
- Solo inglés: las consultas en otros idiomas no están soportadas de forma fiable.
- Ventana de texto de 77 tokens, insuficiente para descripciones largas.
- Riesgo de recuperaciones irrelevantes en dominios fuera de distribución; conviene validar con datos propios antes de producción.
- Licencia MIT: permite uso comercial, pero se recomienda citar o enlazar al autor.
- No es un modelo generativo: no produce texto ni imágenes, solo embeddings y puntuaciones de similitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Modelo principal CLIP ViT-L/14: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Variante SigLIP 2 L/16: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Colección Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo base OpenAI CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- Perfil del autor: https://huggingface.co/Vedant3907
- Paper de referencia citado (arXiv 2305.13703): https://arxiv.org/abs/2305.13703
