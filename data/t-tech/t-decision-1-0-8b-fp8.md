# t-tech/T-Decision-1-0.8B-FP8

## Resumen

T-Decision-1-0.8B-FP8 es la variante cuantizada en FP8 del modelo T-Decision-1-0.8B, desarrollado por t-tech (T-Bank). Se trata de un modelo de decisión especializado para ruso e inglés: recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad o una puntuación según una rúbrica. La familia T-Decision-1 comparte el mismo formato de entrada y salida en sus cinco tamanos, lo que facilita el enrutamiento y la integración en pipelines.

El modelo se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5`) con atención bidireccional, orientada a tareas de clasificación, reranking, selección de herramientas y salida estructurada tipada a partir de texto e imágenes. Con 1.107.265.600 parámetros totales y un repositorio de 2,4 GB, esta versión FP8 reduce el peso en memoria frente al modelo base, manteniendo el mismo contrato de E/S.

Su relevancia actual radica en que cubre una categoría poco habitual: modelos pequenos y calibrados para tomar decisiones discretas (clasificar, enrutar, puntuar) en lugar de generar texto libre. Esto lo hace adecuado para sistemas de agentes, moderación, retrieval y evaluación automática donde se necesita una salida tipada y probabilística, no una respuesta conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con atención bidireccional; orientado a decisión y salida estructurada |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base admite otras cuantizaciones, no detalladas |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la familia T-Decision-1 y se apoya en la arquitectura Qwen3.5 con atención bidireccional, una elección coherente con tareas de clasificación y reranking, donde el modelo necesita atender a todo el contexto (pregunta y opciones) en lugar de generar de forma autorregresiva. El modelo es multimodal (`image-text-to-typed-output`) y está disenado para producir salidas tipadas y estructuradas, con énfasis en calibración de probabilidades.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la innovación de decodificación. La variante aquí descrita es una cuantización FP8 del modelo base `t-tech/T-Decision-1-0.8B`, por lo que hereda su entrenamiento y solo cambia la precisión de los pesos.

## Capacidades

- Clasificación y selección de opciones: dado un contexto y una pregunta con alternativas, devuelve la opción elegida.
- Respuestas sí/no con probabilidad calibrada.
- Puntuación de respuestas según una rúbrica (rubric rating).
- Reranking y evaluación de relevancia en recuperación de información.
- Selección de herramientas (tool selection) y enrutamiento (routing) para agentes.
- Salida estructurada y tipada a partir de texto e imágenes (multimodal image-text-to-typed-output).
- Soporte bilingüe ruso e inglés.
- Capacidades de clasificación de sentimiento, emoción, toxicidad, PII, postura (stance) y temas sensibles, según los bancos de evaluación declarados.
- Integración con SGLang y vLLM (tags de la model card).

## Casos de uso

- Enrutamiento de consultas en un agente: el modelo recibe la petición del usuario y una lista de herramientas o intenciones, y devuelve la opción adecuada con probabilidad, lo que permite decidir el siguiente paso del agente sin generar texto libre.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados y una consulta, puntúa la relevancia de cada par para reordenar resultados antes de pasarlos al generador.
- Moderación de contenido en ruso e inglés: clasifica toxicidad, temas sensibles, NSFW o inapropiados, con salida probabilística calibrada para fijar umbrales.
- Detección de PII y entidades: clasificación token a token (formato BIO) para anonimizar datos personales en textos rusos e ingleses.
- Evaluación automática de respuestas: puntúa salidas de otros modelos según una rúbrica, útil para pipelines de evaluación y control de calidad.
- Análisis de sentimiento y postura en redes sociales: clasificación de emociones, intensidad y stance sobre tuits y reseñas, con soporte específico para dominios rusos.
- Clasificación documental y académica: categorización de textos científicos (RuSciBench), titulares y reseñas.
- Filtrado multimodal: al aceptar entrada imagen-texto, puede clasificar o puntuar pares imagen-texto en tareas de relevancia o seguridad.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos para ruso y 54 para inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, en la información proporcionada no se incluyen las puntuaciones numéricas obtenidas por este modelo en dichos bancos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1,1 mil millones de parámetros en FP8, los pesos ocupan aproximadamente 1,1 GB; sumando overhead de activaciones y caché, se estima un uso de 2-3 GB en inferencia, aunque no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en practicamente cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: vLLM y SGLang (mencionados en los tags); también es compatible con llama.cpp/Ollama si se dispone de una conversión GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-0.8B-FP8 | 1,1 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking, multimodal |
| t-tech/T-Decision-1-0.8B (base) | 1,1 B | no disponible | ru, en | Apache 2.0 | Igual, sin cuantizar |
| Modelos de clasificación tipo ruBERT | ~0,1-0,3 B | ~512 tokens | ru | variable | Clasificación de texto |
| Rerankers multilingües (p. ej. bge-reranker) | ~0,3-0,6 B | variable | multilingüe | variable | Reranking |

La comparativa directa con alternativas de la misma categoría (modelos de decisión con salida tipada y calibración) no está disponible en la información proporcionada. Las filas de ruBERT y rerankers son referencias genéricas de categoría, no comparaciones medidas.

## Limitaciones y advertencias

- La model card advierte que los usuarios son responsables del entrenamiento y supervisión adicionales para garantizar respuestas éticas y seguras; la responsabilidad del despliegue industrial o comercial recae en quien lo integra.
- Solo soporta ruso e inglés; el rendimiento fuera de estos idiomas no está documentado.
- Al ser un modelo de decisión, no está pensado para generación de texto libre ni conversación abierta.
- Riesgo de alucinación en la selección de opciones o en la calibración de probabilidades si el contexto es ambiguo o fuera de distribución.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar sesgos.
- La cuantización FP8 puede introducir una ligera degradación de calibración respecto al modelo base; no se ofrecen métricas comparativas en la información disponible.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad ética y de seguridad queda en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-0.8B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- BRIGHTER emotion intensities: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
- Global PIQA: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
- GOAT: https://github.com/deepvk/goat
- Headline Classification: https://huggingface.co/datasets/ai-forever/headline-classification
- Inappropriateness: https://github.com/s-nlp/inappropriate-sensitive-topics
- INCLUDE: https://huggingface.co/datasets/CohereLabs/include-base-44
- Kinopoisk Sentiment: https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification
- LegalBench-RU: https://huggingface.co/datasets/AlsKozlov/legalbench-ru
- LIBRA: https://github.com/ai-forever/LIBRA
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- Jigsaw Multilingual Toxic: https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification
- NSFW Russian: https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark
- ParaPhraser: https://huggingface.co/datasets/merionum/ru_paraphraser
- PII benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- POLLUX instructions: https://huggingface.co/datasets/ai-forever/POLLUX-instructions
- POLLUX: https://github.com/ai-forever/POLLUX
- RuArg: https://github.com/dialogue-evaluation/RuArg
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- MERA (ruEthics, ruHateSpeech): https://mera.a-ai.ru/en/text/tasks/4
- RuFacts: https://huggingface.co/datasets/akozlova/RuFacts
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
