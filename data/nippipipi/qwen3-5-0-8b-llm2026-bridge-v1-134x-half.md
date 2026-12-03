# nippipipi/qwen3.5-0.8b-llm2026-bridge-v1-134x-half

## Resumen

El modelo `qwen3.5-0.8b-llm2026-bridge-v1-134x-half` es un ajuste fino de tipo LoRA, ya fusionado, sobre `Qwen/Qwen3.5-0.8B` (Apache-2.0). Lo publica el usuario nippipipi como trabajo final del curso "LLM講座2 2026". No es un modelo de propósito general: es un extractor especializado que, dentro de un pipeline RAG sobre Wikipedia japonesa, elige el nombre del siguiente artículo a consultar en una cadena de búsqueda multi-salto.

El modelo parte de una base de aproximadamente 873 millones de parámetros (dato real del repo en safetensors) y se ha obtenido promediando al 50:50 los pesos de dos ajustes previos del mismo autor (`bridge-v1` y `bridge134x`), ambos entrenados con LoRA sobre el mismo checkpoint base fijado en el commit `2fc0636`. La síntesis se hizo en FP32 y se revirtió al tipo de guardado original, conservando las claves y formas de tensores de la arquitectura base.

Su relevancia es acotada pero clara: demuestra un caso de destilación de comportamiento de búsqueda (teacher forcing sobre nombres de artículos) en un modelo sub-1B, con licencia permisiva y un pipeline de entrenamiento reproducible documentado en la model card. El idioma declarado es únicamente japonés (`ja`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), según el modelo base |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | japones (`ja`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de unos 873 millones de parámetros. El autor no documenta cambios estructurales: la model card indica explícitamente que las claves y formas de los tensores coinciden con el modelo base. El contexto máximo, el tokenizador y los detalles de atención no se detallan en la información disponible.

El entrenamiento se realizó en Google Colab mediante LoRA sobre dos configuraciones distintas (`bridge-v1` y `bridge134x`), y las LoRA se fusionaron en pesos completos antes de la síntesis. Los datos provienen de `cl-nagoya/auto-wiki-qa`, `JEMHopQA` (train), `NIILC 質問応答` (dev), `JSQuAD` de JGLUE (train v1.3) y los chunks de Wikipedia japonesa distribuidos por el curso (`bumbuboon/llm-course-final-2026`), todos bajo CC BY-SA 4.0. La tarea de entrenamiento consiste en construir pares de preguntas encadenadas y usar como etiqueta el nombre del segundo artículo a recuperar; también se generaron ejemplos negativos con la etiqueta "なし" (ninguno) para preguntas de un solo salto. La versión final promedia los pesos FP32 de ambos modelos al 50:50 y los devuelve al tipo de guardado original. No se documenta RLHF ni DPO.

## Capacidades

- Selección del siguiente artículo a recuperar en una cadena RAG multi-salto sobre Wikipedia japonesa.
- Clasificación de preguntas de un solo salto frente a preguntas que requieren un segundo artículo, mediante la etiqueta "なし".
- Comprensión de preguntas en japonés y de contextos de recuperación en japonés.
- Generación de texto limitada al formato de la tarea (nombres de artículos), no orientada a diálogo abierto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso general.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües: solo japonés declarado.

## Casos de uso

- Recuperación multi-salto en RAG sobre Wikipedia japonesa: dado un par pregunta-contexto, el modelo devuelve el título del siguiente artículo a consultar, lo que permite encadenar recuperaciones sin un planificador externo.
- Enrutado de consultas en un buscador documental: clasifica si una pregunta requiere un segundo salto o puede resolverse con el contexto actual, evitando recuperaciones innecesarias.
- Construcción de grafos de conocimiento a partir de enlaces entre artículos: el modelo actúa como selector de aristas candidatas entre entidades japonesas.
- Preprocesado de datasets de QA multi-salto: generar etiquetas de "siguiente artículo" sobre corpus nuevos con la misma distribución que los datos de entrenamiento.
- Prototipado educativo y de investigación: al ser un modelo sub-1B con licencia Apache-2.0, sirve como referencia reproducible de un pipeline LoRA + merge + model soup en Colab.
- Componente ligero en pipelines con restricciones de memoria: su tamaño permite ejecutarlo en CPU o GPU de gama baja junto a un retriever y un LLM generador principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7-1,8 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en FP32: aproximadamente 3,5 GB para pesos.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU de datacenter (A100, H100) innecesarias para este tamaño; válidas para servir muchas réplicas en paralelo.
- Opciones de despliegue: transformers con safetensors; vLLM y TGI son viables por compatibilidad con la arquitectura base, aunque no se documentan configuraciones específicas. No hay GGUF publicado, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bridge-v1-134x-half) | 873 M | no disponible | Selector de siguiente artículo en RAG JA | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| nippipipi/qwen3.5-0.8b-llm2026-bridge-v1 | 0,8 B aprox. | no disponible | Igual tarea, un solo ajuste | Apache-2.0 | Hugging Face |
| nippipipi/qwen3.5-0.8b-llm2026-bridge134x | 0,8 B aprox. | no disponible | Igual tarea, otro ajuste | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de selección de siguiente artículo en japonés su comportamiento no está validado.
- Solo japonés declarado; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación de títulos de artículo inexistentes; conviene validar la salida contra el índice de Wikipedia.
- Entrenado con datos CC BY-SA 4.0; aunque los pesos se distribuyen como Apache-2.0, la procedencia de los datos puede imponer obligaciones de atribución y compartir-igual en obras derivadas de los datasets.
- El proceso de síntesis (promedio 50:50) no incluye una evaluación publicada; el rendimiento real frente a cada componente individual es desconocido.
- Sin cuantizaciones publicadas ni pipeline declarado; requiere trabajo adicional para despliegue en llama.cpp u Ollama.
- Contexto máximo no documentado: no se debe asumir una ventana larga sin verificarla empíricamente.
- Proyecto de curso con 120 descargas y 0 likes; sin mantenimiento garantizado ni soporte del autor más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nippipipi/qwen3.5-0.8b-llm2026-bridge-v1-134x-half
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Componente bridge-v1: https://huggingface.co/nippipipi/qwen3.5-0.8b-llm2026-bridge-v1
- Componente bridge134x: https://huggingface.co/nippipipi/qwen3.5-0.8b-llm2026-bridge134x
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del curso (chunks Wikipedia JA): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
