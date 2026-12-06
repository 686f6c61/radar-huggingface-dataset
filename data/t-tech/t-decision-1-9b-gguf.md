# t-tech/T-Decision-1-9B-GGUF

## Resumen

T-Decision-1-9B-GGUF es la versión cuantizada en formato GGUF del modelo T-Decision-1-9B, desarrollado por t-tech. No es un modelo generativo al uso, sino un modelo de decisión: recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada o una puntuación sobre una rúbrica. Está diseñado específicamente para tareas de clasificación, reranking, enrutamiento y selección de herramientas en ruso e inglés.

El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y emplea una arquitectura derivada de Qwen3.5 con atención bidireccional, lo que lo aleja de los transformers causales convencionales y lo orienta a la comprensión de contexto completo en lugar de a la generación libre. La familia T-Decision-1 incluye cinco tamaños que comparten el mismo formato de entrada y salida, lo que facilita intercambiarlos según los requisitos de latencia y coste.

Esta versión GGUF está pensada para su despliegue con llama.cpp y herramientas compatibles (Ollama, servidores GGUF), con cuantizaciones generadas mediante imatrix. Su relevancia actual radica en cubrir el hueco de modelos pequeños, bilingües ruso/inglés y con salida estructurada tipada, orientados a pipelines de decisión en producción más que a asistentes conversacionales generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional, derivada de Qwen3.5, orientada a decisión y salida estructurada |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no especificados) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 34,6 GB); el modelo base original en safetensors |

## Arquitectura y entrenamiento

T-Decision-1 se construye sobre una arquitectura tipo Qwen3.5 con atención bidireccional, un cambio relevante respecto a los transformers causales: el modelo puede atender a todo el contexto de forma simétrica, lo que encaja con tareas de clasificación, comparación y puntuación donde la posición de los tokens no determina la generación. El modelo está especializado en producir salidas tipadas (opción seleccionada, probabilidad sí/no, puntuación de rúbrica) en lugar de texto libre.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona explícitamente calibración y salida estructurada como capacidades centrales, y la evaluación se organiza en el llamado T Decision Index, con 52 bancos de pruebas en ruso y 54 en inglés, agrupados en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. Las cuantizaciones GGUF se generaron con imatrix, técnica que optimiza la cuantización usando información de importancia de pesos.

## Capacidades

- Clasificación y decisión: selecciona una opción entre varias alternativas dado un contexto, con salida tipada.
- Respuesta sí/no con probabilidad: devuelve una decisión binaria acompañada de una probabilidad calibrada.
- Puntuación por rúbrica: evalúa una respuesta o texto según criterios definidos y asigna una puntuación.
- Reranking y recuperación: ordena candidatos por relevancia en tareas de búsqueda y recuperación de información.
- Enrutamiento y selección de herramientas: decide qué herramienta, ruta o acción corresponde a una consulta (tool-selection, routing).
- Capacidades multimodales: la etiqueta vision y el tag image-text-to-typed-output indican entrada conjunta de imagen y texto con salida tipada.
- Salida estructurada: diseñado para producir resultados en formato estructurado y tipado, no texto libre.
- Multilingüe limitado: ruso e inglés como idiomas soportados.
- Clasificación de seguridad y política: cubre tareas de toxicidad, temas sensibles, PII y NSFW dentro de su índice de evaluación.

## Casos de uso

- Enrutamiento de consultas en asistentes: dado un mensaje de usuario, el modelo decide a qué módulo, agente o herramienta derivarlo, usando su capacidad de routing y tool-selection con salida tipada.
- Reranking en motores de búsqueda: recibe un conjunto de documentos candidatos y los reordena por relevancia; su atención bidireccional y su entrenamiento en tareas de retrieval lo hacen adecuado para esta función.
- Moderación de contenido en ruso e inglés: clasifica textos en categorías de toxicidad, temas sensibles o NSFW, con probabilidad asociada que permite fijar umbrales de decisión.
- Clasificación de sentimiento y postura: analiza reseñas, tuits o comentarios y devuelve la categoría de sentimiento o la postura detectada, útil en monitorización de reputación y análisis de opinión.
- Evaluación automática de respuestas de otros modelos: puntúa respuestas según rúbricas definidas, lo que permite construir pipelines de evaluación y control de calidad sin un LLM generativo grande.
- Extracción de entidades y PII: identifica y clasifica información personal en textos, apoyándose en las tareas de PII y BIO incluidas en su índice de evaluación.
- Soporte a decisiones médicas o legales asistidas: clasifica consultas y documentos en dominios especializados (RuMedBench, LegalBench-RU) para derivar al especialista o ruta adecuada.
- Filtrado multimodal: con entrada de imagen y texto, clasifica contenido visual-textual en categorías tipadas, por ejemplo para moderación de publicaciones.

## Benchmarks y rendimiento

La model card describe la existencia del T Decision Index, con 52 bancos de prueba en ruso y 54 en inglés sobre una escala de 0 a 100, pero no se han publicado en la información disponible los resultados numéricos del modelo en dichos bancos ni comparaciones directas con otros modelos. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9B parámetros, una cuantización Q4 ronda los 5-6 GB, Q5 en torno a 6,5-7 GB y Q8 aproximadamente 9-10 GB; los valores exactos dependen del nivel de cuantización elegido del repo GGUF (34,6 GB en total para todas las variantes).
- GPU recomendadas: para Q8, GPU con 12-16 GB (RTX 4080, RTX 4090, A10); para Q4/Q5, GPU consumer con 8 GB pueden ser suficientes (RTX 3060 Ti, RTX 4060 Ti).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más según la cuantización.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; los tags indican endpoints_compatible y soporte en llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-9B | 8,95B | No disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking, salida tipada |
| Qwen3.5 (base) | Varía por tamaño | No disponible | Multilingüe | Según variante | Generación general, base del modelo |
| Modelos de clasificación tipo BERT multilingüe | 0,1-0,6B | 512 tokens típicamente | Multilingüe | Varía | Clasificación clásica, sin razonamiento |
| Rerankers especializados (p. ej. familia bge-reranker) | 0,3-2B | 512-8K tokens | Multilingüe | Varía | Reranking puro |

La comparación directa con alternativas de la misma categoría (modelos de decisión con salida tipada y atención bidireccional) no está disponible en la información proporcionada. Frente a clasificadores BERT, T-Decision-1 ofrece mayor tamaño y presumiblemente mayor capacidad de razonamiento, a costa de más recursos; frente a LLM generativos, su ventaja es la salida estructurada y calibrada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos rusos e ingleses, puede reflejar sesgos culturales y lingüísticos de esas fuentes.
- Riesgo de alucinación: aunque el modelo está orientado a decisiones y salidas tipadas, no se detalla su comportamiento ante entradas ambiguas o fuera de distribución; la calibración de probabilidades debe validarse en el dominio de despliegue.
- Limitaciones de idioma: solo ruso e inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto: no especificada, lo que impide planificar escenarios de contexto largo sin pruebas previas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que la responsabilidad sobre formación adicional, supervisión y cumplimiento ético recae enteramente en quien despliega el modelo.
- Caveat para producción: es un modelo de decisión, no un asistente conversacional; usarlo para generación libre de texto no es su propósito y puede dar resultados deficientes. Las cuantizaciones GGUF pueden degradar ligeramente la calibración respecto al modelo original en safetensors.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-9B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-9B
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- LIBRA: https://github.com/ai-forever/LIBRA
- GOAT: https://github.com/deepvk/goat
