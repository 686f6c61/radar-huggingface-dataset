# t-tech/T-Decision-1-27B-FP8

## Resumen

T-Decision-1-27B-FP8 es la variante cuantizada en FP8 del modelo T-Decision-1-27B, desarrollado por t-tech. Se trata de un modelo de decisión (decision model) orientado a tareas de clasificación, reranking y selección de opciones sobre un contexto dado, con soporte declarado para ruso e inglés. El modelo acepta un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada o una puntuación según una rúbrica. Según la model card, la familia T-Decision-1 agrupa cinco tamanos que comparten el mismo formato de entrada y salida, lo que facilita sustituir unos por otros según requisitos de coste y latencia.

El modelo base tiene 27.356.728.560 parámetros (aproximadamente 27,36 mil millones) según los pesos en safetensors, y esta variante FP8 ocupa 35,9 GB en el repositorio. La arquitectura declarada en los tags es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento. La licencia es Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribución.

La relevancia de esta ficha radica en que T-Decision-1 se posiciona no como un modelo generativo generalista, sino como un componente especializado para tomar decisiones estructuradas: enrutamiento, clasificación, evaluación de relevancia, juicio sobre respuestas y políticas de seguridad. La cuantización FP8 reduce el coste de despliegue frente al modelo base en BF16, manteniendo el mismo formato de E/S, lo que lo hace atractivo para pipelines de producción que necesitan muchas evaluaciones por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tags del repositorio); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base se distribuye presumiblemente en BF16, no confirmado |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del tag `qwen3_5`, que apunta a una base de la familia Qwen 3.5. No se especifica si se trata de un transformer denso, MoE o híbrido, ni el número de capas, dimensión oculta o cabezas de atención. Tampoco se documenta la longitud de contexto nativa, un dato relevante para tareas de reranking y clasificación sobre documentos largos.

En cuanto al entrenamiento, la model card no proporciona el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o fine-tuning supervisado específico para decisión. La evaluación se organiza mediante el llamado T Decision Index, con 52 bancos de pruebas en ruso y 54 en inglés, agrupados en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. Esta estructura sugiere un entrenamiento orientado a múltiples tipos de decisión más que a generación libre de texto.

## Capacidades

- Selección de opción: dado un contexto y una pregunta con opciones, el modelo elige una de ellas.
- Respuesta sí/no con probabilidad: devuelve una decisión binaria acompañada de una probabilidad, útil para umbrales configurables.
- Puntuación por rúbrica: evalúa una respuesta según criterios definidos, orientado a juicio automático y evaluación de calidad.
- Clasificación: cubre categorías de emoción, toxicidad, sentimiento, temas sensibles, PII y clasificación de titulares, entre otras.
- Reranking y relevancia: evaluación de pares pregunta-documento y ordenación de candidatos.
- Enrutamiento y selección de herramientas: los bancos de "tools and actions" sugieren capacidad para decidir qué acción o herramienta invocar.
- Análisis de postura y afecto: detección de stance, emoción e intensidad emocional.
- Seguridad y política: evaluación de contenido inapropiado, NSFW y cumplimiento de políticas.
- Multilingüe limitado: ruso e inglés declarados; no se documentan otros idiomas.
- Visión: el tag `vision` aparece en el repositorio, pero la model card no detalla capacidades multimodales; tratar como no confirmado.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y un conjunto de intenciones o departamentos, y selecciona la opción correcta. Es adecuado porque su formato de salida está diseñado precisamente para selección entre opciones con contexto.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados y la pregunta del usuario, puntúa la relevancia de cada par y reordena los resultados antes de pasarlos al modelo generador. Los bancos de "retrieval and relevance" del T Decision Index respaldan esta función.
- Moderación de contenido en ruso e inglés: clasificación de toxicidad, NSFW, temas sensibles y contenido inapropiado, con salida binaria o probabilística que permite fijar umbrales por política.
- Evaluación automática de respuestas de otros modelos: uso de rúbricas para puntuar calidad, utilidad o cumplimiento de instrucciones en pipelines de evaluación continua, reduciendo la dependencia de anotadores humanos.
- Análisis de sentimiento y postura en redes sociales: clasificación de emoción, intensidad y stance sobre textos en ruso, con bancos como RuSentiTweet, RuStance o BRIGHTER como referencia de dominio.
- Extracción y clasificación de PII: detección de datos personales en texto (formato BIO según el banco PII token BIO) para cumplimiento de privacidad antes de almacenar o procesar documentos.
- Selección de herramienta en agentes: dado el estado de una conversación y un catálogo de funciones disponibles, el modelo decide qué acción ejecutar, lo que encaja con el grupo "tools and actions" de su evaluación.
- Clasificación documental en dominios regulados: categorización de documentos legales, médicos o científicos (LegalBench-RU, RuMedBench, RuSciBench) cuando se requiere una decisión estructurada y auditable.

## Benchmarks y rendimiento

La model card describe el T Decision Index con 52 bancos en ruso y 54 en inglés, pero no incluye en la información proporcionada los resultados numéricos obtenidos por el modelo en dichos bancos ni comparaciones con otros modelos. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 28-30 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 40 GB para contexto moderado y 80 GB para contextos largos o lotes grandes.
- GPU recomendadas: H100 80 GB, A100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para FP8 nativo. En GPUs sin soporte FP8 eficiente (por ejemplo, RTX 4090 con 24 GB), la variante FP8 no cabe completa y requeriría offloading o una cuantización adicional.
- Consumer GPU: no cabe en GPUs de 24 GB o menos en FP8 sin offloading. Una cuantización GGUF Q4 o Q5 sería necesaria para RTX 4090/3090, pero no se distribuye en la información disponible.
- Opciones de despliegue: vLLM y TGI son las opciones más naturales para FP8 en GPUs Hopper/Ada; llama.cpp y Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles. Al ser un modelo de 27 B en FP8, se espera un throughput inferior al de modelos 7-8 B, pero superior al del base en BF16; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-27B-FP8 | ~27,36 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| T-Decision-1-27B (base) | ~27,36 B | no disponible | ru, en | Apache 2.0 | Igual, en BF16 presumiblemente |
| Qwen3.5 (familia base) | variable | no disponible | multilingüe | según variante | Generación generalista |
| Modelos de reranking especializados (p. ej. bge-reranker) | típicamente < 1 B | variable | multilingüe | variable | Reranking puro |

La comparación con modelos de reranking pequeños es relevante porque T-Decision-1 es mucho mayor (27 B frente a cientos de millones de parámetros) y cubre más tipos de decisión, a costa de un despliegue más caro. No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer qué opción es mejor en cada caso.

## Limitaciones y advertencias

- Idiomas limitados: solo ruso e inglés declarados; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Ausencia de datos de entrenamiento: no se documenta el dataset, el número de tokens ni las etapas de alineación, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación en tareas de decisión: aunque el formato es estructurado, el modelo puede seleccionar opciones incorrectas o asignar probabilidades mal calibradas; se recomienda validación con conjuntos propios.
- Contexto desconocido: al no publicarse la longitud de contexto, no se puede garantizar el comportamiento en documentos largos sin pruebas previas.
- Capacidad de visión no confirmada: el tag `vision` aparece en el repositorio, pero la model card no describe el soporte multimodal; no asumir su funcionamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara que la responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega, incluyendo formación adicional y supervisión ética.
- Cuantización FP8: puede introducir degradación frente al modelo base en tareas sensibles a precisión; no se han publicado comparativas FP8 vs BF16 en la información disponible.
- Advertencia del autor: se recomienda cautela y responsabilidad adicional en el entrenamiento y supervisión para asegurar estándares éticos y de seguridad aceptables.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-27B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-27B
- Fuentes de benchmarks citadas en la model card (selección):
  - BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
  - CEDR: https://github.com/sag111/CEDR
  - Russian SuperGLUE (DaNetQA, MuSeRC, RCB, RUSSE): https://huggingface.co/datasets/RussianNLP/russian_super_glue
  - GOAT: https://github.com/deepvk/goat
  - LIBRA: https://github.com/ai-forever/LIBRA
  - MIRACL: https://huggingface.co/datasets/miracl/miracl
  - RuBQ: https://github.com/vladislavneon/RuBQ
  - RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
  - RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
  - MERA: https://mera.a-ai.ru/en/text/tasks/4
  - POLLUX: https://github.com/ai-forever/POLLUX
  - LegalBench-RU: https://huggingface.co/datasets/AlsKozlov/legalbench-ru
  - NSFW Russian: https://huggingface.co/datasets/redmadrobot-rnd/nsfw_benchmark
  - PII benchmark: https://huggingface.co/datasets/redmadrobot-rnd/pii_benchmark
