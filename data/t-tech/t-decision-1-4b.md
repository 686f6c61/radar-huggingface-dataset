# t-tech/T-Decision-1-4B

## Resumen

T-Decision-1-4B es un modelo de decisión especializado, desarrollado por t-tech, que deriva del modelo base Qwen/Qwen3.5-4B mediante fine-tuning. A diferencia de un modelo generativo convencional, su función principal es recibir un contexto junto con una o varias preguntas y emitir una decisión estructurada: seleccionar una opción entre varias, responder sí/no con una probabilidad asociada o puntuar una respuesta según una rúbrica. Forma parte de la familia T-Decision-1, compuesta por cinco tamaños que comparten el mismo formato de entrada y salida.

El modelo está orientado a tareas de clasificación, reranking y decisión en ruso e inglés, e incorpora capacidades de visión según los tags del repositorio. Su relevancia radica en ofrecer una alternativa ligera y de licencia permisiva (Apache 2.0) para integrar decisiones automáticas en pipelines de producción, donde un modelo generativo completo resultaría sobredimensionado o menos fiable para tareas de selección cerrada.

Con 5.174.964.736 parámetros reales en safetensors y un tamaño de repositorio de 11,6 GB, el modelo se posiciona en la gama media, adecuado para despliegues con requisitos moderados de hardware. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y resultados numéricos de benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.5 (transformer, detalles no disponibles) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B, según indica la model card con la relación `base_model_relation: finetune`. La arquitectura subyacente corresponde a la familia Qwen3.5, si bien no se detallan en la información proporcionada aspectos como el tipo exacto de transformer, el mecanismo de atención ni la presencia de componentes MoE. El tag `qwen3_5` confirma la familia, pero no se especifican capas, dimensiones ocultas ni configuración de cabezas de atención.

En cuanto al entrenamiento, la información disponible no incluye el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado convencional. La model card menciona que el modelo forma parte de una familia de cinco tamaños con formato de entrada y salida compartido, y que su evaluación se realiza mediante el T Decision Index, con 52 bancos de pruebas en ruso y 54 en inglés organizados en ocho grupos temáticos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). No se aportan detalles sobre la innovación técnica del entrenamiento más allá de la naturaleza de decisión del modelo.

## Capacidades

- Selección de opciones: dado un contexto y una pregunta con varias alternativas, el modelo elige una opción.
- Respuesta sí/no con probabilidad: emite una decisión binaria acompañada de una probabilidad asociada.
- Puntuación por rúbrica: evalúa una respuesta según criterios definidos y asigna una puntuación.
- Clasificación: etiquetado de textos en categorías predefinidas (emociones, sentimiento, temas sensibles, etc.).
- Reranking: reordenación de candidatos en tareas de recuperación y relevancia.
- Capacidades de visión: el tag `vision` sugiere soporte para entradas multimodales, aunque no se detalla su alcance.
- Multilingüe limitado: ruso e inglés como idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido en ruso e inglés: el modelo puede clasificar comentarios o publicaciones según categorías de toxicidad, NSFW o temas sensibles, apoyándose en los bancos de evaluación del T Decision Index que cubren estas áreas. Es adecuado por su naturaleza de clasificador y su licencia permisiva.
- Enrutamiento de consultas en sistemas de atención al cliente: dado un contexto de conversación y una lista de intenciones, el modelo selecciona la opción más probable, permitiendo derivar la consulta al departamento o flujo adecuado.
- Reranking en motores de búsqueda y RAG: tras una recuperación inicial de documentos, el modelo puntúa la relevancia de cada candidato respecto a la consulta, mejorando la precisión del pipeline de recuperación aumentada.
- Evaluación automática de respuestas generadas: con formato de rúbrica, el modelo puede puntuar la calidad de respuestas de otros sistemas, útil en pipelines de control de calidad o evaluación de asistentes.
- Análisis de sentimiento y emoción en redes sociales: clasificación de tuits y reseñas en ruso (RuSentiTweet, RuReviews, Kinopoisk Sentiment) para monitorización de opinión pública.
- Verificación de afirmaciones y preguntas de sí/no: el modelo responde con probabilidad a preguntas de tipo sí/no sobre un contexto dado, aplicable en tareas de fact-checking o validación de información.
- Clasificación de documentos legales o médicos: los bancos LegalBench-RU y RuMedBench indican capacidad para etiquetar documentos en dominios especializados, útil en triaje documental.

## Benchmarks y rendimiento

La model card describe el T Decision Index con 52 bancos en ruso y 54 en inglés, pero no se han publicado los resultados numéricos del modelo en dichos bancos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.174.964.736 parámetros en precisión completa (FP32) se requerirían aproximadamente 20,7 GB; en FP16/BF16 unos 10,3 GB; en cuantización de 8 bits unos 5,2 GB; en 4 bits unos 2,6 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: para FP16, una GPU con al menos 16 GB de VRAM (RTX 4090, A100 40GB, H100). Para cuantización 4 bits, una GPU consumer con 8 GB podría ser suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más si se aplica cuantización; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: no se especifican en la información proporcionada. Al ser un modelo safetensors basado en Qwen, podría desplegarse con frameworks compatibles (vLLM, TGI, llama.cpp si se generan GGUF), pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-4B | 5,17 B | no disponible | Apache 2.0 | ru, en | Decisión/clasificación |
| Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | multilingüe | Generación general |
| Otros modelos de decisión de la familia T-Decision-1 | 5 tamaños (no detallados) | no disponible | Apache 2.0 | ru, en | Decisión/clasificación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia e idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al entrenarse sobre datos rusos e ingleses, puede reflejar sesgos culturales y lingüísticos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de decisión, el riesgo se manifiesta como decisiones incorrectas o probabilidades mal calibradas, especialmente en contextos fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: solo se declaran ruso e inglés; no se garantiza un rendimiento adecuado en otros idiomas. La longitud máxima de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que la responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae enteramente en quien lo despliega, y que debe ejercerse cautela y supervisión adicional para garantizar estándares éticos y de seguridad.
- Caveats para producción: no se especifican requisitos de calibración de probabilidades, ni se documentan procesos de validación frente a datos adversarios. La falta de datos sobre cuantización y despliegue limita la planificación de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de bancos de evaluación rusos (referencias en la model card): https://github.com/deepvk/goat, https://github.com/sag111/CEDR, https://github.com/ai-forever/LIBRA, https://github.com/RussianNLP/RuBLiMP, https://github.com/sberbank-ai-lab/RuMedBench
- Conjuntos de datos de referencia: https://huggingface.co/datasets/RussianNLP/russian_super_glue, https://huggingface.co/datasets/ai-forever/ru-reviews-classification, https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
