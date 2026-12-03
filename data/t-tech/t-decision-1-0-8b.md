# t-tech/T-Decision-1-0.8B

## Resumen

T-Decision-1-0.8B es un modelo de decisión especializado, desarrollado por t-tech, obtenido mediante fine-tuning supervisado del modelo base Qwen/Qwen3.5-0.8B. Su propósito no es la generación libre de texto, sino la selección de opciones, la respuesta binaria sí/no con probabilidad asociada y la puntuación de respuestas según una rúbrica, todo ello a partir de un contexto y una o varias preguntas. Forma parte de la familia T-Decision-1, que comparte el mismo formato de entrada y salida en cinco tamaños distintos, lo que facilita sustituir unos modelos por otros según los requisitos de latencia o precisión.

El modelo está orientado a cargas de trabajo de clasificación, enrutamiento, reranking y evaluación, con soporte declarado para ruso e inglés. Con 1.107.265.600 parámetros reales en safetensors (algo más de los 0.8B que sugiere el nombre comercial) y un repositorio de 2,7 GB, se posiciona como una opción ligera para desplegar decisiones automatizadas en pipelines de producción sin depender de modelos generativos de gran tamaño.

Su relevancia actual radica en la creciente demanda de modelos pequeños y especializados que actúen como componentes de decisión dentro de sistemas más amplios: filtros de seguridad, evaluadores automáticos, clasificadores de intención o rerankers. La licencia Apache 2.0 y el formato safetensors estándar facilitan su integración tanto en investigación como en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-0.8B) |
| Parámetros totales | 1.107.265.600 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tuning del modelo base Qwen/Qwen3.5-0.8B, por lo que hereda la arquitectura transformer de dicho modelo. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; únicamente se declara la relación de fine-tuning respecto al modelo base y la orientación a tareas de decisión.

La innovación principal no reside en la arquitectura, sino en la formulación de la tarea: el modelo recibe un contexto y una o más preguntas, y produce una decisión estructurada (selección de opción, probabilidad sí/no o puntuación según rúbrica). Los cinco tamaños de la familia comparten el mismo formato de entrada y salida, lo que permite intercambiarlos sin reescribir la lógica de integración. No se dispone de información sobre técnicas de decodificación especulativa, atención lineal u otras optimizaciones internas.

## Capacidades

- Selección de una opción entre varias candidatas a partir de un contexto dado.
- Respuesta binaria sí/no con probabilidad asociada.
- Puntuación de respuestas según una rúbrica definida por el usuario.
- Clasificación de texto en categorías (emociones, sentimiento, temas, toxicidad, PII, entre otras).
- Reranking de pares pregunta-respuesta o documento-consulta.
- Enrutamiento y clasificación de instrucciones o tareas.
- Evaluación de relevancia en recuperación de información.
- Soporte declarado de ruso e inglés.
- Capacidades de visión mencionadas en las etiquetas del modelo (la model card no detalla su alcance).
- Formato de entrada y salida unificado entre los cinco tamaños de la familia T-Decision-1.

## Casos de uso

- Filtrado de seguridad en producción: el modelo puede actuar como clasificador de toxicidad, contenido inapropiado o PII antes de que un texto llegue a un sistema generativo mayor, aprovechando su entrenamiento sobre bancos como Multilingual Toxicity Russian, NSFW Russian o PII token BIO.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados y una consulta, el modelo puntúa pares y reordena los resultados, lo que mejora la precisión del contexto entregado al modelo generativo final.
- Enrutamiento de consultas en asistentes conversacionales: clasifica la intención o el tipo de tarea de cada mensaje entrante para dirigirlo al módulo adecuado (búsqueda, cálculo, atención humana), apoyándose en su capacidad de clasificación y selección de opciones.
- Evaluación automática de respuestas: puntúa salidas de otros modelos según una rúbrica, útil como juez ligero en pipelines de evaluación continua o en sistemas de recompensa.
- Moderación de reseñas y comentarios: clasifica sentimiento, emoción y adecuación en plataformas de contenido en ruso e inglés, con base en bancos como RuReviews, Kinopoisk Sentiment o RuSentiTweet.
- Clasificación documental en dominios regulados: etiquetado de textos legales, médicos o científicos (LegalBench-RU, RuMedBench, RuSciBench) para triaje y organización de expedientes.
- Verificación de afirmaciones y consistencia: respuesta binaria sí/no con probabilidad para validar si un texto es coherente con un contexto dado, útil en control de calidad de resúmenes o traducciones.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política), con puntuaciones en escala 0-100. Sin embargo, en la información disponible no se incluyen los resultados numéricos de dichos bancos ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 2,2 GB solo para pesos, más memoria para activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 1,1-1,5 GB; en 4 bits: en torno a 0,6-1 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM debería poder ejecutar el modelo en cuantización; para fp16 se recomienda 8 GB o más (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias por tamaño, pero pueden emplearse para alto throughput.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 6 GB o más, especialmente con cuantización.
- Opciones de despliegue: al ser un modelo safetensors con arquitectura transformer estándar, es compatible con frameworks habituales como Transformers, vLLM o TGI; para llama.cpp u Ollama requeriría conversión a GGUF, no confirmada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-0.8B | 1.107.265.600 | no disponible | ru, en | Apache 2.0 | Decisiones, clasificación, reranking |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | no disponible | multilingüe | no disponible en la información | Generación general |
| Otros tamaños de la familia T-Decision-1 | no disponible | no disponible | ru, en | Apache 2.0 | Mismo formato de decisión |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que los usuarios son responsables del entrenamiento y supervisión adicionales necesarios para que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- No se documentan sesgos conocidos, pero al entrenarse sobre bancos de evaluación rusos e ingleses puede heredar sesgos presentes en dichos datasets.
- Riesgo de alucinación en tareas de decisión cuando el contexto es ambiguo o insuficiente; el modelo está diseñado para elegir opciones, no para abstenerse salvo que el formato lo permita.
- Cobertura lingüística limitada a ruso e inglés; no se declara soporte para castellano ni otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso con entradas largas.
- Aunque la licencia es Apache 2.0, el modelo base Qwen/Qwen3.5-0.8B puede tener condiciones adicionales que conviene verificar antes de un uso comercial.
- El tamaño del repositorio (2,7 GB) y los 39 descargas indican un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- BRIGHTER emotion intensities: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
- Global PIQA: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
- GOAT: https://github.com/deepvk/goat
- Headline Classification: https://huggingface.co/datasets/ai-forever/headline-classification
- Inappropriate Sensitive Topics: https://github.com/s-nlp/inappropriate-sensitive-topics
- INCLUDE: https://huggingface.co/datasets/CohereLabs/include-base-44
- Kinopoisk Sentiment: https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification
- LegalBench-RU: https://huggingface.co/datasets/AlsKozlov/legalbench-ru
- LIBRA: https://github.com/ai-forever/LIBRA
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- Jigsaw Multilingual Toxic Comment: https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification
- NSFW Russian benchmark: https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark
- ParaPhraser: https://huggingface.co/datasets/merionum/ru_paraphraser
- PII benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- POLLUX instructions: https://huggingface.co/datasets/ai-forever/POLLUX-instructions
- POLLUX: https://github.com/ai-forever/POLLUX
- RuArg: https://github.com/dialogue-evaluation/RuArg
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- MERA (ruEthics, ruHateSpeech): https://mera.a-ai.ru/en/text/tasks/4
- RuHealth / RuFacts: https://huggingface.co/datasets/akozlova/RuFacts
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
