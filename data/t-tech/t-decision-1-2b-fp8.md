# t-tech/T-Decision-1-2B-FP8

## Resumen

T-Decision-1-2B-FP8 es la versión cuantizada en FP8 del modelo T-Decision-1-2B, desarrollado por t-tech. No es un modelo generativo al uso, sino un "decision model": recibe un contexto y una o varias preguntas, y devuelve una salida estructurada y tipada (selección de una opción, respuesta sí/no con probabilidad o puntuación según una rúbrica). Forma parte de una familia de cinco tamaños que comparten exactamente el mismo formato de entrada y salida, lo que facilita intercambiarlos en producción según el coste y la latencia requeridos.

El modelo está especializado en ruso e inglés y cubre tareas de clasificación, reranking, selección de herramientas, enrutamiento, análisis de sentimiento y postura, evaluación de seguridad y calibración. Su orientación a la salida estructurada lo aleja de los chatbots generalistas y lo acerca a los componentes de decisión que se encajan dentro de pipelines RAG, sistemas de agentes o plataformas de moderación.

Con 2.721.801.024 parámetros reales y pesos en safetensors (repo de 5,5 GB), esta variante FP8 reduce el coste de memoria frente al modelo base manteniendo el mismo contrato de entrada/salida. La licencia es Apache 2.0 y el modelo se distribuye con soporte declarado para SGLang y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con atención bidireccional (tag `bidirectional-attention`) |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variante cuantizada del modelo base T-Decision-1-2B) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un derivado de la familia Qwen3.5 con atención bidireccional, una elección coherente con su uso como clasificador y reranker: en lugar de generar texto token a token, el modelo aprovecha el contexto completo para emitir una decisión tipada. La etiqueta `systemone` y el tag `image-text-to-typed-output` indican soporte multimodal imagen-texto con salida estructurada, y `structured-output` confirma que el contrato de salida está tipado por diseño.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card menciona calibración (`calibration`) como capacidad objetivo, lo que sugiere entrenamiento orientado a que las probabilidades emitidas sean interpretables, pero no se aportan cifras ni metodología. Tampoco se detalla el procedimiento de cuantización a FP8 más allá de la relación `base_model_relation: quantized`.

## Capacidades

- Decisión sobre opciones: dado un contexto y una pregunta con alternativas, selecciona la opción correcta.
- Respuesta sí/no con probabilidad calibrada.
- Puntuación de respuestas según rúbrica (rubric rating).
- Clasificación de texto en múltiples dominios: emoción, sentimiento, toxicidad, temas sensibles, PII, NSFW.
- Reranking de pares pregunta-respuesta y de recuperación documental.
- Selección de herramientas (tool-selection) y enrutamiento (routing) en pipelines de agentes.
- Entrada multimodal imagen-texto con salida tipada.
- Salida estructurada (structured output) apta para consumo programático.
- Capacidades multilingües limitadas a ruso e inglés.
- No se documenta modo "thinking" ni etiquetas think en la información disponible.

## Casos de uso

- Moderación de contenido en ruso: el modelo clasifica toxicidad, temas sensibles, NSFW y PII, y puede integrarse como filtro previo a la publicación con umbrales calibrados por probabilidad.
- Enrutamiento de consultas en asistentes: dada una pregunta de usuario y un catálogo de herramientas o intenciones, selecciona la ruta adecuada, lo que lo hace útil como router de bajo coste en sistemas de agentes.
- Reranking en pipelines RAG: recibe pares pregunta-documento y puntúa su relevancia para reordenar los resultados del retriever antes de pasarlos al generador.
- Evaluación automática de respuestas: aplica rúbricas para puntuar salidas de otros modelos en procesos de control de calidad o A/B testing.
- Análisis de opinión y postura en redes sociales: clasifica sentimiento, emoción y stance en textos rusos, aprovechando benchmarks como RuSentiTweet o RuStance.
- Clasificación documental en dominios regulados: categorización de textos legales, médicos o científicos (LegalBench-RU, RuMedBench, RuSciBench) con salida tipada y probabilidad asociada.
- Verificación de pares imagen-texto: con la capacidad multimodal declarada, puede validar si una imagen y un texto son coherentes, útil en control de catálogos o contenido generado.

## Benchmarks y rendimiento

La model card menciona el "T Decision Index", con 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, seguridad y política). Sin embargo, en la información proporcionada no se incluyen las puntuaciones numéricas obtenidas por el modelo en dichos bancos.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 2,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 8 GB según longitud de contexto y batch.
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090 y RTX 3090 sobradas para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante).
- Opciones de despliegue: SGLang y vLLM son los backends declarados en los tags; al ser safetensors, también puede servirse con TGI u otros servidores compatibles con FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-2B-FP8 | 2,72 B | no disponible | ru, en | Apache 2.0 | Decisión y clasificación estructurada |
| T-Decision-1-2B (base) | no disponible | no disponible | ru, en | Apache 2.0 | Misma familia, sin cuantizar |
| Qwen3.5 (modelo del que deriva) | no disponible | no disponible | multilingüe | según variante | Generación generalista |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada. La comparación con modelos de clasificación especializados de otros proveedores no está disponible.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- La model card advierte explícitamente que el despliegue requiere supervisión y formación adicional para cumplir estándares éticos y de seguridad aceptables.
- Riesgo de alucinación en la selección de opciones o en la puntuación cuando el contexto es ambiguo o excede la ventana soportada (longitud de contexto no publicada).
- La calibración de probabilidades puede degradarse fuera de la distribución de entrenamiento; conviene validar umbrales en el dominio concreto de producción.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo recae en quien despliega el modelo.
- Al ser una variante FP8, puede haber una pérdida menor de precisión frente al modelo base en tareas sensibles a la calibración.
- No se documentan sesgos específicos ni auditorías de equidad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-2B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-2B
- Repositorio de benchmarks GOAT: https://github.com/deepvk/goat
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- LIBRA: https://github.com/ai-forever/LIBRA
- POLLUX: https://github.com/ai-forever/POLLUX
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
