# t-tech/T-Decision-1-0.8B-GGUF

## Resumen

T-Decision-1 es una familia de modelos de decisión desarrollada por t-tech, orientada a tareas de clasificación, selección entre opciones, respuesta sí/no con probabilidad y puntuación de respuestas según una rúbrica. Funciona tanto en ruso como en inglés y comparte un mismo formato de entrada y salida entre cinco tamanos de modelo distintos. El repositorio que nos ocupa es la versión cuantizada en GGUF del miembro de 0,8B (concretamente 1.006.672.704 parámetros totales según los pesos en safetensors del modelo base).

La relevancia de este modelo radica en su enfoque: no es un generador de texto conversacional al uso, sino un modelo especializado en tomar decisiones estructuradas sobre un contexto dado. Esto lo hace util para pipelines de enrutamiento, reranking, clasificación de documentos y evaluación automática, donde un modelo generativo grande seria sobredimensionado y caro. Al estar cuantizado en GGUF, puede desplegarse en hardware modesto, incluidos equipos de consumo.

La versión GGUF mantiene la licencia Apache 2.0 del modelo base y esta pensada para inferencia local con herramientas compatibles con el formato. El modelo se distribuye con etiquetas que indican soporte de vision, clasificación y reranking, aunque la información disponible no detalla la arquitectura interna ni los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.006.672.704 (0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base t-tech/T-Decision-1-0.8B. Los tags del repositorio incluyen "decision-model", "classification", "reranking" y "vision", lo que sugiere que el modelo está disenado para tareas de decisión estructurada y posiblemente incorpora capacidad de procesamiento de imágenes, aunque no se especifica el mecanismo. El tamano de 1.006.672.704 parámetros corresponde a un modelo de aproximadamente 0,8B, coherente con la nomenclatura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que la familia T-Decision-1 comparte formato de entrada y salida entre cinco tamanos, y que la evaluación se realiza mediante el "T Decision Index", con 52 bancos de benchmarks en ruso y 54 en inglés organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). No se aportan detalles sobre la innovación técnica en la arquitectura.

## Capacidades

- Selección entre opciones: dado un contexto y una o varias preguntas, el modelo elige una opción entre las disponibles.
- Respuesta sí/no con probabilidad: puede emitir una decisión binaria acompanada de una probabilidad asociada.
- Puntuación según rúbrica: evalúa y puntúa respuestas conforme a criterios definidos.
- Clasificación: etiquetado de textos en categorías (sentimiento, emoción, toxicidad, temas sensibles, etc., según los bancos de evaluación).
- Reranking: ordenación de pares o candidatos por relevancia.
- Procesamiento de vision: el tag "vision" sugiere capacidades multimodales, aunque no se detalla su alcance.
- Soporte multilingüe limitado a ruso e inglés.
- Formato conversacional: el tag "conversational" indica que acepta entradas en formato de diálogo.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integración con infraestructuras de inferencia estándar.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar la intención de un mensaje entrante y dirigirlo al departamento o flujo adecuado, aprovechando su capacidad de selección entre opciones y su bajo coste computacional.
- Reranking en motores de búsqueda internos: dado un conjunto de documentos candidatos y una consulta, el modelo puntúa y reordena los resultados por relevancia, gracias a su entrenamiento en tareas de retrieval y relevance.
- Moderación de contenido: clasificación de textos como tóxicos, inapropiados o NSFW en ruso e inglés, apoyándose en los bancos de evaluación de seguridad y política incluidos en el índice.
- Evaluación automática de respuestas: puntuación de salidas de otros modelos según una rúbrica, util en pipelines de evaluación de calidad o en sistemas de anotación asistida.
- Análisis de sentimiento y emoción en redes sociales: clasificación de tuits y reseñas en categorías emocionales y de polaridad, con soporte específico para ruso.
- Extracción de información sensible: detección de PII (información personal identificable) y clasificación de temas sensibles en documentos, adecuado por su entrenamiento en bancos como PII token BIO y Sensitive Topics.
- Filtrado de candidatos en sistemas de recomendación: selección entre opciones según preferencias y contexto, con salida probabilística que permite umbrales ajustables.

## Benchmarks y rendimiento

La model card describe el "T Decision Index" como marco de evaluación, con 52 bancos en ruso y 54 en inglés, pero no se proporcionan resultados numéricos de rendimiento del modelo en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1B parámetros en formato GGUF, las necesidades son modestas. Una cuantización de 4 bits ocuparía aproximadamente 0,6-0,8 GB de VRAM; una de 8 bits, alrededor de 1,2-1,5 GB; y en fp16, unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en cuantizaciones bajas. GPU de consumo como RTX 3060, RTX 4060, RTX 4090 son más que suficientes. Para despliegue en servidor, A100 o H100 no son necesarias pero permitirían mayor throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. El tag "endpoints_compatible" sugiere compatibilidad con infraestructuras de endpoints estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la información proporcionada. La familia T-Decision-1 incluye cinco tamanos, pero no se detallan sus especificaciones ni rendimiento relativo. Tampoco se conocen alternativas de la misma categoría (modelos de decisión o clasificación de ~1B parámetros) con datos verificables en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| T-Decision-1-0.8B-GGUF | 1.006.672.704 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datos en ruso e inglés, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de decisión y no un generador libre, el riesgo de alucinación se manifiesta en clasificaciones erróneas o puntuaciones inconsistentes, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- Limitaciones de contexto o idioma: solo soporta ruso e inglés; no se especifica la longitud máxima de contexto, lo que impide garantizar su comportamiento en entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que la responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae enteramente en quien lo despliega, y que se requiere supervisión adicional para cumplir estándares éticos y de seguridad.
- Caveats para producción: la model card incluye un aviso explícito de precaución y responsabilidad del usuario; no se proporcionan garantías de rendimiento en dominios específicos ni métricas de benchmarks publicadas.
- La versión GGUF puede presentar ligeras diferencias de calidad respecto al modelo base en safetensors debido a la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t-tech/T-Decision-1-0.8B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Fuentes de benchmarks citadas en la model card (selección):
  - BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
  - BRIGHTER emotion intensities: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities
  - CEDR: https://github.com/sag111/CEDR
  - DaNetQA / MuSeRC / RCB / RUSSE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
  - GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
  - Global PIQA nonparallel: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
  - GOAT: https://github.com/deepvk/goat
  - Headline Classification: https://huggingface.co/datasets/ai-forever/headline-classification
  - Inappropriateness / Sensitive Topics: https://github.com/s-nlp/inappropriate-sensitive-topics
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
  - SentiRuEval-2016: https://github.com/mokoron/sentirueval
  - Support-JSON-RU: https://huggingface.co (enlace incompleto en la información disponible)
