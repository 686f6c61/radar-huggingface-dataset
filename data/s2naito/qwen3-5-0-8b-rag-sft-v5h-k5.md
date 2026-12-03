# s2naito/qwen3.5-0.8b-rag-sft-v5h-k5

## Resumen

s2naito/qwen3.5-0.8b-rag-sft-v5h-k5 es un ajuste fino (fine-tuning) mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s2naito. El modelo está especializado en respuesta corta a preguntas (QA extractivo) sobre Wikipedia japonesa en un pipeline de generación aumentada por recuperación (RAG). Concretamente, se ha entrenado para consumir contextos recuperados por el pipeline de producción `run055` (RRF a 4 vías sobre top-200, reranker Ruri sobre top-200, expansión de dos saltos basada en reglas, selección de artículos mediante un selector específico y `rerank_title_tail`) y responder con la respuesta exacta contenida en ese contexto.

El modelo tiene 873.438.784 parámetros reales (aproximadamente 0,87 mil millones) y un tamaño de repositorio de 1,8 GB. Es relevante porque demuestra un patrón muy concreto de especialización: en lugar de competir en capacidades generales, se optimiza para una tarea de recuperación y respuesta en japonés con un pipeline de recuperación fijo, lo que lo hace útil como componente de un sistema RAG de producción de bajo coste computacional.

La licencia es Apache 2.0 y el único idioma declarado es el japonés. El modelo se publicó el 25 de noviembre de 2026 y, en el momento de redactar esta ficha, cuenta con 36 descargas y 0 likes, lo que indica una adopción muy limitada y un carácter experimental o de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajustado con LoRA sobre `target_modules="all-linear"` |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de aproximadamente 0,87 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA configurado en `target_modules="all-linear"`, es decir, adaptadores de bajo rango aplicados a todas las capas lineales. El entrenamiento se realizó durante 2 épocas con semilla 42, bajo la configuración denominada SFT v5h.

Los datos de entrenamiento combinan varios conjuntos de QA en japonés: JEMHopQA (con expansión x3), JSQuAD/JGLUE, NIILC QA (particiones dev y test) y JaQuAD, todos ellos filtrados y reformateados para la tarea. Además, se usaron contextos de recuperación procedentes de fragmentos de Wikipedia japonesa distribuida (`bumbuboon/llm-course-final-2026`), seleccionados por el pipeline BM25/embedding/reranker/2-hop sin alteración. El filtrado exige un solapamiento estricto de párrafo mayor o igual a 0,50 y el entrenamiento se realiza con `CONTEXT_TOP_K=5`, es decir, con los cinco fragmentos recuperados de mayor rango como contexto de entrada. No se documenta en la información disponible el uso de RLHF o DPO, ni innovaciones de decodificación como decodificación especulativa o atención lineal.

## Capacidades

- Generación de respuestas cortas y extractivas a preguntas en japonés, apoyadas en un contexto recuperado.
- Comprensión lectora sobre pasajes de Wikipedia japonesa, incluyendo preguntas que requieren combinar información de varios fragmentos (el pipeline incorpora expansión de dos saltos).
- Selección implícita de la respuesta dentro de contextos con múltiples artículos candidatos, gracias al entrenamiento con el selector de artículos del pipeline `run055`.
- Manejo de contextos de hasta 5 fragmentos recuperados (`CONTEXT_TOP_K=5`) en el formato de entrenamiento.
- Capacidad multilingüe limitada: el modelo declara únicamente japonés como idioma soportado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión ni audio en la información disponible.

## Casos de uso

- Respuesta a preguntas frecuentes sobre Wikipedia japonesa: el modelo puede integrarse como generador final de un pipeline RAG que recupere pasajes y formule respuestas cortas y verificables, aprovechando su entrenamiento específico con contextos de cinco fragmentos.
- Asistentes de consulta documental interna en japonés: desplegado detrás de un recuperador propio, sirve para responder preguntas concretas sobre manuales o bases de conocimiento, siempre que el contexto se formatee de forma similar al de entrenamiento.
- Sistemas de QA extractivo de bajo coste: con menos de mil millones de parámetros, puede ejecutarse en hardware modesto y actuar como componente de respuesta en arquitecturas donde el recuperador hace la mayor parte del trabajo.
- Evaluación de pipelines de recuperación: al estar entrenado con un pipeline concreto (`run055`), permite medir el impacto de cambios en el recuperador o el reranker sobre la calidad de la respuesta final.
- Prototipado de productos RAG en japonés: útil para validar rápidamente la viabilidad de un flujo de recuperación y respuesta antes de invertir en modelos mayores.
- Filtrado y extracción de respuestas en corpus japoneses: puede emplearse para localizar la respuesta exacta dentro de pasajes recuperados en tareas de anotación o curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 0,87 mil millones de parámetros, los pesos en precisión completa (FP32) ocuparían unos 3,5 GB; en BF16/FP16, unos 1,75 GB; en cuantización de 8 bits, en torno a 0,9 GB; y en 4 bits, alrededor de 0,5 GB. Estas cifras son estimaciones a partir del número de parámetros y no proceden de la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM debería poder ejecutar el modelo en cuantizaciones bajas; para BF16 se recomienda una GPU con 8 GB o más (por ejemplo, RTX 3060/4060 o superiores). Para despliegue en servidor, una A100 o H100 no es necesaria por tamaño, pero puede usarse para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 6 GB o más en cuantización de 4-8 bits.
- Opciones de despliegue: al publicarse solo en safetensors, el despliegue directo requeriría frameworks como Transformers, vLLM o TGI; para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, conversión que no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| s2naito/qwen3.5-0.8b-rag-sft-v5h-k5 | 873 M | no disponible | ja | Apache 2.0 | QA extractivo RAG sobre Wikipedia japonesa |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe (según modelo base) | Apache 2.0 | Modelo generalista |
| Modelos QA japoneses de tamaño similar | no disponible | no disponible | ja | variable | QA generalista o extractivo |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base Qwen/Qwen3.5-0.8B, del que este modelo hereda arquitectura y licencia pero del que se diferencia por el ajuste LoRA específico para la tarea RAG en japonés.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (QA extractivo corto sobre contextos recuperados) y un único idioma (japonés); su rendimiento fuera de ese dominio no está documentado y probablemente sea deficiente.
- Depende fuertemente del pipeline de recuperación `run055`: si el formato o la distribución de los contextos difieren de los usados en entrenamiento (`CONTEXT_TOP_K=5`, selector de artículos, `rerank_title_tail`), la calidad de las respuestas puede degradarse.
- Riesgo de alucinación: aunque está entrenado para responder a partir del contexto, no se documentan mecanismos de abstención ni evaluación de fidelidad; en preguntas sin respuesta en el contexto podría generar contenido no sustentado.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con Wikipedia y conjuntos de QA japoneses, puede heredar los sesgos de esas fuentes.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, lo que permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias CC BY-SA 4.0 y CC BY-SA 3.0 (JEMHopQA, JSQuAD/JGLUE, NIILC QA, JaQuAD y los fragmentos de Wikipedia); conviene revisar las obligaciones de atribución y compartir-igual derivadas de esas fuentes antes de un uso comercial.
- Adopción muy limitada (36 descargas, 0 likes) y ausencia de benchmarks publicados: no hay evidencia externa de calidad en producción.
- No se documentan longitudes de contexto máximas, tipos de cuantización ni formatos GGUF, lo que limita la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v5h-k5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Selector de artículos: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-selector-v2
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Dataset de fragmentos de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
