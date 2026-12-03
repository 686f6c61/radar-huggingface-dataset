# t-tech/T-Decision-1-2B-FP8

## Resumen

T-Decision-1-2B-FP8 es la versión cuantizada en FP8 del modelo T-Decision-1-2B, desarrollado por t-tech. Se trata de un modelo de decisión especializado en ruso e inglés que, dado un contexto y una o varias preguntas, selecciona una opción entre candidatos, responde sí/no con una probabilidad asociada o puntúa una respuesta según una rúbrica. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, lo que permite intercambiarlos en producción sin reingeniería del pipeline.

El modelo se construye sobre la arquitectura Qwen3.5 (según el tag `qwen3_5` de Hugging Face) y cuenta con 2.721.801.024 parámetros totales en formato safetensors. La variante FP8 reduce el peso del repositorio a 5,5 GB, lo que facilita su despliegue en infraestructura moderada manteniendo el formato de decisión estructurada que caracteriza a la familia.

Su relevancia actual reside en que cubre una necesidad concreta poco atendida por los LLM generativos: tareas de clasificación, reranking, enrutamiento y evaluación con salida determinista y probabilística, evaluadas sobre un índice propio (T Decision Index) con 52 bancos de pruebas en ruso y 54 en inglés. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`), transformer; detalles internos no disponibles |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base se distribuye en precisión completa |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la arquitectura Qwen3.5, un transformer, con 2,72 mil millones de parámetros totales. Esta variante concreta es una cuantización FP8 del modelo base `t-tech/T-Decision-1-2B`, por lo que hereda su arquitectura y entrenamiento; el proceso de cuantización a FP8 reduce el tamaño de los pesos a 5,5 GB en el repositorio.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El modelo está etiquetado como `decision-model`, `classification`, `reranking` y `vision`, lo que sugiere capacidades multimodales, aunque la model card no detalla el componente de visión.

## Capacidades

- Selección de opción: dado un contexto y una pregunta con varias alternativas, el modelo elige la opción correcta.
- Respuesta sí/no con probabilidad: emite una decisión binaria acompañada de una probabilidad calibrada.
- Puntuación según rúbrica: evalúa una respuesta asignando una puntuación conforme a criterios definidos.
- Clasificación de texto: cubre categorías de emoción, sentimiento, toxicidad, temas sensibles, PII y tipo de instrucción, entre otras.
- Reranking y relevancia: puntuación de pares consulta-documento para recuperación de información.
- Enrutamiento y clasificación de intenciones: útil para decidir qué herramienta o flujo activar.
- Evaluación de juicio y preferencias: comparación de respuestas y detección de posturas (stance).
- Capacidades de visión: el tag `vision` indica soporte multimodal, aunque no se detalla su alcance en la información disponible.
- Multilingüe limitado: ruso e inglés exclusivamente.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido en ruso e inglés: el modelo clasifica toxicidad, discurso de odio y temas sensibles (bancos ruHateSpeech, Multilingual Toxicity, Sensitive Topics), lo que permite filtrar comentarios en plataformas con audiencia rusa sin depender de un LLM generativo.
- Reranking en motores de búsqueda: con los bancos MIRACL y RuBQ, el modelo puntúa pares consulta-documento para reordenar resultados de recuperación, una tarea donde un modelo de 2,7B especializado supera en coste y latencia a un generativo grande.
- Enrutamiento de consultas en atención al cliente: clasifica la intención del usuario (bancos de clasificación de titulares y tipo de instrucción POLLUX) para dirigir cada conversación al departamento o herramienta adecuada.
- Evaluación automática de respuestas de otros modelos: la puntuación por rúbrica (POLLUX rubric rating) permite construir un juez automático que asigne notas a salidas generadas, útil en pipelines de evaluación continua.
- Análisis de sentimiento y emoción en reseñas: los bancos Kinopoisk Sentiment, RuReviews, RuSentiTweet y BRIGHTER permiten monitorizar opinión de producto o marca en ruso con salida probabilística.
- Detección de PII y datos sensibles: el banco PII token BIO facilita integrar el modelo en un pipeline de anonimización previo al almacenamiento de textos.
- Verificación factual y QA médico en ruso: bancos como DaNetQA, RuMedDaNet y RuMedSymptomRec permiten usar el modelo como componente de verificación sí/no en asistentes de dominio sanitario.
- Filtrado de seguridad en políticas: los bancos de safety and policy permiten implementar una capa de decisión binaria antes de que una petición llegue a un modelo generativo.

## Benchmarks y rendimiento

El autor publica el T Decision Index, con 52 bancos en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). La model card indica que las puntuaciones se expresan en escala 0-100, pero no incluye en la información disponible los valores numéricos obtenidos por este modelo ni comparaciones con alternativas.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 3 GB solo para pesos; con overhead de activaciones y KV cache, entre 4 y 6 GB para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090 y RTX 3090 son suficientes para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: vLLM y TGI para servidores con soporte FP8; llama.cpp y Ollama si se dispone de una conversión GGUF (no confirmada en la información disponible); Transformers con `torch_dtype` compatible con FP8.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-2B-FP8 | 2,72B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| T-Decision-1-2B (base) | 2,72B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| Alternativas de clasificación tipo encoder (p. ej. RuBERT, XLM-R) | 0,1-0,5B | 512 tokens típicamente | multilingüe | variable | Clasificación supervisada por tarea |
| LLM generativos pequeños (p. ej. Qwen3-1.7B) | ~1,7B | 32k típicamente | multilingüe | variable | Generación y razonamiento general |

La comparación con encoders clásicos es favorable en versatilidad (un solo modelo cubre decenas de tareas frente a un checkpoint por tarea), aunque no hay datos públicos de rendimiento que permitan cuantificar la diferencia. Frente a LLM generativos del mismo tamaño, T-Decision-1 ofrece salida estructurada y probabilística, pero carece de generación libre de texto.

## Limitaciones y advertencias

- Cobertura lingüística restringida a ruso e inglés; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en la selección de opciones cuando el contexto es ambiguo o insuficiente; la salida probabilística debe calibrarse por dominio antes de usarse como umbral de decisión.
- Sesgos potenciales heredados de los datasets de evaluación y entrenamiento (redes sociales, reseñas, medios rusos), que pueden no representar a todos los usuarios.
- La model card advierte explícitamente que el despliegue industrial o comercial es responsabilidad de quien lo integra y que se requiere supervisión y entrenamiento adicional para cumplir estándares éticos y de seguridad.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no impone restricciones de campo de uso.
- La cuantización FP8 puede degradar ligeramente la calibración de las probabilidades respecto al modelo base; conviene validar en el dominio objetivo.
- No se documentan limitaciones de contexto porque la longitud de contexto no está disponible en la información proporcionada.
- El soporte de visión está etiquetado pero no documentado; no debe asumirse su funcionamiento sin validación previa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/t-tech/T-Decision-1-2B-FP8)
- [Modelo base T-Decision-1-2B](https://huggingface.co/t-tech/T-Decision-1-2B)
- [BRIGHTER emotion categories](https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories)
- [BRIGHTER emotion intensities](https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities)
- [CEDR](https://github.com/sag111/CEDR)
- [Russian SuperGLUE (DaNetQA, MuSeRC, RCB, RUSSE)](https://huggingface.co/datasets/RussianNLP/russian_super_glue)
- [GeoReview](https://github.com/yandex/geo-reviews-dataset-2023)
- [Global PIQA nonparallel](https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel)
- [GOAT](https://github.com/deepvk/goat)
- [Headline Classification](https://huggingface.co/datasets/ai-forever/headline-classification)
- [Inappropriate Sensitive Topics](https://github.com/s-nlp/inappropriate-sensitive-topics)
- [INCLUDE Russian](https://huggingface.co/datasets/CohereLabs/include-base-44)
- [Kinopoisk Sentiment](https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification)
- [LegalBench-RU](https://huggingface.co/datasets/AlsKozlov/legalbench-ru)
- [LIBRA](https://github.com/ai-forever/LIBRA)
- [MIRACL](https://huggingface.co/datasets/miracl/miracl)
- [Jigsaw Multilingual Toxic Comment Classification](https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification)
- [NSFW Russian benchmark](https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark)
- [Ru Paraphraser](https://huggingface.co/datasets/merionum/ru_paraphraser)
- [PII benchmark](https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark)
- [POLLUX instructions](https://huggingface.co/datasets/ai-forever/POLLUX-instructions)
- [POLLUX](https://github.com/ai-forever/POLLUX)
- [RuArg](https://github.com/dialogue-evaluation/RuArg)
- [RuBLiMP](https://github.com/RussianNLP/RuBLiMP)
- [RuBQ](https://github.com/vladislavneon/RuBQ)
- [RuCoLA](https://huggingface.co/datasets/RussianNLP/rucola)
- [ruEthics (MERA)](https://mera.a-ai.ru/en/text/tasks/4)
- [ruHateSpeech (MERA)](https://mera.a-ai.ru/en/text/tasks/10)
- [RuFacts](https://huggingface.co/datasets/akozlova/RuFacts)
- [RuMedBench](https://github.com/sberbank-ai-lab/RuMedBench)
- [RuReviews](https://huggingface.co/datasets/ai-forever/ru-reviews-classification)
- [RuSciBench GRNTI](https://huggingface.co/datasets/ai-forever/ru-scibench-grnti-classification)
- [RuSciBench OECD](https://huggingface.co/datasets/ai-forever/ru-scibench-oecd-classification)
- [RusConTextBench](https://huggingface.co/datasets/askatasuna/RusConTextBenchBench)
- [RuSentiTweet](https://github.com/sismetanin/rusentitweet)
- [RuSentNE](https://github.com/dialogue-evaluation/RuSentNE-evaluation)
- [RuSPUTMed](https://huggingface.co/datasets/helling100/sentiment-pragmatic-med-ru)
- [RuStance](https://github.com/nikitml/rustance)
- [RuTaR](https://dialogue-conf.org/wp-content/uploads/2025/04/AlibekovAetal.075.pdf)
- [ruTXTAgroBench](https://huggingface.co/datasets/MERA-evaluation/ruTXTAgroBench)
- [ruTXTAquaBench](https://huggingface.co/datasets/MERA-evaluation/ruTXTAquaBench)
- [ruTXTMedQFundamental](https://huggingface.co/datasets/MERA-evaluation/ruTXTMedQFundamental)
- [SentiRuEval-2016](https://github.com/mokoron/sentirueval)
