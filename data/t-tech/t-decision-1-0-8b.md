# t-tech/T-Decision-1-0.8B

## Resumen

T-Decision-1-0.8B es un modelo de decisión (decision model) desarrollado por t-tech, un fine-tune del modelo base Qwen/Qwen3.5-0.8B. No es un modelo generativo de propósito general, sino un modelo especializado en tareas de clasificación, reranking, selección de opciones, respuesta sí/no con probabilidad y puntuación de respuestas según una rúbrica. Forma parte de la familia T-Decision-1, que comparte el mismo formato de entrada y salida en cinco tamaños distintos, y está orientado a los idiomas ruso e inglés.

El modelo recibe un contexto y una o varias preguntas, y devuelve una salida tipada y estructurada (opción seleccionada, probabilidad calibrada o puntuación de rúbrica). Su diseño incorpora atención bidireccional, lo que lo aleja del paradigma autoregresivo convencional y lo acerca a los modelos encoder o de clasificación. Está pensado para integrarse en pipelines de enrutamiento, selección de herramientas, filtrado de seguridad y evaluación automatizada, donde se necesita una decisión fiable y calibrada en lugar de texto libre.

Con 1.107.265.600 parámetros reales (aproximadamente 1,1 mil millones), un tamaño de repositorio de 2,7 GB en formato safetensors y licencia Apache 2.0, el modelo es ligero y desplegable en hardware modesto. Su relevancia actual radica en la creciente demanda de componentes especializados de decisión que se inserten como piezas deterministas dentro de sistemas agénticos y de moderación, reduciendo la dependencia de un único modelo generativo para todas las tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5, con atención bidireccional; especializado en decisión y clasificación |
| Parametros totales | 1.107.265.600 (aproximadamente 1,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en bf16 |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B mediante fine-tune (relación base_model_relation: finetune). La arquitectura subyacente es un transformer, pero el autor destaca el uso de atención bidireccional, una elección coherente con tareas de decisión y clasificación donde el modelo debe atender al contexto completo antes de emitir una salida tipada. El modelo produce salidas estructuradas (image-text-to-typed-output) en lugar de generación libre de texto, lo que lo sitúa en la categoría de modelos de decisión más que en la de asistentes conversacionales.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona explícitamente etiquetas como calibration, routing, tool-selection y structured-output, lo que sugiere un entrenamiento orientado a la calibración de probabilidades y a la selección fiable de opciones. También se incluye la etiqueta vision y multimodal, lo que indica soporte de entrada de imagen además de texto, aunque no se especifican los detalles del encoder visual ni del proceso de alineación multimodal.

## Capacidades

- Clasificación de texto y selección de opciones entre un conjunto de candidatos.
- Respuesta sí/no con probabilidad calibrada.
- Puntuación de respuestas según una rúbrica (rubric rating).
- Reranking de pares o candidatos.
- Enrutamiento (routing) y selección de herramientas (tool-selection).
- Salida estructurada y tipada (structured-output, image-text-to-typed-output).
- Procesamiento multimodal con entrada de imagen y texto (etiqueta vision, multimodal).
- Capacidades multilingües limitadas a ruso e inglés.
- Soporte de calibración de probabilidades para decisiones umbralizables.
- Integración prevista con motores de inferencia sglang y vllm.

## Casos de uso

- Enrutamiento de consultas en sistemas multiagente: el modelo recibe la consulta del usuario y el conjunto de agentes o herramientas disponibles, y selecciona la opción más adecuada con una probabilidad calibrada, lo que permite umbralizar y derivar a un humano cuando la confianza es baja.
- Moderación de contenido en ruso e inglés: clasificación de toxicidad, NSFW, discurso de odio e inapropiado, apoyándose en los bancos de evaluación citados (ruHateSpeech, Multilingual Toxicity, NSFW Russian, Inappropriateness) para validar el comportamiento antes de desplegar.
- Reranking en pipelines de recuperación (RAG): dado un conjunto de documentos candidatos y una consulta, el modelo puntúa la relevancia de cada par, mejorando la precisión del recuperador antes de pasar los resultados al modelo generativo.
- Selección de herramientas en asistentes con function calling: el modelo decide qué herramienta invocar y con qué parámetros a partir del contexto, reduciendo llamadas erróneas en producción.
- Evaluación automatizada de respuestas: puntuación de salidas de otros modelos según rúbricas definidas (por ejemplo, calidad, fidelidad o seguridad), útil en pipelines de evaluación continua y control de calidad.
- Análisis de sentimiento y postura en redes sociales y reseñas: clasificación de emoción, intensidad, sentimiento y stance en textos rusos e ingleses, con aplicación directa en monitorización de marca y análisis de opinión.
- Extracción y clasificación de PII: detección y etiquetado de información personal identificable en documentos, apoyándose en el formato de salida tipado y en el banco PII token BIO.
- Filtrado de seguridad previo a la generación: como primera capa determinista que decide si una petición debe bloquearse, derivarse o procesarse, antes de invocar un modelo generativo mayor.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, en la información proporcionada no se incluyen las puntuaciones numéricas obtenidas por este modelo en dichos bancos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,2 GB solo para pesos (1,1B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,1 GB para pesos; en 4 bits, alrededor de 0,6 GB, aunque no se confirman formatos GGUF publicados.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L40S ofrecen mayor throughput para despliegues por lotes.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama media y algunas integradas con memoria unificada suficiente.
- Opciones de despliegue: el autor etiqueta sglang y vllm como motores compatibles; también sería viable llama.cpp u Ollama si se publican pesos GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-0.8B | 1,1B | No disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking, multimodal |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Multilingüe | No disponible | Generación de propósito general |
| Modelos de clasificación tipo encoder (p. ej. RuBERT) | 0,1-0,3B | 512 tokens típicamente | ru | Varía | Clasificación de texto |
| Rerankers multilingües (p. ej. bge-reranker) | 0,3-0,6B | 512-8192 tokens | Multilingüe | Varía | Reranking de pares |

La comparación directa con alternativas de la misma categoría es limitada porque T-Decision-1 combina decisión tipada, multimodalidad y calibración en un único modelo, un perfil poco común. Los modelos encoder clásicos suelen ser más pequeños y rápidos pero carecen de salida estructurada multimodal; los rerankers especializados cubren solo la tarea de relevancia. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ruso e inglés; su uso en otros idiomas no está validado y probablemente degrade la calidad de las decisiones.
- Al ser un modelo de decisión y no generativo, no debe emplearse para producir texto libre ni conversación abierta.
- Riesgo de alucinación en la selección de opciones cuando el contexto es ambiguo o las opciones no cubren la respuesta correcta; la calibración de probabilidades ayuda a mitigarlo mediante umbrales, pero no lo elimina.
- La model card advierte explícitamente que los usuarios son responsables de la supervisión adicional y de garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables; la responsabilidad de integrarlo en soluciones industriales o comerciales recae en quien lo despliega.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta auditar comportamientos discriminatorios en dominios sensibles (legal, médico, moderación).
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en dominios no representados en los bancos de evaluación.
- No se especifica la longitud de contexto soportada, lo que impide planificar su uso en documentos largos sin pruebas previas.
- El soporte multimodal (vision) está etiquetado pero no se documentan los detalles del encoder ni los límites de resolución o formato de imagen.
- La fecha de creación del repositorio (2026-11-30) y el modelo base Qwen3.5 indican que se trata de un modelo reciente; la comunidad y el ecosistema de herramientas aún pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de evaluación CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE (DaNetQA, MuSeRC, RCB, RUSSE): https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GeoReview (Yandex): https://github.com/yandex/geo-reviews-dataset-2023
- Global PIQA: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
- GOAT (DeepVK): https://github.com/deepvk/goat
- Headline Classification (ai-forever): https://huggingface.co/datasets/ai-forever/headline-classification
- Inappropriate Sensitive Topics: https://github.com/s-nlp/inappropriate-sensitive-topics
- INCLUDE Russian: https://huggingface.co/datasets/CohereLabs/include-base-44
- Kinopoisk Sentiment: https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification
- LegalBench-RU: https://huggingface.co/datasets/AlsKozlov/legalbench-ru
- LIBRA (ai-forever): https://github.com/ai-forever/LIBRA
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- Jigsaw Multilingual Toxic Comment: https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification
- NSFW Russian: https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark
- ParaPhraser: https://huggingface.co/datasets/merionum/ru_paraphraser
- PII benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
- POLLUX instructions: https://huggingface.co/datasets/ai-forever/POLLUX-instructions
- POLLUX: https://github.com/ai-forever/POLLUX
- RuArg-2022: https://github.com/dialogue-evaluation/RuArg
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- ruEthics (MERA): https://mera.a-ai.ru/en/text/tasks/4
- ruHateSpeech (MERA): https://mera.a-ai.ru/en/text/tasks/10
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
- RuTaR (paper): https://dialogue-conf.org/wp-content/uploads/2025/04/AlibekovAetal.075.pdf
- ruTXTAgroBench: https://huggingface.co/datasets/MERA-evaluation/ruTXTAgroBench
- ruTXTAquaBench: https://huggingface.co/datasets/MERA-evaluation/ruTXTAquaBench
- ruTXTMedQFundamental: https://huggingface.co/datasets/MERA-evaluation/ruTXTMedQFundamental
- Sensitive Topics: https://github.com/s-nlp/inappropriate-sensitive-topics
