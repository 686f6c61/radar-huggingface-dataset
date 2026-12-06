# t-tech/T-Decision-1-27B

## Resumen

T-Decision-1-27B es un modelo de decisión especializado, desarrollado por t-tech, que parte del modelo base Qwen/Qwen3.8-27B mediante ajuste fino. No es un modelo generativo de propósito general, sino un modelo orientado a tareas de clasificación, selección de opciones, respuesta sí/no con probabilidad y puntuación de respuestas según rúbricas. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, lo que facilita su integración en pipelines de decisión estructurada.

El modelo está diseñado para ruso e inglés y cubre un espectro amplio de dominios: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y políticas. Incorpora capacidades multimodales (visión), salida estructurada tipada, calibración y atención bidireccional, lo que lo hace adecuado para tareas de enrutamiento, selección de herramientas y reranking.

Con 27.356.728.560 parámetros (~27,4 mil millones) en precisión bf16, licencia Apache 2.0 y compatibilidad con motores de inferencia como vLLM y SGLang, el modelo se posiciona como una alternativa especializada frente a modelos generativos de tamaño similar para tareas donde se requiere una decisión tipada y calibrada en lugar de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B, con atención bidireccional para tareas de decisión |
| Parámetros totales | 27.356.728.560 (~27,4 mil millones) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (referenciado en tags); no se detallan otras cuantizaciones |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B mediante ajuste fino (finetune), según la relación declarada en la model card. La arquitectura es de tipo transformer, con una innovación destacable: el uso de atención bidireccional, orientada a tareas de decisión y clasificación donde la representación completa del contexto es relevante, en lugar de la generación autorregresiva pura. Incorpora además capacidades multimodales (visión) y salida estructurada tipada (image-text-to-typed-output).

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los tags mencionan calibración, enrutamiento y selección de herramientas como áreas de especialización, lo que sugiere un entrenamiento orientado a producir probabilidades calibradas y decisiones estructuradas. No se dispone de más detalles sobre el proceso de entrenamiento en la información proporcionada.

## Capacidades

- Clasificación y selección de opciones entre un conjunto de candidatos.
- Respuesta sí/no con probabilidad calibrada.
- Puntuación de respuestas según rúbricas.
- Reranking de pares (relevancia y recuperación).
- Enrutamiento y selección de herramientas (tool-selection).
- Salida estructurada tipada (structured-output, image-text-to-typed-output).
- Capacidades multimodales: procesamiento de imagen y texto.
- Soporte de atención bidireccional para tareas de decisión.
- Capacidades multilingües limitadas a ruso e inglés.
- Integración con motores de inferencia vLLM y SGLang.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo selecciona la opción o categoría adecuada entre un conjunto predefinido, gracias a su capacidad de clasificación y calibración.
- Selección de herramientas en agentes: dado un contexto y una lista de herramientas disponibles, el modelo elige la más adecuada, lo que resulta útil en pipelines de function calling.
- Reranking en sistemas de recuperación: puntúa pares consulta-documento para reordenar resultados de búsqueda, apoyándose en sus capacidades de retrieval y relevance.
- Moderación de contenido: clasifica textos según políticas de seguridad y detecta temas sensibles o inapropiados, con salida tipada y calibrada.
- Evaluación automática de respuestas: puntúa respuestas generadas por otros modelos según rúbricas, útil en pipelines de evaluación y control de calidad.
- Análisis de sentimiento y postura: clasifica emociones, intensidades y posturas en textos rusos e ingleses, con soporte para múltiples bancos de evaluación.
- Procesamiento multimodal de documentos: extrae decisiones tipadas a partir de imágenes y texto combinados, por ejemplo en la clasificación de formularios o capturas.

## Benchmarks y rendimiento

La model card describe el "T Decision Index", con 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y políticas). Sin embargo, no se proporcionan en la información disponible los resultados numéricos de estos benchmarks ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54,7 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU consumer en paralelo.
- No cabe en una única GPU consumer convencional (RTX 4090 con 24 GB) en bf16; requeriría cuantización o sharding, no documentado en la información disponible.
- Opciones de despliegue: vLLM y SGLang (referenciados en los tags); no se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| T-Decision-1-27B | ~27,4 B | no disponible | Apache 2.0 | Decisión, clasificación, reranking, multimodal |
| Qwen/Qwen3.8-27B (base) | ~27 B | no disponible | no disponible | Generación de propósito general |
| Otros modelos de decisión de la familia T-Decision | 5 tamaños (no detallados) | no disponible | Apache 2.0 | Mismo formato de entrada/salida |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tareas de decisión y clasificación; no está pensado como generador de texto libre de propósito general.
- Idiomas limitados a ruso e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- No se detalla la longitud de contexto soportada, lo que limita la planificación de despliegues con contextos largos.
- Riesgo de alucinación y de calibración imperfecta en las probabilidades, especialmente fuera de los dominios cubiertos por los bancos de evaluación.
- La model card advierte que los usuarios son responsables de cualquier entrenamiento adicional y supervisión para garantizar estándares éticos y de seguridad aceptables.
- La responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae enteramente en quien lo despliega.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia más allá de Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de evaluación CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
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
- PII benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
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
