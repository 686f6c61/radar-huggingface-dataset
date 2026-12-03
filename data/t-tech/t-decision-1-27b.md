# t-tech/T-Decision-1-27B

## Resumen

T-Decision-1-27B es un modelo de decisión desarrollado por t-tech, un fine-tune del modelo base Qwen/Qwen3.8-27B orientado específicamente a tareas de clasificación, selección de opciones, respuesta sí/no con probabilidad y puntuación de respuestas según rúbricas. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, lo que facilita la sustitución entre variantes según los requisitos de despliegue. El modelo está diseñado para ruso e inglés y combina capacidades de texto y visión.

El modelo resuelve el problema de convertir un LLM generativo en un componente de decisión determinista y evaluable: dado un contexto y una o varias preguntas, devuelve una opción seleccionada, una probabilidad o una puntuación. Esto lo hace adecuado para pipelines de enrutamiento, reranking, moderación y evaluación automática, donde se necesita una salida estructurada y comparable en lugar de texto libre.

Con 27.356.728.560 parámetros totales (aproximadamente 27,4 mil millones), un repositorio de 54,7 GB en safetensors y licencia Apache 2.0, el modelo es relevante ahora porque ofrece una alternativa abierta y comercialmente permisiva para tareas de decisión en ruso, un ecosistema con menos opciones de modelos grandes que el inglés. Su publicación en noviembre de 2026 y su base en Qwen3.8 lo sitúan en la estela de los modelos Qwen recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.8-27B), con soporte de visión |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.8-27B, según la relación `base_model_relation: finetune` declarada en la model card. La arquitectura subyacente es un transformer de la familia Qwen3.8, con 27,4 mil millones de parámetros y capacidades multimodales (la etiqueta `vision` aparece entre los tags). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tune ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura sino en la interfaz: el modelo se ha especializado para producir salidas de decisión (selección de opción, sí/no con probabilidad, puntuación por rúbrica) en un formato común compartido por las cinco variantes de la familia. La evaluación se realiza mediante el T Decision Index, que agrupa 52 bancos de pruebas en ruso y 54 en inglés en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. No se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y selección de opciones: dado un contexto y una lista de opciones, el modelo elige la más adecuada.
- Respuesta sí/no con probabilidad asociada, útil para filtros binarios y verificaciones.
- Puntuación de respuestas según rúbrica, orientada a evaluación automática y ranking.
- Reranking de pares contexto-respuesta (etiqueta `reranking`).
- Procesamiento de texto en ruso e inglés.
- Capacidades de visión (etiqueta `vision`), aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar la intención de un mensaje entrante y dirigirlo al departamento o flujo adecuado, usando su capacidad de selección de opciones sobre un contexto conversacional.
- Moderación de contenido en ruso: con bancos de evaluación como Inappropriateness, Sensitive Topics y Multilingual Toxicity Russian, el modelo puede puntuar mensajes y aplicar umbrales de probabilidad para bloquear o revisar.
- Reranking en motores de búsqueda y RAG: dado un par consulta-documento, el modelo puntúa la relevancia, mejorando la precisión de la recuperación en pipelines de generación aumentada.
- Evaluación automática de respuestas de otros LLM: el modelo puede actuar como juez con rúbrica, asignando puntuaciones comparables en lugar de generar texto libre.
- Análisis de sentimiento y postura en redes sociales: clasificación de tuits y reseñas (RuSentiTweet, RuReviews, RuStance) para monitorización de opinión pública.
- Clasificación de documentos legales y médicos: con bancos como LegalBench-RU, RuMedDaNet y RuMedSymptomRec, el modelo puede etiquetar documentos o seleccionar diagnósticos candidatos en flujos de triaje.
- Detección de PII y datos sensibles: el modelo puede clasificar tokens o segmentos como información personal identificable (PII token BIO) para anonimización previa a almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el T Decision Index (52 bancos en ruso, 54 en inglés, escala 0-100) y lista las fuentes de cada banco, pero no incluye las puntuaciones obtenidas por el modelo ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- GPU recomendadas para fp16: A100 80GB, H100 80GB, o múltiples GPU de menor capacidad con tensor parallelism.
- Cuantización: no se han publicado tipos de cuantización oficiales; para caber en GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) sería necesario cuantizar a 4 bits o inferior, lo que no está documentado por el autor.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-27B | 27,4B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking, visión |
| Qwen/Qwen3.8-27B (base) | 27B (aprox.) | no disponible | multilingüe | no disponible | Generación general |
| Alternativas de clasificación en ruso | no disponible | no disponible | ru | varía | Clasificación específica |

No se dispone de datos de rendimiento comparativo entre T-Decision-1-27B y otras alternativas. La comparación con el modelo base Qwen3.8-27B es relevante porque T-Decision-1 es un fine-tune del mismo, pero no se han publicado métricas que cuantifiquen la mejora en tareas de decisión.

## Limitaciones y advertencias

- El autor advierte explícitamente que los usuarios son responsables de la formación adicional y supervisión necesarias para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quienes lo despliegan.
- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse sobre datos rusos e ingleses, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no cuantificado; como modelo generativo subyacente, existe riesgo en tareas abiertas, aunque el formato de decisión acotado lo reduce.
- Limitaciones de idioma: solo se declaran ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Limitaciones de contexto: la longitud máxima de contexto no se especifica, lo que impide planificar despliegues con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener sus propias condiciones que conviene verificar.
- No se documentan tipos de cuantización ni formatos GGUF, lo que limita el despliegue en hardware de consumo sin trabajo adicional de conversión.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de evaluación CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GOAT benchmark: https://github.com/deepvk/goat
- LIBRA: https://github.com/ai-forever/LIBRA
- POLLUX: https://github.com/ai-forever/POLLUX
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- RuSentNE: https://github.com/dialogue-evaluation/RuSentNE-evaluation
- RuArg: https://github.com/dialogue-evaluation/RuArg
- RuStance: https://github.com/nikitml/rustance
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- INCLUDE: https://huggingface.co/datasets/CohereLabs/include-base-44
