# t-tech/T-Decision-1-9B-FP8

## Resumen

T-Decision-1-9B-FP8 es la versión cuantizada en FP8 del modelo T-Decision-1-9B, desarrollado por t-tech. No es un modelo generativo al uso: es un modelo de decisión diseñado para recibir un contexto y una o varias preguntas y devolver una salida estructurada, ya sea la selección de una opción, una respuesta sí/no con probabilidad asociada o una puntuación según una rúbrica. Está orientado a tareas de clasificación, reranking, enrutamiento y selección de herramientas en ruso e inglés.

El modelo parte de una arquitectura Qwen3.5 con atención bidireccional, lo que lo aleja del paradigma autoregresivo puro y lo acerca a un encoder de decisión. Cuenta con 9.409.813.744 parámetros totales y se distribuye en formato safetensors con pesos en FP8, lo que reduce el tamaño del repositorio a 13,5 GB y facilita el despliegue en infraestructura de inferencia moderna.

Su relevancia actual reside en la especialización: en lugar de competir en generación abierta, cubre el hueco de los modelos que toman decisiones calibradas dentro de pipelines multimodales y de agentes, con soporte para tool calling, salida estructurada y evaluación mediante rúbricas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con atención bidireccional |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta versión); el modelo base admite otras cuantizaciones, no detalladas |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia Qwen3.5, pero sustituye el comportamiento generativo por un cabezal de decisión con atención bidireccional. Esta elección permite que el modelo atienda simultáneamente a todo el contexto de entrada y a las preguntas planteadas, en lugar de predecir token a token. El resultado es una salida tipada: una opción seleccionada, una probabilidad para respuestas binarias o una puntuación calibrada según una rúbrica.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta que el modelo está orientado a calibración, enrutamiento y selección de herramientas, y que comparte formato de entrada y salida con las otras cuatro tallas de la familia T-Decision-1. La versión FP8 es una cuantización del modelo base T-Decision-1-9B, pensada para reducir huella de memoria en inferencia sin cambiar la interfaz de decisión.

## Capacidades

- Clasificación de texto en ruso e inglés: emoción, intensidad emocional, toxicidad, sentimiento, temas sensibles y categorías periodísticas.
- Reranking y relevancia en recuperación de información: puntuación de pares consulta-documento y selección de candidatos.
- Enrutamiento y selección de herramientas: elección de la opción o herramienta adecuada dentro de un conjunto finito.
- Respuestas sí/no con probabilidad calibrada, útil para filtros y validaciones automáticas.
- Puntuación según rúbrica, aplicable a evaluación de respuestas y control de calidad.
- Procesamiento multimodal de imagen y texto con salida tipada (image-text-to-typed-output).
- Salida estructurada y compatible con tool calling.
- Soporte de razonamiento multi-paso orientado a decisiones, no a generación libre.
- Capacidades multilingües limitadas a ruso e inglés.

## Casos de uso

- Moderación de contenido en plataformas en ruso: el modelo clasifica toxicidad, temas sensibles e inapropiados y devuelve una probabilidad calibrada, lo que permite fijar umbrales operativos sin post-procesado complejo.
- Reranking en buscadores y sistemas RAG: dado un conjunto de documentos candidatos, puntúa la relevancia respecto a la consulta y reordena los resultados antes de pasarlos a un generador.
- Enrutamiento de consultas en asistentes conversacionales: selecciona la herramienta o el flujo adecuado entre varias opciones, con salida estructurada que se integra directamente en el orquestador.
- Filtrado de PII y datos sensibles: clasificación a nivel de token y de fragmento para detectar información personal antes de almacenar o enviar texto a otros servicios.
- Evaluación automática de respuestas generadas: aplica rúbricas y devuelve puntuaciones calibradas, útil en pipelines de control de calidad de modelos generativos.
- Análisis de opiniones y reseñas: clasificación de sentimiento y emoción en reseñas de productos, películas o servicios, con soporte para ruso e inglés.
- Clasificación documental en entornos jurídicos, médicos y científicos: categorización de textos legales, médicos o científicos mediante los bancos de evaluación incluidos en el índice del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el T Decision Index con 52 bancos en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, seguridad y política), pero no incluye las puntuaciones numéricas obtenidas por el modelo en dichos bancos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 10-12 GB solo para pesos, más overhead de activaciones y caché; se recomienda prever al menos 16-20 GB para contextos largos.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción; RTX 4090 (24 GB) para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 (16 GB, con contextos moderados) y GPUs con al menos 16 GB de VRAM en FP8.
- Opciones de despliegue: vLLM y SGLang están mencionados explícitamente en las etiquetas del modelo; llama.cpp y Ollama no están confirmados para esta versión FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-9B-FP8 | 9,4 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| T-Decision-1-9B (base) | 9,4 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| Qwen3.5 (familia base) | no disponible | no disponible | multilingüe | según variante | Generación y razonamiento general |
| Modelos de clasificación tipo encoder (p. ej. ruBERT, XLM-R) | 0,1-0,6 B | 512 tokens típicos | multilingüe | variable | Clasificación y reranking |

La comparación directa con modelos de decisión especializados no está disponible en la información proporcionada. Frente a encoders clásicos de clasificación, T-Decision-1-9B-FP8 ofrece mayor tamaño, soporte multimodal y salida tipada, a costa de un mayor requisito de VRAM.

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; el rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación en la selección de opciones cuando el contexto es ambiguo o el conjunto de candidatos es grande.
- La calibración de probabilidades puede degradarse en dominios alejados de los datos de entrenamiento; se recomienda validar umbrales en el dominio de despliegue.
- Sesgos potenciales heredados de los datos de entrenamiento y del modelo base Qwen3.5, no cuantificados en la model card.
- La versión FP8 puede introducir pequeñas diferencias de calibración respecto al modelo base en FP16/BF16; conviene comparar ambos en tareas críticas.
- El autor advierte que la responsabilidad sobre formación adicional, supervisión ética y cumplimiento en soluciones industriales o comerciales recae en quien despliega el modelo.
- Licencia Apache 2.0: permite uso comercial, pero no exime de las obligaciones de atribución ni de las responsabilidades legales del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-tech/T-Decision-1-9B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-9B
- Repositorio de evaluación CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- GOAT benchmark: https://github.com/deepvk/goat
- LIBRA: https://github.com/ai-forever/LIBRA
- POLLUX: https://github.com/ai-forever/POLLUX
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- MIRACL: https://huggingface.co/datasets/miracl/miracl
