# t-tech/T-Decision-1-9B

## Resumen

T-Decision-1-9B es un modelo de decisión especializado, desarrollado por t-tech, que forma parte de la familia T-Decision-1. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-9B, orientado específicamente a tareas de clasificación, selección de opciones, respuesta sí/no con probabilidad y puntuación de respuestas según rúbricas. El modelo acepta un contexto y una o varias preguntas, y devuelve una decisión estructurada, lo que lo diferencia de los modelos generativos de propósito general.

Con 9.409.813.744 parámetros y una arquitectura derivada de Qwen3.5, el modelo está diseñado para los idiomas ruso e inglés. Su relevancia radica en la estandarización de un formato de entrada/salida común compartido por cinco tamaños de modelo de la misma familia, lo que facilita la integración en pipelines de decisión automatizada, enrutamiento y reranking. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El modelo se publica con pesos en formato safetensors y un tamaño de repositorio de 18.8 GB. Está etiquetado como modelo de decisión, clasificación, reranking y visión, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, fine-tune) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso, inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-9B, según indica la model card con `base_model_relation: finetune`. La arquitectura subyacente es la de Qwen3.5, un transformer de 9.4 mil millones de parámetros. No se proporciona información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO en el proceso de especialización.

La innovación principal del modelo no reside en la arquitectura, sino en la formulación de la tarea: el modelo recibe un contexto y una o varias preguntas, y produce una decisión estructurada (selección de opción, sí/no con probabilidad, o puntuación según rúbrica). La familia T-Decision-1 comparte el mismo formato de entrada y salida en sus cinco tamaños, lo que permite intercambiar modelos según requisitos de latencia o coste sin cambiar el pipeline. La model card menciona capacidades de visión, aunque no se detalla el mecanismo de integración multimodal.

## Capacidades

- Selección de opción entre varias alternativas dado un contexto.
- Respuesta sí/no con probabilidad asociada.
- Puntuación de respuestas según una rúbrica definida.
- Clasificación de texto en dominios diversos (emociones, sentimiento, toxicidad, temas sensibles, PII, etc.).
- Reranking de pares de recuperación (pares juzgados de MIRACL, RuBQ).
- Capacidades de visión (según etiquetas del modelo, sin detalle en la model card).
- Soporte bilingüe ruso-inglés.
- Formato de decisión estructurado y consistente entre tamaños de la familia.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar una consulta entrante en categorías predefinidas (facturación, soporte técnico, reclamación) y derivarla al equipo adecuado, usando el formato de selección de opción.
- Moderación de contenido en plataformas en ruso e inglés: clasificación de toxicidad, discurso de odio y temas sensibles, apoyándose en los bancos de evaluación incluidos (ruHateSpeech, Multilingual Toxicity).
- Reranking en sistemas de recuperación (RAG): dado un conjunto de documentos candidatos y una consulta, el modelo puntúa la relevancia de cada par, mejorando la precisión del pipeline de recuperación.
- Evaluación automática de respuestas generadas: puntuación según rúbrica de salidas de otros modelos, útil en pipelines de control de calidad y evaluación de asistentes.
- Clasificación de reseñas y opiniones: análisis de sentimiento y categorización de reseñas de productos o servicios (RuReviews, Kinopoisk Sentiment) para paneles de analítica.
- Detección de PII en textos: identificación de datos personales en documentos para cumplimiento normativo, usando el formato de clasificación token a token.
- Filtrado de candidatos en búsqueda empresarial: selección de pares pregunta-respuesta o consulta-documento relevantes antes de una etapa generativa costosa.

## Benchmarks y rendimiento

La model card describe el T Decision Index, compuesto por 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, no se proporcionan los resultados numéricos del modelo en dichos bancos en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18.8 GB (coincide con el tamaño del repositorio), por lo que requiere GPU con al menos 24 GB para dejar margen de contexto.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB, ajustado en FP16), RTX A6000 (48 GB).
- En consumer GPU: cabe en RTX 4090 en FP16 con contexto limitado; en cuantización de 8 bits podría caber en GPUs de 16 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM, TGI y llama.cpp son opciones habituales para modelos safetensors de este tamaño; no se confirma compatibilidad explícita en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-9B | 9.4B | no disponible | ru, en | Apache 2.0 | Decisión/clasificación/reranking |
| Qwen3.5-9B (base) | 9.4B | no disponible | multilingüe | no disponible | Generación general |
| Modelos de clasificación tipo BERT ruso (p. ej. RuBERT) | ~0.1-0.3B | 512 tokens | ru | variable | Clasificación de texto |
| Rerankers multilingües (p. ej. BGE-reranker) | ~0.3-0.6B | 512-8192 tokens | multilingüe | MIT/Apache | Reranking |

La comparativa con modelos de clasificación clásicos es favorable en versatilidad (un solo modelo cubre múltiples tareas de decisión), aunque estos modelos pequeños suelen ser más eficientes en latencia para tareas acotadas. No se dispone de datos de rendimiento comparativo directo.

## Limitaciones y advertencias

- La model card advierte explícitamente que los usuarios son responsables de la formación y supervisión adicional necesarias para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Riesgo de alucinación y de decisiones incorrectas en dominios especializados (legal, médico) sin validación humana.
- Cobertura lingüística limitada a ruso e inglés; no se garantiza rendimiento en otros idiomas.
- No se documentan sesgos específicos, pero al derivar de un modelo base multilingüe puede heredar sesgos de este.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con contextos largos.
- No se especifican cuantizaciones oficiales ni recetas de despliegue, lo que puede requerir trabajo adicional de integración.
- El número de descargas (33) y likes (6) es bajo, lo que sugiere poca validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de evaluación CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GOAT benchmark: https://github.com/deepvk/goat
- LIBRA: https://github.com/ai-forever/LIBRA
- POLLUX: https://github.com/ai-forever/POLLUX
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- MIRACL: https://huggingface.co/datasets/miracl/miracl
