# ruslan137/lora-t-decision-27b-v1

## Resumen

T-Decision-1 es una familia de modelos de decisión para ruso e inglés desarrollada por el usuario ruslan137, publicada como un fine-tuning del modelo base Qwen/Qwen3.8-27B. A diferencia de un modelo generativo convencional, el modelo recibe un contexto junto con una o varias preguntas y devuelve una salida estructurada: selecciona una opción, responde sí/no con una probabilidad o puntúa una respuesta según una rúbrica. La model card indica que la familia está compuesta por cinco tamaños que comparten el mismo formato de entrada y salida, aunque esta ficha corresponde a la variante de 27B publicada con el identificador lora-t-decision-27b-v1.

El modelo está orientado a tareas de clasificación, reranking, enrutamiento (routing), selección de herramientas, calibración y salida estructurada, con soporte multimodal de imagen y texto hacia salida tipada. Entre sus etiquetas figuran atención bidireccional, bf16, sglang y vllm, lo que sugiere un enfoque de inferencia orientado a servidores de alto rendimiento. La licencia es Apache 2.0 y el repositorio ocupa 55,2 GB en formato safetensors.

Su relevancia actual radica en que propone un formato unificado de decisión para tareas que normalmente se resuelven con clasificadores separados o con prompts generativos poco calibrados, cubriendo 52 bancos de evaluación en ruso y 54 en inglés según el índice T Decision Index del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B con atención bidireccional (según etiquetas de la model card) |
| Parametros totales | No disponible de forma verificada; el identificador sugiere 27B, pero el recuento de parámetros no está verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La model card describe el modelo como un fine-tuning de Qwen/Qwen3.8-27B (relación `finetune`), con etiquetas que apuntan a atención bidireccional, salida estructurada y capacidades multimodales de imagen y texto hacia salida tipada. El identificador del repositorio incluye el prefijo `lora-t`, lo que sugiere un ajuste mediante LoRA, aunque la model card no detalla el método de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo etapas de RLHF o DPO.

El autor presenta el modelo como parte de una familia T-Decision-1 de cinco tamaños con un formato de entrada y salida común: contexto más una o varias preguntas, con respuesta en forma de opción seleccionada, probabilidad sí/no o puntuación según rúbrica. No se dispone de información sobre innovaciones técnicas concretas como decodificación especulativa, atención lineal u otras optimizaciones de inferencia más allá de las etiquetas que mencionan sglang y vllm.

## Capacidades

- Clasificación de texto y selección de opciones entre candidatos.
- Respuestas sí/no con probabilidad asociada, orientadas a calibración.
- Puntuación de respuestas según rúbrica (rubric rating).
- Reranking de pares de documentos o respuestas.
- Enrutamiento (routing) y selección de herramientas (tool-selection).
- Salida estructurada y tipada (structured-output, image-text-to-typed-output).
- Capacidades multimodales de imagen y texto.
- Soporte de ruso e inglés.
- Atención bidireccional, según las etiquetas de la model card.

## Casos de uso

- Enrutamiento de consultas en asistentes virtuales: el modelo recibe la consulta del usuario y un conjunto de herramientas o intents disponibles, y selecciona la opción más adecuada con una probabilidad asociada, lo que permite construir pipelines de tool-selection con umbrales de confianza.
- Moderación de contenido en ruso e inglés: clasificación de toxicidad, NSFW, temas sensibles e inapropiados, apoyándose en los bancos de evaluación que el autor incluye en su índice (Multilingual Toxicity Russian, NSFW Russian, Inappropriateness).
- Reranking en pipelines de recuperación (RAG): puntuación de pares consulta-documento para reordenar resultados de un recuperador inicial, con soporte para pares juzgados como los de MIRACL Russian.
- Evaluación automática de respuestas generadas: puntuación según rúbrica (rubric rating) para comparar salidas de modelos o respuestas de agentes en tareas de QA y diálogo.
- Análisis de sentimiento y emociones en reseñas: clasificación de reseñas de productos, películas o servicios (Kinopoisk Sentiment, RuReviews, BRIGHTER emotion categories) con salida estructurada.
- Detección de PII y anonimización: clasificación token a token en formato BIO para identificar datos personales en textos en ruso, según el banco PII token BIO incluido en el índice.
- Clasificación de documentos legales, científicos o médicos: categorización en dominios como LegalBench-RU, RuSciBench (GRNTI, OECD) o RuMedBench, con salida tipada y calibrada.
- Decisión multimodal imagen-texto: selección de opciones o puntuación de respuestas cuando la entrada combina una imagen y texto, gracias a las etiquetas de multimodalidad y salida tipada.

## Benchmarks y rendimiento

La model card menciona el T Decision Index, con 52 bancos en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, no se publican puntuaciones numéricas del modelo en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 55,2 GB en bf16, lo que sugiere que la carga completa en bf16 requiere del orden de 55 GB de VRAM, aunque el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, encajaría en GPU de 80 GB (A100, H100) en bf16; en consumer GPU requeriría cuantización, no documentada.
- Opciones de despliegue: la model card menciona sglang y vllm como etiquetas, lo que indica soporte previsto para esos servidores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base declarado es Qwen/Qwen3.8-27B, pero no se han publicado métricas que permitan comparar el fine-tuning con alternativas de la misma categoría (modelos de decisión o clasificadores de ruso e inglés).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| T-Decision-1 (27B, este modelo) | No verificado (sugiere 27B) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de decisión | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card advierte explícitamente que los usuarios deben extremar la precaución y son responsables del entrenamiento y supervisión adicionales necesarios para que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae íntegramente en quien lo despliega.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir del identificador.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá del soporte declarado de ruso e inglés.
- No se detalla la longitud máxima de contexto, lo que impide planificar escenarios de contexto largo.
- No se documentan métodos de cuantización ni formatos GGUF, lo que limita el despliegue en hardware consumer sin trabajo adicional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de responsabilidad del autor trasladan al desplegador la carga de seguridad y cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ruslan137/lora-t-decision-27b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
