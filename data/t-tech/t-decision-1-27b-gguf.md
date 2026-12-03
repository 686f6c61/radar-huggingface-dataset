# t-tech/T-Decision-1-27B-GGUF

## Resumen

T-Decision-1 es una familia de modelos de decisión desarrollada por t-tech, orientada a tareas de clasificación, selección de opciones, respuesta sí/no con probabilidad y puntuación de respuestas según rúbricas, con soporte para ruso e inglés. El modelo que nos ocupa, T-Decision-1-27B-GGUF, es la versión cuantizada en formato GGUF del modelo base t-tech/T-Decision-1-27B, con 26.895.998.464 parámetros totales (aproximadamente 27B) y un tamaño de repositorio de 93,4 GB.

A diferencia de un modelo generativo conversacional al uso, el modelo está diseñado como un motor de decisión: recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una probabilidad para preguntas binarias o una puntuación según una rúbrica. Esta especialización lo hace relevante para pipelines de enrutamiento, reranking, moderación y evaluación automática, donde se necesita una salida estructurada y consistente más que texto libre.

La familia T-Decision-1 comparte el mismo formato de entrada y salida en cinco tamaños distintos, lo que facilita intercambiar modelos según los requisitos de latencia y coste. La versión GGUF está pensada para despliegue en entornos con llama.cpp y herramientas compatibles, con licencia Apache 2.0 y soporte declarado de ruso e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión; sin detalles de arquitectura en la información proporcionada) |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. La model card lo describe como un modelo de decisión con un formato de entrada y salida común a toda la familia (contexto más una o varias preguntas, con salida de opción, probabilidad o puntuación de rúbrica). No se especifica si emplea un transformer denso, una variante MoE u otra arquitectura, ni se detallan mecanismos de atención o innovaciones de decodificación.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La evaluación se organiza mediante el denominado T Decision Index, con 52 bancos de benchmarks para ruso y 54 para inglés, agrupados en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. Los bancos emplean fuentes públicas documentadas, como BRIGHTER, CEDR, DaNetQA, RuMedBench, RuSciBench, MIRACL o GOAT, entre otras. La versión GGUF incluye la etiqueta `imatrix`, lo que sugiere el uso de importancia matricial para la cuantización.

## Capacidades

- Clasificación y enrutamiento: selección de una opción entre varias candidatas a partir de un contexto dado.
- Preguntas binarias con probabilidad: respuestas sí/no acompañadas de una probabilidad calibrada.
- Puntuación por rúbrica: evaluación de respuestas según criterios definidos.
- Reranking y relevancia: ordenación de pares consulta-documento o candidatos de recuperación.
- Análisis de afecto y postura: emoción, intensidad, sentimiento y stance.
- Detección de contenido sensible: toxicidad, contenido inapropiado, NSFW y PII.
- Capacidades de visión: la etiqueta `vision` aparece en el repositorio, aunque no se detalla su alcance.
- Soporte multilingüe limitado a ruso e inglés.
- Formato conversacional y compatibilidad con endpoints.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en asistentes virtuales: el modelo puede clasificar la intención del usuario y dirigirla al módulo o agente adecuado, aprovechando su entrenamiento específico en tareas de routing y clasificación.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados, el modelo puntúa la relevancia de cada par consulta-documento para reordenar los resultados antes de pasarlos al generador.
- Moderación de contenido en plataformas en ruso e inglés: clasificación de toxicidad, contenido inapropiado y NSFW, con salidas binarias o probabilísticas que facilitan umbrales configurables.
- Evaluación automática de respuestas: puntuación por rúbrica de salidas de otros modelos o de agentes humanos, útil en sistemas de control de calidad y evaluación continua.
- Análisis de opinión y sentimiento en redes sociales: clasificación de emoción, intensidad y stance en textos rusos e ingleses, apoyándose en los bancos de evaluación del T Decision Index.
- Detección de PII y datos sensibles: identificación de entidades personales en flujos de datos antes de su almacenamiento o procesamiento posterior.
- Filtrado y clasificación documental: etiquetado de documentos legales, médicos o científicos en ruso mediante categorías predefinidas (por ejemplo, RuSciBench o LegalBench-RU).
- Decisión binaria en pipelines de negocio: aprobación/rechazo automatizado con probabilidad asociada, integrable en sistemas de decisión existentes.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe la existencia del T Decision Index con 52 bancos para ruso y 54 para inglés y una escala de 0 a 100, pero no incluye las puntuaciones obtenidas por el modelo. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~27B parámetros, una cuantización Q4 requiere aproximadamente 16-18 GB de VRAM; Q5 en torno a 20-22 GB; Q8 alrededor de 29-30 GB; FP16 en torno a 54 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para FP16; RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 (24 GB) en las mismas condiciones.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con cuantizaciones más agresivas (Q3 o inferiores), con posible pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio indica compatibilidad con endpoints. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión con el mismo formato de entrada/salida en la documentación proporcionada. La familia T-Decision-1 incluye cinco tamaños, pero no se detallan sus parámetros ni sus resultados, por lo que no es posible establecer una comparativa numérica fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| T-Decision-1-27B-GGUF | ~27B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- No se han publicado métricas de benchmarks, por lo que la calidad real frente a alternativas no puede verificarse de forma independiente.
- Riesgo de alucinación y de calibración deficiente en las probabilidades de salida, especialmente fuera de los dominios cubiertos por el T Decision Index.
- La model card advierte explícitamente de que los usuarios son responsables del entrenamiento adicional y la supervisión necesarios para cumplir estándares éticos y de seguridad, y de que la responsabilidad de su integración en soluciones industriales o comerciales recae en quien lo despliega.
- Posibles sesgos derivados de los datasets de evaluación y entrenamiento (por ejemplo, en moderación de toxicidad o análisis de sentimiento), no cuantificados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- La cuantización GGUF puede degradar ligeramente la calidad respecto al modelo base en FP16; no se especifican las variantes concretas publicadas.
- No se documenta soporte de tool calling ni de modo de razonamiento explícito, lo que limita su uso como agente autónomo.
- El tamaño del repositorio (93,4 GB) implica requisitos de almacenamiento considerables y tiempos de descarga elevados.

## Enlaces

- [Hugging Face: t-tech/T-Decision-1-27B-GGUF](https://huggingface.co/t-tech/T-Decision-1-27B-GGUF)
- [Modelo base: t-tech/T-Decision-1-27B](https://huggingface.co/t-tech/T-Decision-1-27B)
- [BRIGHTER emotion categories](https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories)
- [BRIGHTER emotion intensities](https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities)
- [CEDR](https://github.com/sag111/CEDR)
- [Russian SuperGLUE](https://huggingface.co/datasets/RussianNLP/russian_super_glue)
- [GeoReviews Dataset 2023](https://github.com/yandex/geo-reviews-dataset-2023)
- [Global PIQA](https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel)
- [GOAT](https://github.com/deepvk/goat)
- [Headline Classification](https://huggingface.co/datasets/ai-forever/headline-classification)
- [Inappropriate Sensitive Topics](https://github.com/s-nlp/inappropriate-sensitive-topics)
- [INCLUDE](https://huggingface.co/datasets/CohereLabs/include-base-44)
- [Kinopoisk Sentiment](https://huggingface.co/datasets/ai-forever/kinopoisk-sentiment-classification)
- [LegalBench-RU](https://huggingface.co/datasets/AlsKozlov/legalbench-ru)
- [LIBRA](https://github.com/ai-forever/LIBRA)
- [MIRACL](https://huggingface.co/datasets/miracl/miracl)
- [Jigsaw Multilingual Toxic Comment Classification](https://www.kaggle.com/c/jigsaw-multilingual-toxic-comment-classification)
- [NSFW Benchmark](https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark)
- [Ru Paraphraser](https://huggingface.co/datasets/merionum/ru_paraphraser)
- [PII Benchmark](https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark)
- [POLLUX Instructions](https://huggingface.co/datasets/ai-forever/POLLUX-instructions)
- [POLLUX](https://github.com/ai-forever/POLLUX)
- [RuArg](https://github.com/dialogue-evaluation/RuArg)
- [RuBLiMP](https://github.com/RussianNLP/RuBLiMP)
- [RuBQ](https://github.com/vladislavneon/RuBQ)
- [RuCoLA](https://huggingface.co/datasets/RussianNLP/rucola)
- [MERA ruEthics](https://mera.a-ai.ru/en/text/tasks/4)
- [MERA ruHateSpeech](https://mera.a-ai.ru/en/text/tasks/10)
- [RuFacts](https://huggingface.co/datasets/akozlova/RuFacts)
- [RuMedBench](https://github.com/sberbank-ai-lab/RuMedBench)
- [RuReviews Classification](https://huggingface.co/datasets/ai-forever/ru-reviews-classification)
- [RuSciBench GRNTI](https://huggingface.co/datasets/ai-forever/ru-scibench-grnti-classification)
- [RuSciBench OECD](https://huggingface.co/datasets/ai-forever/ru-scibench-oecd-classification)
- [RusConTextBench](https://huggingface.co/datasets/askatasuna/RusConTextBench)
- [RuSentiTweet](https://github.com/sismetanin/rusentitweet)
- [RuSentNE](https://github.com/dialogue-evaluation/RuSentNE-evaluation)
- [RuSPUTMed](https://huggingface.co/datasets/helling100/sentiment-pragmatic-med-ru)
- [RuStance](https://github.com/nikitml/rustance)
- [RuTaR](https://dialogue-conf.org/wp-content/uploads/2025/04/AlibekovAetal.075.pdf)
- [ruTXTAgroBench](https://huggingface.co/datasets/MERA-evaluation/ruTXTAgroBench)
- [ruTXTAquaBench](https://huggingface.co/datasets/MERA-evaluation/ruTXTAquaBench)
- [ruTXTMedQFundamental](https://huggingface.co/datasets/MERA-evaluation/ruTXTMedQFundamental)
- [SentiRuEval-2016](https://github.com/mokoron/sentirueval)
