# ryusuke8318/JRAG-PathRR-pr4s25

## Resumen

JRAG-PathRR-pr4s25 es un modelo de reranking en japonés desarrollado por el usuario ryusuke8318 sobre la arquitectura ModernBERT, con 315.203.329 parámetros. Se trata de un fine-tuning de cl-nagoya/ruri-v3-reranker-310m orientado a la segunda etapa de puntuación en pipelines de recuperación aumentada por generación (RAG) sobre Wikipedia en japonés.

El modelo se creó para el proyecto final del curso LLM講座2 2026, una competición de RAG en la que un modelo Qwen3.5-0.8B responde preguntas buscando en Wikipedia japonesa. La técnica principal es una media lineal de pesos: 0,75 de cl-nagoya/ruri-v3-reranker-310m más 0,25 de un modelo denominado pr4, entrenado con clasificación binaria cruzada (BCE) sobre consultas sintéticas de dos etapas generadas por reglas y ejecutadas con la misma configuración de búsqueda que en producción.

Es relevante para desarrolladores que construyen sistemas de recuperación multietapa en japonés, ya que proporciona un reranker ligero (315M parámetros) con licencia Apache-2.0, cuantificable y desplegable en hardware modesto, y con una metodología de entrenamiento reproducible basada en datos públicos con licencias CC BY-SA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de cl-nagoya/ruri-v3-reranker-310m, un reranker basado en ModernBERT de 310M parámetros. Sobre ese checkpoint se aplica una media lineal de pesos con el modelo pr4 (peso 0,25 frente a 0,75 del modelo base). El modelo pr4 se entrenó con pérdida BCE (binary cross-entropy) sobre pares consulta-documento generados de forma sintética: consultas de dos etapas construidas mediante reglas y plantillas (sin generación por LLM ni corrección humana), ejecutadas contra la misma configuración de búsqueda usada en producción para obtener los candidatos que se etiquetaron como positivos y negativos.

Los datos de entrenamiento provienen de JSQuAD (JGLUE), JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de chunks distribuido en el curso LLM講座2 2026, todos ellos derivados de Wikipedia japonesa y con licencias CC BY-SA 4.0 o CC BY-SA 3.0. Las consultas y chunks del conjunto de evaluación propio del autor no se incluyeron en el entrenamiento. No se documenta el número total de tokens de entrenamiento, ni el uso de RLHF o DPO.

## Capacidades

- Reranking de documentos en japonés para la segunda etapa de pipelines de recuperación multietapa.
- Puntuación de relevancia consulta-documento mediante clasificación binaria (relevante/no relevante).
- Fine-tuning específico para consultas de dos etapas (consultas encadenadas por nombre de artículo).
- Compatibilidad con el ecosistema de sentence-transformers / ModernBERT para integración en pipelines de búsqueda.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un modelo de ranking, no un modelo generativo.
- Capacidades multilingües: no disponible; la model card solo declara japonés.

## Casos de uso

- **Reranking en RAG sobre Wikipedia japonesa**: el modelo puntúa los candidatos recuperados por un retriever de primera etapa y reordena los resultados antes de pasarlos al generador, mejorando la precisión de las respuestas del LLM.
- **Búsqueda multietapa con consultas encadenadas**: al estar entrenado con consultas de dos etapas unidas por nombre de artículo, es adecuado para pipelines donde una primera búsqueda identifica una entidad y una segunda consulta profundiza en ella.
- **Sistemas de pregunta-respuesta extractiva en japonés**: puede emplearse para seleccionar el chunk que contiene la respuesta entre varios candidatos en tareas de QA sobre corpus japoneses.
- **Pipelines de búsqueda de bajo coste**: con 315M parámetros y licencia Apache-2.0, puede desplegarse en GPUs de consumo para servicios de reranking en producción sin costes de licencia.
- **Prototipado de sistemas RAG para investigación**: sirve como baseline reproducible para estudiar el efecto del reranking en dos etapas sobre modelos generativos pequeños (como Qwen3.5-0.8B).
- **Evaluación comparativa de retrievers**: al ser un reranker entrenado con una configuración de búsqueda concreta, puede usarse para medir la calidad de distintos retrievers de primera etapa en corpus japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,26 GB solo para pesos (315M × 4 bytes); en fp16/bf16 alrededor de 630 MB; en cuantización de 8 bits alrededor de 315 MB (estimación a partir del número de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16/bf16; RTX 3060, RTX 4090, A100 o H100 son suficientes con amplio margen.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM, incluso en fp32.
- Opciones de despliegue: no se documentan opciones concretas en la model card; al ser un modelo ModernBERT con pesos safetensors, es compatible con el stack de transformers y sentence-transformers. No hay confirmación de soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idioma | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4s25 | 315M | no disponible | Apache-2.0 | ja | Hugging Face (30 descargas) |
| cl-nagoya/ruri-v3-reranker-310m | 310M | no disponible | Apache-2.0 | ja | Hugging Face |
| pr4 (modelo interno del autor) | no disponible | no disponible | no disponible | ja | no disponible públicamente |

El modelo base cl-nagoya/ruri-v3-reranker-310m es el principal punto de comparación: misma arquitectura ModernBERT, licencia Apache-2.0 y tamaño prácticamente idéntico. La diferencia es que JRAG-PathRR-pr4s25 incorpora la media lineal con pr4 y el entrenamiento BCE sobre consultas sintéticas de dos etapas, orientado específicamente al pipeline de búsqueda del curso LLM講座2 2026. No hay datos de benchmarks que permitan cuantificar la mejora respecto al base.

## Limitaciones y advertencias

- **Sesgos**: entrenado exclusivamente con datos derivados de Wikipedia japonesa (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), por lo que puede presentar sesgos propios de ese corpus y de las reglas de generación sintética de consultas.
- **Riesgo de alucinación**: al ser un modelo de ranking y no generativo, el riesgo de alucinación se limita a puntuaciones incorrectas de relevancia; no obstante, puede sobrevalorar documentos que coincidan superficialmente con los patrones de las consultas sintéticas.
- **Limitaciones de idioma**: solo japonés; no se ha validado su rendimiento en otros idiomas.
- **Sobrerregulación al dominio**: el entrenamiento se diseñó para la configuración de búsqueda concreta del curso, por lo que su rendimiento puede degradarse en pipelines con retrievers o chunking distintos.
- **Restricciones de licencia**: los pesos son Apache-2.0, pero los datos de entrenamiento tienen licencias CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre derivados según la jurisdicción.
- **Advertencia para producción**: no hay benchmarks publicados, el modelo tiene 30 descargas y 0 likes, y la media lineal de pesos no está acompañada de una evaluación comparativa frente al modelo base; debe validarse en el dominio objetivo antes de usarlo en producción.
- **Contexto**: no se documenta la longitud máxima de contexto del modelo, dato necesario para dimensionar los documentos que se pasan al reranker.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s25
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
