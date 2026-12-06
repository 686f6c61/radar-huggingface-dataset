# sulabhkatiyar/egjev-v0.1

## Resumen

egjev-v0.1 (EmbeddingGemma Multimodal JEV — Indic) es un modelo de decisión tipada desarrollado por sulabhkatiyar, derivado mediante fine-tuning de google/embeddinggemma-2. No es un modelo generativo: recibe un estado de entrada (texto, JSON, imagen o clip de audio) junto con una lista de preguntas tipadas (sí/no, elección múltiple o puntuación ordenada) y devuelve, en una sola pasada forward, una probabilidad para cada opción. Resuelve el problema de la clasificación zero-shot unificada sin cabezas específicas por tarea.

Con aproximadamente 746 millones de parámetros en fp32 (3,0 GB), comparte el cuerpo de texto y las torres de visión y audio del modelo base, sobre las que se han ajustado el tronco textual y las cabezas de decisión. Su contexto es de hasta 2.048 tokens por secuencia, admite una imagen por estado (hasta 280 tokens de imagen) y un clip de voz de hasta 11,2 s a 16 kHz mono.

Su relevancia actual reside en la cobertura lingüística: cubre inglés y lenguas de la India, con preguntas de imagen en 11 idiomas índicos y reconocimiento de voz en 22. La licencia propia egjev-mixed-research y su pipeline de zero-shot-classification lo sitúan como alternativa compacta a pipelines de clasificación multi-modelo en despliegues multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/embeddinggemma-2 (tronco de texto, torre de visión y torre de audio) con cabezas de decisión tipadas |
| Parametros totales | 746.148.667 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por secuencia; las preguntas que no caben se reparten en pasadas adicionales automaticamente |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | Texto: ingles y lenguas indicas (hi, bn, ta, te, mr, gu, kn, ml, pa, or, as, ur, ne, sa, brx, doi, ks, kok, mai, mni, sat, sd). Imagen: preguntas en ingles y 11 lenguas indicas (as, bn, gu, hi, kn, ml, mr, or, pa, ta, te). Audio: 22 lenguas indicas |
| Licencia | egjev-mixed-research (license: other) |
| Formato de pesos | safetensors; el codigo de inferencia y los requisitos se distribuyen en el repositorio (carpeta code/) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2, un encoder multimodal con torres separadas para texto, imagen y audio. Sobre esa base se ajustan el cuerpo textual y las cabezas de decisión que producen, para cada pregunta, una distribución de probabilidad sobre las opciones o niveles proporcionados en tiempo de petición. La salida es siempre probabilística y ordenada según las opciones dadas; el modelo no genera texto libre. Las imágenes se procesan con la torre visual del base (hasta 280 tokens de imagen) y el audio con la torre de voz (16 kHz mono float32, hasta 11,2 s).

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Sí especifica que se distinguen tres tipos de pregunta: sí/no (noul), elección (choice) y puntuación (score), con opciones definidas en la petición, lo que elimina la necesidad de cabezas específicas por tarea. El ejemplo de la model card emplea una pregunta de A-OKVQA traducida automáticamente al telugu sobre una imagen de COCO, lo que sugiere uso de datos de VQA traducidos para el ajuste multilingüe, aunque no se confirma en el texto.

## Capacidades

- Clasificación zero-shot tipada: sí/no, elección múltiple y puntuación ordenada con probabilidad por nivel y nivel esperado.
- Procesamiento de estado multimodal: texto plano, JSON, una imagen PIL o un clip de audio por petición.
- Múltiples preguntas por estado en una sola pasada forward, con reparto automático en pasadas adicionales si no caben en contexto.
- Enrutamiento de tickets, detección de intención, moderación, detección de PII y de inyección de prompts, relevancia, análisis de sentimiento y NLI.
- Respuesta visual a preguntas (VQA) en inglés y 11 lenguas indicas.
- Identificación de tema y de idioma en voz para 22 lenguas indicas.
- Soporte multilingüe de preguntas y opciones en inglés o en la lengua de la entrada.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket como estado y una pregunta choice con las categorías (facturación, envío, otros); el modelo devuelve la probabilidad por categoría y permite umbralizar la asignación automática.
- Moderación de contenido: pregunta noul del tipo "¿es este mensaje abusivo?" sobre texto o audio, con la probabilidad de "sí" como señal para revisión humana.
- Detección de PII e inyección de prompts: preguntas noul sobre el estado textual antes de pasarlo a un LLM generativo, aprovechando la ventana de 2.048 tokens para cubrir el prompt completo.
- Triaje de urgencia en atención al cliente: pregunta score con niveles bajo/medio/alto sobre el texto del ticket, usando el nivel esperado para priorizar la cola.
- VQA accesible en lenguas indicas: pregunta choice en tamil, telugu o hindi sobre una imagen (por ejemplo, identificación de objetos o acciones) sin necesidad de un modelo generativo multilingüe.
- Identificación de idioma y tema en grabaciones cortas: clip de hasta 11,2 s en cualquiera de las 22 lenguas índicas soportadas, con pregunta choice sobre el tema o el idioma.
- Análisis de sentimiento y NLI en pipelines de datos: clasificación por lotes de reseñas o pares premisa/hipótesis en inglés y lenguas índicas con una única pasada por pregunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan 3,0 GB; con activaciones y procesadores multimodales se recomienda al menos 6-8 GB de VRAM para inferencia en fp32.
- El autor indica que la carga por defecto en fp32 es "T4-safe", por lo que cabe en una NVIDIA T4 (16 GB).
- GPU recomendadas: T4, L4, A10, RTX 3090/4090 (24 GB) y superiores; A100/H100 no son necesarias por tamaño.
- Cabe en GPU de consumo con 8 GB o más en fp32; no se documentan pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio.
- Despliegue: código de inferencia propio en la carpeta `code/` del repositorio, con `transformers==5.20.2` y `torch>=2.10`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Enfoque |
|---|---|---|---|---|---|
| egjev-v0.1 | 746 M | 2.048 tokens | texto, imagen, audio | egjev-mixed-research | clasificación zero-shot tipada |
| google/embeddinggemma-2 (base) | no disponible en la informacion | no disponible | texto, imagen, audio | no disponible en la informacion | embeddings multimodales |
| CLIP (variantes) | 150-430 M tipicamente | 77 tokens de texto | texto, imagen | MIT (variantes OpenAI) | alineamiento imagen-texto |
| Whisper (variantes small) | ~244 M | 30 s de audio | audio | MIT | transcripcion y clasificacion de audio |

La comparación con embeddinggemma-2 es la más directa: egjev-v0.1 reutiliza sus torres y añade cabezas de decisión ajustadas, por lo que sustituye la similitud de embeddings por probabilidades calibradas sobre opciones explícitas. Frente a CLIP o Whisper, la diferencia clave es la unificación de tareas de clasificación en un solo modelo con opciones definidas en tiempo de petición.

## Limitaciones y advertencias

- No genera texto: no sirve para tareas de generación, resumen, traducción libre ni razonamiento multi-paso.
- Contexto limitado a 2.048 tokens por secuencia; estados largos requieren partición manual o confiar en el reparto automático de preguntas.
- Una sola imagen y un solo clip de audio por estado; no admite múltiples imágenes ni audio largo.
- Cobertura de imagen limitada a 11 lenguas indicas para las preguntas; el texto cubre un conjunto más amplio pero no se documenta fuera del inglés y las lenguas índicas.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios alejados del entrenamiento; no se publican métricas de calibración.
- Sesgos no documentados en la model card; al derivar de embeddinggemma-2 y de datos traducidos automáticamente (A-OKVQA al telugu), pueden propagarse sesgos de traducción y de dominio.
- Licencia egjev-mixed-research: es una licencia propia no estándar; es necesario revisar sus términos antes de uso comercial, ya que las condiciones de embeddinggemma-2 subyacente también pueden aplicar.
- Requiere instalar dependencias específicas (`transformers==5.20.2`, `torch>=2.10`) y ejecutar código propio del repositorio, lo que complica su integración en stacks estándar.
- No hay soporte documentado de cuantización ni de servidores de inferencia de alto rendimiento, lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/egjev-v0.1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio de código referenciado en la model card: https://huggingface.co/sulabhkatiyar/embedding-gemma-multimodal-jev-indic
- A-OKVQA (dataset de ejemplo): https://allenai.org/project/a-okvqa/home
- Imagen de ejemplo (Flickr, CC BY 2.0): https://www.flickr.com/photo.gne?id=2185708967
- Licencia Creative Commons BY 2.0: https://creativecommons.org/licenses/by/2.0/
