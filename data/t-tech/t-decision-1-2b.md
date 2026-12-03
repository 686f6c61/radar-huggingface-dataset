# t-tech/T-Decision-1-2B

## Resumen

T-Decision-1-2B es un modelo de decisión especializado desarrollado por t-tech, un fine-tune del modelo base Qwen/Qwen3.5-2B. A diferencia de los modelos generativos convencionales, está diseñado para tareas de selección y clasificación: recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada o una puntuación según una rúbrica. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida.

El modelo cubre ruso e inglés y se orienta a casos de enrutamiento, clasificación, reranking, evaluación de respuestas y moderación. Con 2.721.801.024 parámetros en formato safetensors y una licencia Apache 2.0, está pensado para integrarse en pipelines de producción donde se necesita una decisión estructurada y determinista más que texto libre.

Su relevancia actual reside en la creciente demanda de modelos pequeños y eficientes que actúen como componentes de decisión dentro de sistemas agénticos y de recuperación aumentada, donde un modelo de 2B puede ofrecer latencia baja y coste reducido frente a alternativas generativas de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Qwen/Qwen3.5-2B) |
| Parámetros totales | 2.721.801.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base Qwen/Qwen3.5-2B, según declara la model card con la relación `base_model_relation: finetune`. No se especifica en la información proporcionada la arquitectura interna del base (transformer, MoE, híbrida u otra), ni el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

La innovación principal declarada es el formato de decisión unificado: una misma interfaz de entrada (contexto más una o varias preguntas) y de salida (opción seleccionada, sí/no con probabilidad o puntuación por rúbrica) compartida por los cinco tamaños de la familia T-Decision-1. La evaluación se organiza en el llamado T Decision Index, con 52 bancos en ruso y 54 en inglés, agrupados en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política.

## Capacidades

- Selección de opciones: dado un contexto y una pregunta con alternativas, devuelve la opción elegida.
- Respuesta sí/no con probabilidad: clasificación binaria con puntuación de confianza.
- Puntuación por rúbrica: evalúa una respuesta según criterios definidos.
- Clasificación y enrutamiento: categorización de textos, titulares, intenciones o tipos de tarea.
- Reranking y relevancia: ordenación de pares consulta-documento o candidatos de recuperación.
- Análisis de sentimiento y emoción: categorías e intensidades (según los bancos de evaluación listados).
- Detección de temas sensibles, toxicidad, NSFW y PII: orientado a moderación y cumplimiento.
- Evaluación de argumentación y postura (stance), así como de calidad lingüística (RuBLiMP, RuCoLA).
- Capacidad multimodal declarada mediante el tag `vision`, aunque no se detalla su alcance en la información disponible.
- Soporte multilingüe limitado a ruso e inglés.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica la intención del usuario y la dirige al departamento o flujo adecuado, aprovechando su formato de selección de opciones y su bajo coste de inferencia.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados y una consulta, puntúa la relevancia de cada par para reordenar los resultados antes de pasarlos al modelo generativo.
- Moderación de contenido en plataformas en ruso e inglés: clasifica toxicidad, NSFW, temas sensibles y PII, integrándose como filtro previo o posterior a la publicación.
- Evaluación automática de respuestas de otros modelos: aplica rúbricas para puntuar calidad, utilidad o adecuación de salidas generadas, útil en pipelines de evaluación continua.
- Análisis de sentimiento y opinión en redes sociales y reseñas: clasifica polaridad, emoción e intensidad en textos en ruso, con bancos específicos como RuSentiTweet o Kinopoisk Sentiment.
- Clasificación documental y etiquetado en entornos legales, médicos o científicos: asigna categorías a textos especializados (LegalBench-RU, RuMedBench, RuSciBench) para indexación y organización.
- Verificación de afirmaciones y respuesta a preguntas de sí/no: responde con probabilidad a preguntas de comprensión lectora o verificación factual (DaNetQA, MuSeRC, RCB).
- Detección de duplicados y paráfrasis: identifica pares de textos equivalentes o similares para deduplicación y control de calidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe la existencia del T Decision Index (52 bancos en ruso, 54 en inglés, escala 0-100) y enumera las fuentes de cada banco, pero no incluye las puntuaciones obtenidas por el modelo ni comparaciones numéricas con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.721.801.024 parámetros, en FP16 se requieren aproximadamente 5,5 GB solo para pesos; en cuantización de 8 bits, unos 2,8 GB; en 4 bits, en torno a 1,5 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: para FP16, una GPU con al menos 8 GB (RTX 3070/4060 Ti, RTX 4090, A10, L4). Para cuantización 4/8 bits, GPUs consumer con 4-6 GB pueden ser suficientes.
- Cabe en GPU consumer: sí, en cuantizaciones de 4 y 8 bits en tarjetas de 6-8 GB; en FP16 requiere al menos 8 GB.
- Opciones de despliegue: al estar en safetensors y derivar de Qwen, es compatible con frameworks estándar como vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la información proporcionada. Como referencia estructural, se compara con el modelo base y con clasificadores especializados genéricos:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-2B | 2,72 B | no disponible | ru, en | apache-2.0 | Decisiones, clasificación, reranking |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingüe | no disponible | Generación general |
| Clasificadores BERT/RuBERT | ~0,1-0,3 B | 512 tokens típicamente | ru (RuBERT) | variable | Clasificación de texto |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que los usuarios son responsables de cualquier entrenamiento y supervisión adicional para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Cobertura lingüística limitada a ruso e inglés; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación y de decisiones erróneas en dominios especializados (legal, médico, financiero) si no se valida con datos propios.
- Sesgos potenciales heredados del modelo base y de los datos de ajuste, no documentados en la información disponible.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados oficialmente, lo que dificulta planificar despliegues de contexto largo.
- El tag `vision` sugiere capacidades multimodales, pero no se detalla su alcance ni su fiabilidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B por si imponen restricciones adicionales.
- El modelo tiene un número reducido de descargas (32) y likes (5), lo que indica escasa validación por parte de la comunidad hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de bancos de evaluación citados (selección): 
  - MERA: https://mera.a-ai.ru/en/text/tasks/4
  - Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
  - LIBRA: https://github.com/ai-forever/LIBRA
  - RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
  - GOAT: https://github.com/deepvk/goat
  - RuBLiMP: https://github.com/RussianNLP/RuBLiMP
  - RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
  - BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
