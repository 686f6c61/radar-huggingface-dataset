# t-tech/T-Decision-1-2B-GGUF

## Resumen

T-Decision-1-2B es un modelo de decisión de 2.390.384.448 parámetros (aproximadamente 2,4 mil millones) desarrollado por t-tech, diseñado específicamente para tareas de clasificación, selección de opciones, respuesta sí/no con probabilidad y puntuación de respuestas según una rúbrica, en ruso e inglés. Forma parte de la familia T-Decision-1, que comparte un mismo formato de entrada y salida en cinco tamaños distintos, lo que facilita sustituir un tamaño por otro sin reescribir el pipeline.

A diferencia de un modelo generativo conversacional al uso, el modelo recibe un contexto y una o varias preguntas, y devuelve una salida estructurada y tipada (opción elegida, probabilidad o puntuación), lo que lo orienta a tareas de enrutamiento, reranking, selección de herramientas y evaluación automática. Incorpora además capacidades multimodales de imagen y texto, y emplea atención bidireccional, una elección coherente con tareas de comprensión y clasificación más que de generación autoregresiva larga.

Esta versión concreta es la cuantización GGUF del modelo base t-tech/T-Decision-1-2B, publicada para su uso con llama.cpp. Su relevancia actual radica en que ofrece un modelo pequeño y desplegable en hardware modesto para funciones de decisión que normalmente se resuelven con modelos mucho mayores, con licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional (derivada de qwen3.5), orientada a decisión y clasificación |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones derivadas del modelo base; niveles concretos no disponibles) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,8 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con atención bidireccional, según los tags de la model card, y declara como referencia qwen3.5. La atención bidireccional permite que cada token atienda al contexto completo en ambas direcciones, lo que encaja con tareas de comprensión, comparación de pares y clasificación, en lugar de la generación autoregresiva convencional. El modelo es multimodal (imagen y texto) y produce salidas tipadas y estructuradas, con soporte declarado de calibración de probabilidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta un esfuerzo de evaluación extenso mediante el T Decision Index, con 52 bancos de pruebas en ruso y 54 en inglés, organizados en ocho grupos: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. Esta versión GGUF se ha generado con imatrix, según los tags del repositorio.

## Capacidades

- Clasificación y selección de opciones: dado un contexto y una o varias preguntas, elige la opción correcta entre las disponibles.
- Respuesta sí/no con probabilidad calibrada, útil para filtros y decisiones binarias.
- Puntuación de respuestas según una rúbrica, orientada a evaluación automática y jueces de calidad.
- Reranking y recuperación de relevancia: comparación de pares y ordenación de candidatos.
- Enrutamiento y selección de herramientas (tool selection) para pipelines de agentes.
- Salida estructurada y tipada (structured output), lo que facilita su integración programática.
- Capacidades multimodales de imagen y texto (image-text-to-typed-output).
- Soporte multilingüe limitado a ruso e inglés.
- Compatibilidad con llama.cpp y con endpoints, según los tags del repositorio.

## Casos de uso

- Enrutamiento de consultas en un asistente: el modelo recibe la pregunta del usuario y las rutas disponibles, y devuelve la ruta elegida con una probabilidad, lo que permite derivar cada consulta al módulo adecuado con un modelo de solo 2,4 mil millones de parámetros.
- Selección de herramientas en agentes: dada la intención del usuario y el catálogo de funciones, el modelo elige la función correcta, reduciendo el coste frente a usar un LLM generativo grande para esa decisión.
- Reranking en recuperación aumentada: tras una primera fase de búsqueda, el modelo puntúa pares consulta-documento y reordena los candidatos antes de pasarlos al generador.
- Evaluación automática de respuestas: con una rúbrica definida, el modelo asigna una puntuación a las respuestas de otro sistema, útil para control de calidad en producción y para comparar versiones de modelos.
- Moderación y clasificación de contenido: detección de toxicidad, temas sensibles, NSFW o PII en textos rusos e ingleses, aprovechando los bancos de evaluación de seguridad que documenta el autor.
- Análisis de opinión y postura: clasificación de sentimiento y detección de postura en reseñas y redes sociales, con salida tipada que se integra directamente en un pipeline de analítica.
- Filtrado binario de baja latencia: decisiones sí/no con probabilidad calibrada para descartar contenido irrelevante antes de llamar a un modelo mayor, desplegado en local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe la composición del T Decision Index (52 bancos en ruso y 54 en inglés, puntuados en escala 0-100) y lista las fuentes de cada banco, pero no incluye las puntuaciones obtenidas por el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con cuantización de 4 bits, unos 2,5-3 GB en 8 bits y aproximadamente 5 GB en FP16, para un modelo de 2,4 mil millones de parámetros.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM es suficiente en cuantizaciones bajas; para mayor throughput, A100 o H100 en despliegues por lotes.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo de esta versión), Ollama y servidores compatibles con endpoints; para el modelo base en safetensors, vLLM o TGI si la arquitectura lo permite.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Formato |
|---|---|---|---|---|---|
| T-Decision-1-2B | 2,4 B | no disponible | Decisión, clasificación, reranking, multimodal | Apache 2.0 | GGUF, safetensors |
| T-Decision-1 (otros tamaños de la familia) | no disponible | no disponible | Misma tarea, mismo formato de entrada/salida | Apache 2.0 | no disponible |
| Modelos de clasificación tipo encoder (p. ej. ruBERT) | ~0,1-0,3 B | corta | Clasificación de texto | variable | safetensors |

La familia T-Decision-1 comparte formato entre sus cinco tamaños, lo que permite escalar según presupuesto. Frente a encoders de clasificación clásicos, este modelo añade multimodalidad, salida estructurada y calibración, a costa de un tamaño mayor. No se dispone de datos de rendimiento comparativo entre estas alternativas en la información disponible.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No es un modelo generativo conversacional: está diseñado para devolver decisiones tipadas, no para mantener diálogos abiertos.
- Riesgo de alucinación en las decisiones cuando el contexto es ambiguo o las opciones no cubren la respuesta correcta; conviene validar la calibración en el dominio propio.
- Sesgos potenciales derivados de los datos de entrenamiento, no documentados en la model card.
- La model card advierte de que la responsabilidad ética y de seguridad recae en quien despliega el modelo, y que se requiere supervisión y entrenamiento adicional para cumplir estándares aceptables.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías por parte del autor.
- Al ser una cuantización GGUF, puede haber una pérdida de precisión respecto al modelo base en las probabilidades calibradas; conviene medirla antes de usarla en producción.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de casos con documentos largos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/t-tech/T-Decision-1-2B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-2B
- Fuentes de evaluación citadas en la model card: BRIGHTER (https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories), CEDR (https://github.com/sag111/CEDR), Russian SuperGLUE (https://huggingface.co/datasets/RussianNLP/russian_super_glue), GOAT (https://github.com/deepvk/goat), LIBRA (https://github.com/ai-forever/LIBRA), POLLUX (https://github.com/ai-forever/POLLUX), RuMedBench (https://github.com/sberbank-ai-lab/RuMedBench), RuBLiMP (https://github.com/RussianNLP/RuBLiMP), RuCoLA (https://huggingface.co/datasets/RussianNLP/rucola), MERA (https://mera.a-ai.ru/en/text/tasks/4)
