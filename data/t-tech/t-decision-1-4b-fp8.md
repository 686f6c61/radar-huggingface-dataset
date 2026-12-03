# t-tech/T-Decision-1-4B-FP8

## Resumen

T-Decision-1-4B-FP8 es la versión cuantizada en FP8 de T-Decision-1-4B, un modelo de decisión desarrollado por t-tech (T-Bank) para ruso e inglés. A diferencia de un modelo generativo convencional, está diseñado para recibir un contexto y una o varias preguntas y devolver una decisión estructurada: seleccionar una opción entre varias, responder sí/no con una probabilidad asociada o puntuar una respuesta según una rúbrica. La familia T-Decision-1 comparte formato de entrada y salida entre sus cinco tamanos.

El modelo se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5` en Hugging Face) y cuenta con 5.174.964.736 parámetros reales según los pesos en safetensors, pese a la denominación comercial "4B". Se distribuye con licencia Apache 2.0, lo que facilita su integración en productos comerciales, y está orientado a tareas de clasificación, reranking, enrutamiento y evaluación automática.

Su relevancia actual radica en que unifica bajo una sola interfaz tareas que normalmente requieren modelos separados (clasificador, reranker, juez LLM, detector de toxicidad), con un índice de evaluación propio de 52 bancos en ruso y 54 en inglés que cubre dominios como conocimiento, recuperación, seguridad, emoción y preferencias. La variante FP8 reduce el peso del repositorio a 9,1 GB, lo que abarata el despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag `qwen3_5`) |
| Parámetros totales | 5.174.964.736 (≈5,17 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (esta variante); el modelo base se distribuye en precisión completa |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de la familia Qwen3.5 y que la variante aquí descrita es una cuantización FP8 del modelo base t-tech/T-Decision-1-4B. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí se documenta es el diseño funcional: el modelo está especializado en tareas de decisión con un formato de entrada común (contexto más una o varias preguntas) y salida estructurada (opción elegida, probabilidad de sí/no o puntuación de rúbrica). La evaluación se organiza en el llamado T Decision Index, con bancos de prueba públicos agrupados en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política.

## Capacidades

- Clasificación y enrutamiento: selección de una opción entre un conjunto de candidatas dado un contexto.
- Respuesta sí/no con probabilidad calibrada, útil para filtros y comprobaciones binarias.
- Puntuación de respuestas según rúbrica (evaluación automática tipo LLM-as-a-judge).
- Reranking de pares consulta-documento (bancos MIRACL, RuBQ candidate pairs).
- Análisis de sentimiento y emoción (RuSentiTweet, BRIGHTER, Kinopoisk Sentiment).
- Detección de toxicidad, contenido inapropiado y NSFW (Multilingual Toxicity, Inappropriateness, NSFW Russian).
- Detección de PII y etiquetado de entidades sensibles (PII token BIO, Sensitive Topics).
- Razonamiento sobre conocimiento y sentido común en ruso (DaNetQA, RuMedDaNet, GOAT).
- Capacidades de visión (tag `vision` en Hugging Face), aunque la model card no detalla los benchmarks multimodales empleados.
- Soporte bilingüe ruso-inglés; no se documentan otros idiomas.

## Casos de uso

- Moderación de contenido en plataformas en ruso: el modelo puede clasificar comentarios como tóxicos, inapropiados o NSFW usando los formatos de decisión binaria y de categorías, integrándose en pipelines de moderación en tiempo real.
- Reranking en motores de búsqueda y RAG: dado un par consulta-documento, devuelve una puntuación de relevancia que permite reordenar los candidatos recuperados antes de pasarlos al generador.
- Enrutamiento de consultas en asistentes conversacionales: clasifica la intención del usuario y selecciona la herramienta o flujo adecuado entre un conjunto predefinido, gracias a su tarea de selección de opción.
- Evaluación automática de respuestas de otros LLM: actúa como juez con rúbrica para medir calidad, fidelidad o estilo en pipelines de evaluación continua, con la ventaja de un formato de salida estable.
- Análisis de opiniones y encuestas: clasificación de sentimiento y emoción en reseñas (Kinopoisk, RuReviews) para paneles de reputación o estudios de mercado en ruso.
- Detección de datos personales en textos antes de almacenarlos: el etiquetado BIO de PII permite anonimizar registros en cumplimiento de normativa de protección de datos.
- Filtrado de seguridad en aplicaciones de salud o legales en ruso: los bancos RuMedBench y LegalBench-RU indican capacidad para clasificar consultas médicas y jurídicas, útil como primera capa de triaje.

## Benchmarks y rendimiento

La model card describe la existencia del T Decision Index con 52 bancos en ruso y 54 en inglés, pero no publica las puntuaciones numéricas obtenidas por este modelo en dichos bancos. Tampoco se incluyen resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 5,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB para contextos moderados.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 pueden ejecutarlo en FP8 sin problemas.
- GPUs de datacenter recomendadas para producción: A100, H100, L40S o L4 para despliegues de baja latencia y alto throughput.
- Opciones de despliegue: vLLM y TGI para servidores con soporte FP8; llama.cpp/Ollama si se generan versiones GGUF (no confirmadas en el repo); el formato safetensors permite carga directa con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 9,1 GB, coherente con pesos FP8 más ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-4B-FP8 | ≈5,17 mil millones | no disponible | ru, en | Apache 2.0 | Modelo de decisión (clasificación, reranking, juez) |
| Qwen3.5 (base arquitectónica) | no disponible | no disponible | multilingüe | según variante | LLM generativo generalista |
| Modelos de reranking tipo BGE-reranker | típicamente <1 mil millones | variable | multilingüe | variable | Reranking puro |
| LLM-as-a-judge genéricos (p. ej. variantes de 7B) | 7 mil millones o más | variable | multilingüe | variable | Evaluación generativa |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. La principal diferencia de T-Decision-1 frente a un reranker clásico es que cubre múltiples tareas de decisión bajo una sola interfaz, y frente a un LLM juez genérico, que su salida es estructurada y su tamaño es menor, lo que reduce coste de inferencia.

## Limitaciones y advertencias

- La model card advierte explícitamente que los usuarios son responsables de cualquier entrenamiento adicional y supervisión necesarios para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Solo se documentan ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Al ser un modelo de decisión, puede producir clasificaciones erróneas o probabilidades mal calibradas en dominios alejados de sus bancos de evaluación.
- No se publican métricas numéricas de rendimiento, lo que dificulta la comparación objetiva con alternativas.
- La cuantización FP8 puede introducir una degradación ligera de precisión respecto al modelo base en tareas sensibles; se recomienda validar en el caso de uso concreto.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la auditoría de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero no exime del cumplimiento de normativa sectorial (salud, legal, protección de datos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-4B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- Repositorio GOAT (DeepVK): https://github.com/deepvk/goat
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- LIBRA (ai-forever): https://github.com/ai-forever/LIBRA
- POLLUX (ai-forever): https://github.com/ai-forever/POLLUX
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- MERA (ruEthics, ruHateSpeech): https://mera.a-ai.ru/en/text/tasks/4
- Inappropriate Sensitive Topics: https://github.com/s-nlp/inappropriate-sensitive-topics
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- RuBQ: https://github.com/vladislavneon/RuBQ
- GeoReviews (Yandex): https://github.com/yandex/geo-reviews-dataset-2023
