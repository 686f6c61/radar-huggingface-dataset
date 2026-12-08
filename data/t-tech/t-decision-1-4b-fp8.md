# t-tech/T-Decision-1-4B-FP8

## Resumen

T-Decision-1-4B-FP8 es la version cuantizada en FP8 del modelo T-Decision-1-4B, desarrollado por T-Bank (t-tech). Se trata de un modelo de decision disenado especificamente para tareas de seleccion de opciones, clasificacion, reranking y puntuacion de respuestas sobre rúbricas, en lugar de generacion libre de texto. Dado un contexto y una o varias preguntas, el modelo selecciona una opcion, responde si/no con una probabilidad calibrada o puntua una respuesta segun criterios definidos.

El modelo se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5`) con atencion bidireccional, lo que lo orienta a tareas de comprension y juicio mas que a decodificacion autoregresiva abierta. Con 5.174.964.736 parametros totales (segun safetensors) y capacidad multimodal (texto e imagen), cubre ruso e ingles. La familia T-Decision-1 comparte formato de entrada y salida entre sus cinco tamanos, lo que facilita el intercambio entre variantes.

Esta version FP8 reduce el peso del repositorio a 9,1 GB y esta pensada para despliegue en produccion con motores como vLLM o SGLang. Su relevancia actual radica en que ofrece una alternativa especializada (frente a LLMs generativos generales) para tareas de enrutamiento, seleccion de herramientas, moderacion y evaluacion automatizada, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con atencion bidireccional |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta version); el modelo base admite otras segun el ecosistema |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5 y adopta atencion bidireccional, un diseno habitual en modelos de comprension y clasificacion (frente a la atencion causal de los modelos generativos). Esta orientacion encaja con su proposito: dado un contexto y una pregunta, producir una salida tipada (opcion seleccionada, probabilidad si/no o puntuacion de rubrica) en lugar de texto libre. El modelo es multimodal, capaz de procesar entradas de imagen y texto para producir salidas tipadas.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Si se documenta una evaluacion extensa mediante el T Decision Index, con 52 bancos de prueba en ruso y 54 en ingles, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificacion, recuperacion y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y politica). Esta estructura sugiere un entrenamiento orientado a calibracion y a la produccion de decisiones consistentes en multiples dominios.

## Capacidades

- Seleccion de opciones: dado un contexto y una pregunta con varias alternativas, devuelve la opcion elegida.
- Respuestas si/no con probabilidad calibrada.
- Puntuacion de respuestas segun rubrica (rubric rating).
- Clasificacion de texto en multiples dominios (sentimiento, emociones, toxicidad, tematicas, etc.).
- Reranking y evaluacion de relevancia en recuperacion de informacion.
- Seleccion de herramientas (tool selection) y enrutamiento (routing) en pipelines de agentes.
- Procesamiento multimodal: entradas de imagen y texto con salida tipada.
- Salida estructurada (structured output) con tipos definidos.
- Capacidades multilingues limitadas a ruso e ingles.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: el modelo clasifica la intencion del usuario y la dirige al departamento o flujo adecuado, aprovechando su capacidad de seleccion de opciones y su calibracion de probabilidades.
- Seleccion de herramientas en agentes: dado el contexto de una conversacion y un catalogo de herramientas, el modelo elige la funcion mas adecuada, lo que encaja con su tag de tool-selection y su salida estructurada.
- Moderacion de contenido en ruso e ingles: clasificacion de toxicidad, NSFW y temas sensibles, apoyandose en los bancos de evaluacion de seguridad incluidos en el T Decision Index.
- Reranking en buscadores y sistemas RAG: puntuacion de pares consulta-documento para reordenar resultados, usando su capacidad de retrieval and relevance.
- Evaluacion automatizada de respuestas de LLM: puntuacion de salidas segun rubricas (rubric rating) para control de calidad en pipelines de generacion.
- Analisis de sentimiento y emociones en resenas: clasificacion de opiniones de productos o servicios en ruso, con soporte para categorias e intensidades emocionales.
- Extraccion y clasificacion de entidades sensibles: deteccion de PII y clasificacion de tokens BIO en flujos de cumplimiento normativo.
- Triage de imagenes con texto asociado: al ser multimodal, puede clasificar pares imagen-texto en tareas de decision tipada.

## Benchmarks y rendimiento

La model card describe el T Decision Index con 52 bancos en ruso y 54 en ingles, pero no se han publicado en la informacion disponible los resultados numericos por benchmark ni comparaciones cuantitativas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 5,2 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contextos moderados.
- GPU recomendadas: A100, H100, L40S para despliegue en produccion con vLLM o SGLang; tambien es viable en GPUs consumer con soporte FP8.
- Cabe en GPU consumer: si, en tarjetas con soporte FP8 (por ejemplo, RTX 4090, RTX 4080) y al menos 8 GB de VRAM; en GPUs sin FP8 nativo puede requerir conversion.
- Opciones de despliegue: vLLM y SGLang (explicitamente mencionados en los tags), ademas de otros motores compatibles con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| T-Decision-1-4B-FP8 | 5.174.964.736 | no disponible | Apache 2.0 | Decision, clasificacion, reranking, multimodal |
| T-Decision-1-4B (base) | no disponible | no disponible | Apache 2.0 | Misma familia, sin cuantizar |
| Otras variantes T-Decision-1 | no disponible | no disponible | Apache 2.0 | Cinco tamanos con formato compartido |

No se dispone de datos de rendimiento comparativo con modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tareas de decision y clasificacion; no esta pensado como generador de texto libre.
- Soporte limitado a ruso e ingles; no se documentan otros idiomas.
- La model card advierte que los usuarios son responsables del entrenamiento adicional y la supervision necesarios para cumplir estandares eticos y de seguridad.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae en quien lo despliega.
- Riesgo de alucinacion y de calibracion imperfecta en las probabilidades si/no, especialmente fuera de los dominios cubiertos por el T Decision Index.
- No se documentan sesgos conocidos ni limitaciones de contexto en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de evaluacion citados.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-4B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- BRIGHTER emotion intensities: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
- Global PIQA nonparallel: https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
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
- RUSSE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- RuStance: https://github.com/nikitml/rustance
- RuTaR: https://dialogue-conf.org/wp-content/uploads/2025/04/AlibekovAetal.075.pdf
- ruTXTAgroBench: https://huggingface.co/datasets/MERA-evaluation/ruTXTAgroBench
- ruTXTAquaBench: https://huggingface.co/datasets/MERA-evaluation/ruTXTAquaBench
- ruTXTMedQFundamental: https://huggingface.co/datasets/MERA-evaluation/ruTXTMedQFundamental
- Sensitive Topics: https://github.com/s-nlp
