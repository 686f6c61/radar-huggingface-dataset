# t-tech/T-Decision-1-2B

## Resumen

T-Decision-1 es una familia de modelos de decisión desarrollada por t-tech, diseñada específicamente para tareas de selección de opciones, clasificación, ranking y puntuación con rúbrica en ruso e inglés. A diferencia de los modelos generativos convencionales, el modelo recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada, o una puntuación según una rúbrica. La variante T-Decision-1-2B, basada en Qwen/Qwen3.5-2B mediante fine-tuning, cuenta con 2.721.801.024 parámetros reales y se distribuye en formato safetensors con pesos en bf16.

El modelo incorpora capacidades multimodales (visión) y está orientado a producir salidas estructuradas y tipadas, lo que lo hace adecuado para tareas de enrutamiento, selección de herramientas y calibración de decisiones dentro de pipelines de agentes. Su diseño con atención bidireccional y soporte para SGLang y vLLM sugiere un enfoque de inferencia optimizado para clasificación y reranking más que para generación libre de texto.

La relevancia actual del modelo reside en su especialización: frente a modelos generativos de propósito general, T-Decision-1 propone un formato de entrada/salida unificado compartido por cinco tamaños de modelo, lo que facilita su integración como componente de decisión en sistemas complejos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (fine-tuning), con atención bidireccional |
| Parámetros totales | 2.721.801.024 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (pesos publicados); no se detallan otras cuantizaciones |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye mediante fine-tuning supervisado sobre Qwen/Qwen3.5-2B, un transformer de 2.700 millones de parámetros. La arquitectura incorpora atención bidireccional, lo que resulta coherente con su orientación a tareas de clasificación y decisión, donde el modelo necesita atender a todo el contexto de entrada (pregunta más opciones) antes de emitir una respuesta. La model card menciona etiquetas think, lo que indica que el modelo base conserva capacidades de razonamiento que pueden activarse durante el proceso de decisión.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card describe el modelo como parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, lo que sugiere un pipeline de entrenamiento unificado. La evaluación se realiza mediante el T Decision Index, compuesto por 52 bancos de pruebas en ruso y 54 en inglés, organizados en ocho grupos que cubren conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política.

## Capacidades

- Selección de opciones: dado un contexto y una lista de opciones, el modelo elige la más adecuada.
- Clasificación: asigna categorías a textos, incluyendo clasificación de titulares, sentimiento, emoción y temas sensibles.
- Respuesta sí/no con probabilidad: emite decisiones binarias calibradas con una probabilidad asociada.
- Puntuación con rúbrica: evalúa respuestas según criterios definidos, útil para reranking y evaluación automática.
- Reranking: ordena pares de candidatos según relevancia (evaluado en MIRACL, RuBQ).
- Capacidades multimodales: procesa entradas de imagen y texto para producir salidas tipadas.
- Salidas estructuradas: genera resultados tipados y estructurados, adecuados para integración en sistemas.
- Enrutamiento y selección de herramientas: capacitado para decidir qué herramienta o acción invocar (tool-selection).
- Calibración: orientado a producir probabilidades calibradas en sus decisiones.
- Multilingüe: ruso e inglés.
- Soporte de despliegue en SGLang y vLLM.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo recibe la consulta del usuario y un conjunto de departamentos o colas de soporte, y selecciona la opción más adecuada. Su formato de decisión con salida tipada facilita la integración directa en el backend sin post-procesamiento complejo.
- Selección de herramientas en agentes: dentro de un pipeline de agente, el modelo evalúa el contexto de la conversación y las herramientas disponibles, y decide cuál invocar. La atención bidireccional le permite considerar toda la información del contexto antes de emitir la decisión.
- Reranking en sistemas de recuperación: dado un conjunto de documentos candidatos y una consulta, el modelo puntúa y ordena los resultados. Evaluado en MIRACL y RuBQ, es adecuado para motores de búsqueda en ruso e inglés.
- Moderación de contenido: clasificación de textos como tóxicos, inapropiados o NSFW, con capacidad de emitir probabilidades calibradas para ajustar umbrales según la política de la aplicación.
- Evaluación automática de respuestas: puntuación de respuestas generadas por otros modelos según rúbricas definidas, útil en pipelines de evaluación y control de calidad.
- Análisis de sentimiento y emoción: clasificación de reseñas, tuits y comentarios en ruso e inglés, con soporte para intensidades emocionales (evaluado en BRIGHTER y RuSentiTweet).
- Clasificación de documentos legales y médicos: categorización de textos especializados (LegalBench-RU, RuMedBench) para organización y triaje documental.
- Detección de información personal identificable (PII): clasificación de tokens BIO para identificar datos sensibles en textos, útil en cumplimiento normativo.

## Benchmarks y rendimiento

La model card describe el T Decision Index con 52 bancos de pruebas en ruso y 54 en inglés, pero no se proporcionan los resultados numéricos obtenidos por el modelo en dichos bancos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,5 GB solo para pesos (2.721.801.024 parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda un mínimo de 8 GB de VRAM.
- GPU recomendadas: A100, H100, L40S para despliegue en producción; RTX 4090, RTX 3090 y RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM en bf16; con cuantización a 8 bits o 4 bits podría caber en GPUs de 6 GB.
- Opciones de despliegue: SGLang y vLLM (soportados explícitamente según los tags); llama.cpp y Ollama no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-2B | 2,72 B | No disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| Qwen/Qwen3.5-2B (base) | ~2 B | No disponible | Multilingüe | No disponible | Generación general |
| Modelos de clasificación especializados (p. ej., ruBERT) | ~0,1-0,3 B | ~512 tokens | ru | Varía | Clasificación de texto |

La comparativa con alternativas directas es limitada porque no se dispone de datos de rendimiento numérico del T-Decision-1-2B ni de modelos comparables de decisión con el mismo formato de entrada/salida en la información proporcionada. El modelo base Qwen3.5-2B es la referencia más directa, pero su orientación es generativa general, no especializada en decisión.

## Limitaciones y advertencias

- Idiomas limitados: solo ruso e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación: aunque el modelo está orientado a decisiones, puede producir selecciones incorrectas o probabilidades mal calibradas en dominios fuera de su distribución de entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3.5-2B puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Responsabilidad ética: la model card advierte explícitamente que los usuarios son responsables de cualquier entrenamiento adicional y supervisión necesarios para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Contexto: no se especifica la longitud máxima de contexto, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Formato de salida: el modelo está diseñado para producir salidas tipadas y estructuradas; su uso para generación libre de texto no es su propósito principal y puede dar resultados subóptimos.
- Datos de benchmarks: no se publican resultados numéricos en la información disponible, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- BRIGHTER emotion intensities: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE (DaNetQA, MuSeRC, RCB, RUSSE): https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
- Global PIQA: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
- GOAT: https://github.com/deepvk/goat
- Headline Classification: https://huggingface.co/datasets/ai-forever/headline-classification
- Inappropriateness: https://github.com/s-nlp/inappropriate-sensitive-topics
- INCLUDE Russian: https://huggingface.co/datasets/CohereLabs/include-base-44
- Kinopoisk Sentiment: https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification
- LegalBench-RU: https://huggingface.co/datasets/AlsKozlov/legalbench-ru
- LIBRA: https://github.com/ai-forever/LIBRA
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- Jigsaw Multilingual Toxicity: https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification
- NSFW Russian: https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark
- ParaPhraser: https://huggingface.co/datasets/merionum/ru_paraphraser
- PII token BIO: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- POLLUX instructions: https://huggingface.co/datasets/ai-forever/POLLUX-instructions
- POLLUX: https://github.com/ai-forever/POLLUX
- RuArg-2022: https://github.com/dialogue-evaluation/RuArg
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- ruEthics: https://mera.a-ai.ru/en/text/tasks/4
- ruHateSpeech: https://mera.a-ai.ru/en/text/tasks/10
- RuHealth: https://huggingface.co/datasets/akozlova/RuFacts
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- RuReviews: https://huggingface.co/datasets/ai-forever/ru-reviews-classification
- RuSciBench GRNTI: https://huggingface.co/datasets/ai-forever/ru-scibench-grnti-classification
- RuSciBench OECD: https://huggingface.co/datasets/ai-forever/ru-scibench-oecd-classification
- RusConText: https://huggingface.co/datasets/askatasuna/RusConTextBench
- RuSentiTweet: https://github.com/sismetanin/rusentitweet
- RuSentNE: https://github.com/dialogue-evaluation/RuSentNE-evaluation
- RuSPUTMed: https://huggingface.co/datasets/helling100/sentiment-pragmatic-med-ru
- RuStance: https://github.com/nikitml/rustance
- RuTaR: https://dialogue-conf.org/wp-content/uploads/2025/04/AlibekovAetal.075.pdf
- ruTXTAgroBench: https://huggingface.co/datasets/MERA-evaluation/ruTXTAgroBench
- ruTXTAquaBench: https://huggingface.co/datasets/MERA-evaluation/ruTXTAquaBench
- ruTXTMedQFundamental: https://huggingface.co/datasets/MERA-evaluation/ruTXTMedQFundamental
- Sensitive Topics: https://github.com/s-nlp/
