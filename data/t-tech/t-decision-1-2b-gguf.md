# t-tech/T-Decision-1-2B-GGUF

## Resumen

T-Decision-1-2B es un modelo de decisión especializado en ruso e inglés desarrollado por t-tech. A diferencia de los modelos generativos convencionales, está diseñado para recibir un contexto y una o varias preguntas, y devolver una opción seleccionada, una respuesta sí/no con probabilidad asociada o una puntuación según una rúbrica. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, lo que facilita intercambiarlos según los requisitos de latencia y coste.

El modelo base cuenta con 2.390.384.448 parámetros (aproximadamente 2,4 mil millones) y esta versión concreta se distribuye en formato GGUF, cuantizada mediante imatrix, lo que la hace apta para inferencia en CPU y GPU de consumo a través de llama.cpp y Ollama. La licencia es Apache 2.0 y el modelo está etiquetado como compatible con endpoints, conversacional y orientado a clasificación, reranking y visión.

Su relevancia actual radica en que cubre una categoría poco poblada: modelos pequeños y deterministas para tareas de enrutamiento, clasificación, evaluación de respuestas y juicio automatizado, con un índice de evaluación propio (T Decision Index) compuesto por 52 bancos en ruso y 54 en inglés que abarcan razonamiento, recuperación, herramientas, afecto y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base t-tech/T-Decision-1-2B; familia de modelos de decisión) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas de bits no especificadas en la información disponible) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,8 GB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza de transformer para tareas de decisión. El modelo se presenta como un "decision model": recibe un contexto y una o varias preguntas y produce una selección entre opciones, una probabilidad para respuestas binarias o una puntuación según rúbrica. La familia T-Decision-1 agrupa cinco tamaños con idéntico formato de entrada y salida, lo que sugiere un diseño de entrenamiento común orientado a la toma de decisiones estructurada más que a la generación libre de texto.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La versión GGUF se ha cuantizado con imatrix, una técnica que optimiza la matriz de importancia para preservar la calidad en cuantizaciones de baja precisión. El modelo está etiquetado como conversacional y compatible con endpoints, lo que indica que puede servirse mediante infraestructura de inferencia estándar.

## Capacidades

- Toma de decisiones sobre opciones: dado un contexto y un conjunto de alternativas, selecciona la más adecuada.
- Respuestas sí/no con probabilidad asociada, útil para filtros y verificaciones binarias.
- Puntuación de respuestas según una rúbrica, orientada a evaluación automática y juicio de calidad.
- Clasificación de texto en múltiples dominios (emociones, toxicidad, temas sensibles, categorías científicas, etc.).
- Reranking y evaluación de relevancia en recuperación de información.
- Capacidades de visión, según las etiquetas del repositorio.
- Soporte bilingüe ruso-inglés.
- Formato conversacional y compatibilidad con endpoints de inferencia.
- No se documenta en la información disponible soporte explícito de tool calling ni de razonamiento multi-paso agéntico.

## Casos de uso

- Enrutamiento de consultas en asistentes conversacionales: el modelo clasifica la intención del usuario y deriva la petición al servicio o modelo adecuado, aprovechando su formato de selección entre opciones y su bajo coste de inferencia.
- Moderación de contenido en ruso e inglés: clasificación de toxicidad, temas sensibles e inapropiados, con salida binaria o probabilística que se integra directamente en pipelines de filtrado.
- Evaluación automática de respuestas generadas: puntuación según rúbrica para control de calidad en sistemas de generación aumentada por recuperación (RAG), sustituyendo revisiones humanas en lotes de gran volumen.
- Reranking en motores de búsqueda y RAG: reordenación de pares consulta-documento para mejorar la precisión de la recuperación, dado su entrenamiento en tareas de relevancia y pares juzgados.
- Análisis de sentimiento y opinión en redes sociales y reseñas: clasificación de polaridad, emoción y postura en corpus rusos como RuSentiTweet o Kinopoisk, útil para monitorización de marca.
- Clasificación documental en entornos regulados: categorización de textos legales, médicos o científicos (LegalBench-RU, RuMedBench, RuSciBench) para triaje y organización de archivos.
- Verificación de hechos y consistencia: uso de la salida sí/no con probabilidad para comprobar si una afirmación se sostiene dado un contexto, en sistemas de control de alucinaciones.
- Despliegue en local o en el borde: gracias a su tamaño de 2,4 mil millones de parámetros y formato GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada para tareas de clasificación en tiempo real.

## Benchmarks y rendimiento

La model card describe el T Decision Index, compuesto por 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, no se han publicado en la información disponible los resultados numéricos obtenidos por este modelo en dichos bancos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 2,4 mil millones de parámetros, una cuantización GGUF de 4 bits ocupa aproximadamente 1,5-2 GB; las variantes de 8 bits rondan los 2,5-3 GB. El repo completo pesa 10,8 GB porque incluye varias cuantizaciones.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones de 4 bits; una RTX 3060, RTX 4060 o superior ofrece margen suficiente. Para lotes grandes o cuantizaciones de 8 bits, se recomienda 8 GB o más (RTX 3070/4070, A10, L4).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM, y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el modelo base admite despliegue con vLLM o TGI. La etiqueta endpoints_compatible indica compatibilidad con infraestructura de endpoints estándar.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera una latencia baja en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento que permitan una comparación cuantitativa fiable con alternativas. A continuación se ofrece una comparación estructural con modelos de tamaño y propósito similares, indicando los datos disponibles de cada uno.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| T-Decision-1-2B-GGUF | 2,39 B | no disponible | Apache 2.0 | Modelo de decisión, clasificación, reranking, ruso/inglés |
| Modelos de clasificación tipo ruBERT | ~0,1-0,4 B | ~0,5 K | variable | Clasificación monolingüe rusa, sin decisión estructurada |
| LLM generativos pequeños bilingües (p. ej., Qwen2.5-3B) | ~3 B | 32 K | Apache 2.0 | Generación general, no especializada en decisión |
| Rerankers multilingües (p. ej., bge-reranker) | ~0,1-0,6 B | ~0,5-8 K | MIT/Apache | Reranking puro, sin salida sí/no ni rúbrica |

La ventaja diferencial de T-Decision-1-2B es su formato unificado de decisión (opción, sí/no con probabilidad, rúbrica) en un solo modelo bilingüe, algo que los clasificadores pequeños y los rerankers no ofrecen de forma conjunta.

## Limitaciones y advertencias

- El autor advierte explícitamente que los usuarios deben ejercer cautela y son responsables de cualquier entrenamiento y supervisión adicional para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos neuronales, especialmente en tareas de verificación y juicio; las salidas probabilísticas deben calibrarse antes de usarse como umbrales en producción.
- Sesgos potenciales derivados de los datasets de entrenamiento (corpus rusos e ingleses de fuentes públicas), que pueden reflejar sesgos sociales, de género o culturales; no se documentan análisis de sesgo específicos.
- No se especifican la longitud de contexto ni las limitaciones de ventana, lo que impide garantizar el comportamiento en documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para fines concretos ni sobre el cumplimiento normativo en sectores regulados.
- Al ser una cuantización GGUF, puede existir una degradación de precisión respecto al modelo base en tareas sensibles a la cuantización; conviene validar la variante elegida contra el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-2B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-2B
- Repositorio de datasets BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE (DaNetQA, MuSeRC, RCB, RUSSE): https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
- Global PIQA: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
- GOAT: https://github.com/deepvk/goat
- Headline Classification: https://huggingface.co/datasets/ai-forever/headline-classification
- Inappropriate and Sensitive Topics: https://github.com/s-nlp/inappropriate-sensitive-topics
- INCLUDE Russian: https://huggingface.co/datasets/CohereLabs/include-base-44
- Kinopoisk Sentiment: https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification
- LegalBench-RU: https://huggingface.co/datasets/AlsKozlov/legalbench-ru
- LIBRA: https://github.com/ai-forever/LIBRA
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- Jigsaw Multilingual Toxic Comment: https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification
- NSFW Russian: https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark
- RuParaphraser: https://huggingface.co/datasets/merionum/ru_paraphraser
- PII Benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- POLLUX: https://github.com/ai-forever/POLLUX
- RuArg-2022: https://github.com/dialogue-evaluation/RuArg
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
- SentiRuEval-2016: https://github.com/mokoron/sentirueval
