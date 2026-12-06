# t-tech/T-Decision-1-27B-FP8

## Resumen

T-Decision-1-27B-FP8 es la versión cuantizada en FP8 del modelo de decisión T-Decision-1-27B, desarrollado por t-tech. No es un modelo generativo al uso: está especializado en tareas de decisión estructurada, es decir, recibe un contexto y una o varias preguntas y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada o una puntuación según una rúbrica. El modelo cubre ruso e inglés y se distribuye bajo licencia Apache 2.0.

La familia T-Decision-1 comparte un mismo formato de entrada y salida entre sus cinco tamaños, lo que facilita el intercambio de modelos según requisitos de latencia o coste. Este checkpoint concreto tiene 27.356.728.560 parámetros (unos 27,36 mil millones) y se publica en formato safetensors con cuantización FP8, lo que reduce el peso del repositorio a 35,9 GB. Está etiquetado con el identificador de arquitectura qwen3_5 y qwen3.8, lo que sugiere una base derivada de la familia Qwen3.

Su relevancia actual reside en que aborda un nicho poco cubierto por los modelos generativos generalistas: la clasificación, el reranking, el enrutamiento y la selección de herramientas con salida tipada y calibrada. Al estar pensado para integrarse en pipelines de decisión (SGLang, vLLM) y no para conversación abierta, resulta adecuado para sistemas que necesitan respuestas deterministas y estructuradas en lugar de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (tags qwen3_5 y qwen3.8), con atención bidireccional |
| Parámetros totales | 27.356.728.560 (≈27,36 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (este checkpoint); el modelo base se distribuye en precisión completa |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con atención bidireccional, según los tags de la model card, lo que lo diferencia de los transformers causales empleados en generación de texto. Esta elección encaja con su función de decisión: el modelo procesa el contexto completo y emite una salida tipada (opción, probabilidad o puntuación de rúbrica) en lugar de continuar una secuencia. Los tags qwen3_5 y qwen3.8 apuntan a una base de la familia Qwen3, aunque la model card no detalla el proceso de adaptación desde esa base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona explícitamente capacidades de calibración y salida estructurada, así como soporte multimodal (image-text-to-typed-output), lo que indica que el modelo acepta entradas de imagen y texto y produce salidas tipadas. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión estructurada: selección de una opción entre varias, respuesta sí/no con probabilidad calibrada y puntuación según rúbrica.
- Reranking y recuperación: evaluación de pares de relevancia para ordenar resultados de búsqueda.
- Enrutamiento y selección de herramientas (tool-selection): elección de la herramienta o acción adecuada en un pipeline.
- Salida estructurada tipada (structured-output): devuelve resultados en un formato predefinido, apto para consumo programático.
- Capacidades multimodales: procesamiento de entradas de imagen y texto (image-text-to-typed-output).
- Soporte bilingüe ruso e inglés.
- Calibración de probabilidades, orientada a umbrales de decisión fiables.
- Integración con motores de inferencia SGLang y vLLM.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y selecciona la cola o el agente adecuado entre un conjunto de opciones, aprovechando su capacidad de clasificación y su salida tipada.
- Reranking en motores de búsqueda internos: dado un conjunto de documentos candidatos y una consulta, puntúa la relevancia de cada par para reordenar los resultados antes de mostrarlos.
- Selección de herramientas en agentes: en un sistema con múltiples APIs disponibles, el modelo decide qué herramienta invocar a partir del contexto, sustituyendo lógica de enrutamiento basada en reglas.
- Moderación de contenido: clasificación de mensajes en categorías de toxicidad, NSFW o temas sensibles, con probabilidad calibrada para fijar umbrales de bloqueo.
- Análisis de opiniones y emoción en ruso: clasificación de reseñas y tuits en categorías de sentimiento y emoción, útil para paneles de reputación de marca en mercados rusoparlantes.
- Evaluación automática de respuestas: puntuación de respuestas de otros modelos o de agentes humanos según una rúbrica, para control de calidad en pipelines de generación.
- Extracción y clasificación de entidades sensibles (PII): etiquetado de tokens con información personal para anonimización previa a almacenamiento.
- Filtrado de documentos médicos o legales en ruso: clasificación de textos en dominios especializados (RuMedBench, LegalBench-RU) para dirigirlos al flujo de revisión correspondiente.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, en la información proporcionada no se incluyen los valores numéricos de las puntuaciones del índice ni resultados por benchmark.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: en torno a 28-30 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 40 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB. Una RTX 4090 de 24 GB no basta para FP8 completo sin offloading.
- Cabe en GPU de consumo: no de forma nativa en FP8; requeriría cuantizaciones adicionales (por ejemplo, GGUF de 4 bits) no publicadas en este repositorio.
- Opciones de despliegue: SGLang y vLLM, ambos mencionados en los tags; también cabría llama.cpp u Ollama si se generasen cuantizaciones compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-27B-FP8 | ≈27,36 mil M | No disponible | ru, en | Apache 2.0 | Decisión, clasificación y reranking |
| Qwen3 (base de referencia) | Variable según variante | No disponible | Multilingüe | Apache 2.0 (según variante) | Generación generalista |
| Modelos de reranking tipo BGE-reranker | Menores (cientos de M) | No disponible | Multilingüe | Variable | Reranking puro |

La comparación con modelos de reranking dedicados es pertinente por la tarea, pero T-Decision-1 ofrece además clasificación, calibración y multimodalidad, a costa de un tamaño mucho mayor. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en decisiones estructuradas; no debe emplearse como modelo generativo de texto libre.
- Solo cubre ruso e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se documenta la longitud de contexto soportada, lo que impide planificar casos con contextos largos.
- Riesgo de alucinación en la selección de opciones cuando el contexto es ambiguo o no contiene la información necesaria; la calibración ayuda a fijar umbrales, pero no elimina el error.
- Sesgos potenciales derivados de los datasets de evaluación y entrenamiento (predominantemente rusos e ingleses); no se detallan análisis de sesgo.
- La model card advierte de que los usuarios son responsables del entrenamiento y supervisión adicionales para cumplir estándares éticos y de seguridad, y de que la responsabilidad de su integración en soluciones industriales o comerciales recae en quien lo despliega.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de evaluación citados si se redistribuyen resultados.
- Al ser un checkpoint FP8, la precisión puede degradarse ligeramente frente al modelo base en tareas sensibles a la calibración.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-27B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-27B
- Repositorio de datasets BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- CEDR: https://github.com/sag111/CEDR
- Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- Geo Reviews Dataset: https://github.com/yandex/geo-reviews-dataset-2023
- GOAT: https://github.com/deepvk/goat
- LIBRA: https://github.com/ai-forever/LIBRA
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- RuSentNE: https://github.com/dialogue-evaluation/RuSentNE-evaluation
- RuArg-2022: https://github.com/dialogue-evaluation/RuArg
- RuStance: https://github.com/nikitml/rustance
