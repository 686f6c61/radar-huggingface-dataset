# Vedant3907/Meme-Search-CLIP-ViT-B-16

## Resumen

Meme-Search-CLIP-ViT-B-16 es un modelo de recuperación imagen-texto obtenido por ajuste fino de OpenAI CLIP ViT-B/16 sobre plantillas de memes con el texto eliminado y descripciones de situación del tipo "usa este meme cuando...". Lo desarrolla Vedant Rajpurohit dentro del proyecto Meme Search, y su función es resolver un problema concreto: dado un texto libre en inglés que describe una situación cotidiana, devolver las plantillas de meme en blanco que mejor encajan. Frente al CLIP original, que apenas recupera memes por situación, este modelo multiplica por cuatro el top-1 en esa tarea.

Se trata de la variante pequeña de la familia: un codificador dual contrastivo de 150 millones de parámetros, con entrada de imagen de 224x224 píxeles y texto de hasta 77 tokens, distribuido en safetensors FP16 (unos 0,3 GB de repositorio). Su interés ahora es práctico: cabe en un portátil o en un servidor sin GPU y sirve como motor de búsqueda semántica sobre bibliotecas de plantillas de memes, con un rendimiento cercano al modelo principal CLIP ViT-L/14 en búsquedas por significado.

La licencia MIT y su integración nativa con la librería open_clip facilitan su incorporación en aplicaciones propias, demos interactivas o pipelines de generación de memes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual contrastivo (encoder de imagen ViT-B/16 + encoder de texto transformer), estilo CLIP |
| Parametros totales | 150 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de 224x224 píxeles |
| Tipos de cuantizacion | pesos FP16 en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargable con open_clip) |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-base-patch16`, un transformer de visión con parches de 16x16 y un codificador de texto transformer, entrenados originalmente con un objetivo contrastivo imagen-texto. El ajuste fino conserva esa arquitectura de dos torres y se realizó sobre los memes del dataset MemeCap con el texto borrado de cada imagen, junto con frases cortas de situación ("use this meme when...") escritas para cada plantilla. Los datos de situación provienen del dataset `Vedant3907/Meme-Situations`; según la model card, esas frases fueron generadas por un modelo de lenguaje (GPT vía OpenAI Codex) tras observar cada imagen.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo contrastivo de recuperación. La innovación principal es el propio objetivo de entrenamiento: alinear situaciones de la vida real con plantillas de meme en lugar de con descripciones literales de la imagen, lo que desplaza el espacio de embeddings hacia la intención de uso del meme. El modelo se distribuye a través de open_clip con su preprocesado y tokenizador propios.

## Capacidades

- Recuperación texto-a-imagen: dado un texto, ordena un conjunto de imágenes por similitud semántica en el espacio de embeddings.
- Búsqueda por situación: interpreta frases del tipo "when the game crashes right before saving" y las asocia a plantillas de meme adecuadas.
- Recuperación por significado del meme: identifica plantillas a partir de lo que el meme expresa, no solo de lo que muestra.
- Recuperación por descripción visual: obtiene buenos resultados cuando la consulta describe el contenido de la imagen (91,4 de top-10 en el conjunto de test de MemeCap).
- Clasificación de imagen zero-shot: pipeline declarado en Hugging Face (`zero-shot-image-classification`).
- Extracción de embeddings reutilizables: los vectores de las plantillas pueden precalcularse una vez y reutilizarse, de modo que cada búsqueda solo requiere ejecutar el codificador de texto.
- Capacidades multilingües: limitadas al inglés; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión generativa ni audio.

## Casos de uso

- Motor de búsqueda de memes en una aplicación web: el usuario escribe una situación y la aplicación calcula el embedding de texto y lo compara por producto escalar con los embeddings de plantilla precalculados; con 150 millones de parámetros puede ejecutarse en CPU con latencia baja.
- Asistente de creación de memes: integrado en un editor, sugiere la plantilla más adecuada para el chiste o la situación que el usuario está redactando, reduciendo el tiempo de búsqueda manual en una biblioteca grande.
- Moderación y organización de bibliotecas de memes: clasifica y etiqueta plantillas existentes por el tipo de situación que representan, facilitando la curación de catálogos.
- Chatbots y agentes conversacionales: como herramienta de recuperación, permite que un agente responda con un meme relevante a partir del contexto de la conversación, usando el codificador de texto sobre embeddings ya indexados.
- Investigación sobre cultura de internet: permite estudiar qué situaciones se asocian con qué plantillas y analizar la evolución del uso de memes en corpus de Reddit.
- Prototipado en entornos sin GPU: al ser la variante pequeña de la familia, es adecuada para demos en portátil, notebooks o servidores CPU, y como paso previo antes de migrar al modelo CLIP ViT-L/14 si se necesita más precisión.
- Filtrado previo en pipelines de generación: descarta plantillas irrelevantes antes de pasarlas a un modelo generativo o a un reranker más costoso.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre memes no vistos en entrenamiento. "Top 10" indica que el meme correcto aparece entre los diez primeros resultados.

Conjunto de test de MemeCap (559 memes), top-10:

| Tipo de consulta | CLIP B/16 original | Este modelo | CLIP B/16 ajustado de AVB |
|---|---|---|---|
| Significado (lo que dice el meme) | 26,5 | 33,6 | 34,8 |
| Título de Reddit | 15,9 | 17,4 | no disponible |
| Descripción de la imagen | 80,1 | 91,4 | 93,2 |

Búsquedas por situación ("when..."), top-1 / top-5 / top-10:

| Test | CLIP B/16 original | Este modelo |
|---|---|---|
| 559 memes de test (2.475 situaciones) | 1,6 / 5,2 / 7,4 | 6,7 / 17,5 / 24,8 |
| 250 memes retenidos del split de entrenamiento (1.250 situaciones) | 1,8 / 6,5 / 12,4 | 8,2 / 24,2 / 33,2 |
| Mismos 250, con el bonus de coincidencia de frase de la aplicación | 2,0 / 6,0 / 11,9 | 10,7 / 29,4 / 42,2 |

Comparativa de modelos de partida (mismos datos, receta y tests), top-10:

| Modelo de partida | Significado | Imagen | Situación (250 retenidos) |
|---|---|---|---|
| SigLIP 2 B/16-256 | 30,3 | 94,2 | 24,3 |
| OpenAI CLIP B/16 (este modelo) | 33,6 | 91,4 | 33,2 |
| SigLIP 2 L/16-256 | 36,9 | 95,8 | 29,4 |
| CLIP L/14 (DFN-2B) | 27,2 | 91,0 | 28,6 |
| OpenAI CLIP L/14 (modelo principal) | 39,3 | 93,5 | 42,2 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 para los pesos (150 millones de parámetros); con overhead de activaciones, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque el modelo no aprovecha el hardware de gama alta.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: es viable en CPU para inferencia; la model card lo presenta explícitamente como opción para portátil o servidor sin GPU.
- Opciones de despliegue: open_clip (vía `hf-hub:Vedant3907/Meme-Search-CLIP-ViT-B-16`), y en general cualquier runtime que cargue safetensors de CLIP; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput: no se publican cifras. La recomendación de la model card de precalcular los embeddings de las plantillas y ejecutar solo el codificador de texto en cada búsqueda reduce el coste por consulta de forma notable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Situación top-10 (250 retenidos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meme-Search-CLIP-ViT-B-16 (este) | 150 M | 77 tokens, 224x224 | 33,2 | MIT | Hugging Face |
| Meme-Search-CLIP-ViT-L-14 | 428 M | no disponible | 42,2 | no disponible en la información | Hugging Face |
| Meme-Search-SigLIP2-L-16 | 882 M | no disponible | 29,4 | no disponible en la información | Hugging Face |
| OpenAI CLIP ViT-B/16 (base sin ajustar) | 150 M | 77 tokens, 224x224 | 12,4 | MIT (pesos originales) | Hugging Face / open_clip |

El modelo principal de la misma familia (CLIP ViT-L/14) obtiene mejores resultados en búsquedas por situación (42,2 frente a 33,2) a cambio de casi el triple de parámetros. SigLIP 2 L/16 destaca en descripción de imagen (95,8) pero queda por debajo en situación. El CLIP B/16 sin ajustar sirve como referencia de partida y muestra la mejora obtenida con el ajuste fino.

## Limitaciones y advertencias

- Sesgo cultural: entrenado sobre memes de Reddit (MemeCap), conoce mejor la cultura de memes occidental; las plantillas de otras culturas quedan peor representadas.
- Frases técnicas y de machine learning: el modelo rinde peor con jerga técnica; funciona mejor con situaciones cotidianas, de trabajo, escuela, gaming y emociones.
- Ambigüedad inherente: varias plantillas pueden encajar en una misma situación, por lo que las métricas estrictas de "una única respuesta correcta" subestiman la utilidad real de los resultados.
- Origen sintético de los datos: las frases de situación fueron generadas por un modelo de lenguaje tras observar cada imagen, por lo que arrastran el estilo y los sesgos de ese modelo.
- Idioma: solo inglés; las consultas en castellano no están soportadas de forma fiable.
- Alucinación: al ser un modelo de recuperación no genera texto, pero puede devolver plantillas poco relevantes cuando la consulta cae fuera de su distribución (jerga técnica, culturas no occidentales).
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales (MemeCap) y de las imágenes de plantillas que se indexen.
- Madurez: 61 descargas y 1 like en el momento de la consulta; es un modelo de proyecto personal con validación limitada fuera de sus propios conjuntos de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-B-16
- Demo interactiva: https://huggingface.co/spaces/Vedant3907/meme-search
- Modelo principal CLIP ViT-L/14: https://huggingface.co/Vedant3907/Meme-Search-CLIP-ViT-L-14
- Modelo SigLIP2-L-16: https://huggingface.co/Vedant3907/Meme-Search-SigLIP2-L-16
- Dataset de situaciones: https://huggingface.co/datasets/Vedant3907/Meme-Situations
- Dataset MemeCap: https://huggingface.co/datasets/Leonardo6/memecap
- Colección Meme Search: https://huggingface.co/collections/Vedant3907/meme-search
- Modelo base OpenAI CLIP ViT-B/16: https://huggingface.co/openai/clip-vit-base-patch16
- Paper de referencia (arXiv 2305.13703): https://arxiv.org/abs/2305.13703
- Perfil del autor: https://huggingface.co/Vedant3907
