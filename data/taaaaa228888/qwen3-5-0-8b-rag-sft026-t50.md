# Taaaaa228888/qwen3.5-0.8b-rag-sft026-t50

## Resumen

El modelo `Taaaaa228888/qwen3.5-0.8b-rag-sft026-t50` es un ajuste fino (fine-tune) de `Qwen/Qwen3.5-0.8B` orientado a responder preguntas en japones a partir de pasajes de Wikipedia recuperados. Lo desarrolla el usuario de Hugging Face Taaaaa228888 en el contexto de un curso sobre modelos de lenguaje (asignacion final de "LLM講座2 2026"). No es un modelo entrenado desde cero: es el resultado de una interpolacion de pesos entre varios fine-tunes previos de la misma familia (sft007, sft015, sft021, sft026), calculada tensor a tensor en float32 y devuelta al dtype original.

La arquitectura y configuracion son identicas a las del modelo base Qwen3.5-0.8B, con 873.438.784 parametros totales (aproximadamente 0,8 mil millones). El modelo esta especializado en tareas de question answering sobre contexto recuperado (RAG), incluyendo preguntas de dos saltos (two-hop) y preguntas composicionales del dataset JEMHopQA. Su relevancia es acotada: se trata de un artefacto de investigacion educativa, no de un modelo de proposito general para produccion.

La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (identica a Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | japones (entrenamiento); lista oficial de idiomas no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B: un transformer decoder-only de aproximadamente 0,87 mil millones de parametros. No hay modificaciones estructurales; la model card indica explicitamente que la arquitectura y la configuracion son identicas a las del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion completa del dataset.

El proceso de construccion es una interpolacion de pesos entre varios fine-tunes intermedios. La formula publicada es: pesos = sft021-p25 + 0,50 x (sft026 - sft021-p25), donde sft021-p25 = sft007 + 0,25 x (sft015 - sft007) + 0,25 x (sft021 - sft007). Los fine-tunes intermedios se obtuvieron con LoRA (r=16, alpha=32, learning rates entre 1e-4 y 5e-5, entre 2 y 3 epocas) fusionados en los pesos base. El entrenamiento uso datos de JEMHopQA, NIILC QA, auto-wiki-qa y JSQuAD/JGLUE, con preguntas de dos saltos compuestas mecanicamente y pasajes distractores seleccionados mediante el reranker `ruri-v3-reranker-310m-rag-rr003`. Los contextos de sft026 se reconstruyeron con un pipeline de recuperacion que combina BM25, Ruri, RRF, reranker y chunks de titulos seguidos.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y de dos saltos sobre pasajes de Wikipedia en japones.
- Razonamiento composicional limitado: el modelo fue entrenado especificamente para preguntas two-hop y preguntas de comparacion sinteticas.
- Uso de contexto recuperado (RAG): responde condicionado a pasajes proporcionados en el prompt.
- Manejo de pasajes distractores: el entrenamiento incluye distractores mezclados con los pasajes relevantes.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en japones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Question answering sobre Wikipedia japonesa en un pipeline RAG: el modelo recibe pasajes recuperados y una pregunta, y devuelve la respuesta; su entrenamiento con pasajes relevantes y distractores lo hace adecuado para este escenario concreto.
- Evaluacion de pipelines de recuperacion: al estar entrenado con contextos de un pipeline especifico (BM25 + Ruri + RRF + reranker), sirve para medir como afecta la calidad del retrieval a la respuesta final.
- Investigacion sobre preguntas de dos saltos: util como baseline para estudiar razonamiento composicional en modelos pequenos en japones.
- Docencia y experimentacion: el modelo es un artefacto de asignatura, adecuado para reproducir experimentos de fine-tuning con LoRA e interpolacion de pesos.
- Prototipado de asistentes de consulta documental en japones: con un contexto controlado y pasajes bien delimitados, puede generar respuestas breves a partir de la evidencia.
- Analisis de distractores: permite estudiar la robustez del modelo cuando los pasajes recuperados incluyen informacion irrelevante o contradictoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parametros, en fp16 se requieren aproximadamente 1,8 GB de pesos; en fp32, unos 3,5 GB. La VRAM total depende del contexto y del batch.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con contexto moderado; A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI. No se han publicado pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taaaaa228888/qwen3.5-0.8b-rag-sft026-t50 | 873 M | no disponible | QA japones RAG | CC BY-SA 4.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Taaaaa228888/qwen3.5-0.8b-rag-sft021-p25 | ~0,8 B | no disponible | QA japones RAG (fine-tune intermedio) | CC BY-SA 4.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de nicho: especializado en QA sobre pasajes de Wikipedia japonesa; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no sustentadas por los pasajes, especialmente si el contexto recuperado es incompleto o contradictorio.
- Sesgos conocidos: no documentados; los datos de entrenamiento provienen de Wikipedia y datasets academicos japoneses, con los sesgos inherentes a esas fuentes.
- Limitaciones de idioma: el entrenamiento se centra en japones; no hay datos sobre calidad en castellano ni en otros idiomas.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; revisar compatibilidad antes de uso comercial.
- Artefacto educativo: creado para una asignacion de curso, sin validacion externa ni benchmarks publicados; no recomendado como componente critico en produccion sin evaluacion propia.
- Proceso de entrenamiento mecanico: la seleccion de datos y la composicion de preguntas se hicieron con comprobaciones automaticas, lo que puede introducir ruido y artefactos en el comportamiento.
- Contexto maximo: no disponible; no se debe asumir una ventana larga sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-sft026-t50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fine-tune intermedio sft021-p25: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-sft021-p25
- Fine-tune intermedio sft007: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-sft007
- Fine-tune intermedio sft022-t25: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-sft022-t25
- Reranker usado: https://huggingface.co/Taaaaa228888/ruri-v3-reranker-310m-rag-rr003
- Modelo de escritura de consultas: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-mhq003-ep2
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Chunks de Wikipedia japonesa del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
