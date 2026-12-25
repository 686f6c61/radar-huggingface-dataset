# trymirai/NemoChonk-Nano-95B-A7B-Preview-XS

## Resumen

NemoChonk-Nano-95B-A7B-Preview-XS es una cuantización extrema de 2 bits del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de tipo mezcla de expertos (MoE) con 95B de parámetros totales y 7B activos. La cuantización ha sido desarrollada por Mirai Labs (usuario trymirai en Hugging Face) y reduce el tamaño de los pesos del modelo de lenguaje a 20,5 GB, lo que facilita su despliegue en hardware con VRAM limitada.

El problema que resuelve es el de la huella de memoria: el modelo original, con 95B de parámetros totales, requiere un espacio considerable incluso en formatos de baja precisión estándar. Esta versión XS emplea una técnica de cuantización trellis-coded (estilo QTIP) que permite comprimir el modelo a 2 bits manteniendo, según el autor, aproximadamente el 99% de la puntuación media en nueve benchmarks respecto al modelo original. Es relevante ahora porque Mistral 5 Nano Preview se posiciona como un modelo de razonamiento de alta puntuación (AIME 2025 y 2026 por encima de 93 puntos en la versión original), y esta cuantización acerca ese rendimiento a equipos de trabajo con GPUs de consumo o de gama media.

La ficha corresponde a un checkpoint concreto de cuantización, no al modelo base: las especificaciones de arquitectura, contexto e idiomas se heredan del modelo original salvo que el autor indique lo contrario, y en algunos casos esos datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el modelo base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (modelo base); 5.813.277.599 parametros en los metadatos del Hub para este checkpoint cuantizado |
| Parametros activos | 7B (segun la nomenclatura A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (trellis-coded quantization estilo QTIP); embeddings y cabeza de salida en enteros de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 95B de parámetros totales y 7B activos por token, lo que permite un coste de inferencia mucho menor que el de un modelo denso de 95B. La cuantización aquí es de post-entrenamiento (PTQ) seguida de destilación consciente de cuantización (quantization-aware distillation). Mirai Extra-Small 2.0 utiliza trellis-coded quantization con "tail-biting" (estados de inicio y fin coincidentes para no gastar bits en el estado inicial), un esquema de asignación de bits por experto basado en KL medida y rotaciones aleatorias de Hadamard para reducir valores atípicos en los pesos.

Según la model card, la evaluación KL se ha realizado con embeddings y cabeza de salida en precisión completa, mientras que el checkpoint almacenado usa 4 bits para ambos, lo que añade 0,013 KL extra en una comprobación de 359 tokens. El codificador de visión y la cabeza de predicción multi-token no están incluidos en este checkpoint. El autor advierte además de que este checkpoint se hizo antes de una actualización del modelo base y que se está recuantizando la versión actualizada.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con puntuaciones altas en AIME (93,3 en AIME 2025 y 96,7 en AIME 2026) y MATH-500 (98,4).
- Generación de código: LiveCodeBench 88,1 en la versión XS.
- Razonamiento matemático y científico: GPQA Diamond 84,8 y MGSM 92,2.
- Seguimiento de instrucciones: IFEval 92,4 e IFBench 70,3.
- Conocimiento general evaluado en MMLU-Pro (1.400 preguntas): 80,7.
- Capacidades de visión: no disponibles en este checkpoint (el codificador de visión no está incluido).
- Soporte de tool calling y funcionamiento como agente: no disponible en la información proporcionada.
- Estrategia de decodificación evaluada: temperatura 1,0, top-p 1,0 y min-p 0,005, hasta 32k tokens de salida.

## Casos de uso

- Razonamiento matemático en local: el checkpoint mantiene 93,3 en AIME 2025 y 96,7 en AIME 2026 con solo 20,5 GB de pesos, por lo que puede usarse para resolver problemas matemáticos complejos en estaciones de trabajo con GPU de 24-48 GB.
- Generación de código asistida en IDE o pipelines: LiveCodeBench de 88,1 permite integrarlo como asistente de programación en entornos de desarrollo donde el modelo original de 95B no cabría en VRAM.
- Evaluación de instrucciones y prompts en investigación: los valores de IFEval (92,4) e IFBench (70,3) lo hacen útil para probar técnicas de prompting y agentes antes de llevar los prompts a modelos más grandes.
- Razonamiento científico y QA de dominio: GPQA Diamond de 84,8 permite usarlo en tareas de preguntas de nivel doctoral en entornos con recursos limitados.
- Despliegue en servidores con GPU de gama media: al ocupar 20,5 GB en 2 bits, puede servir como modelo de texto para aplicaciones internas donde la privacidad de los datos impide usar APIs externas.
- Comparación de impacto de cuantización: útil para investigadores que quieran medir la degradación entre el modelo original y una versión de 2 bits en tareas de matemáticas, código y seguimiento de instrucciones.
- Atención al cliente o asistentes conversacionales en entornos locales: el modelo base está orientado a text-generation y puede gestionar conversaciones multi-turno, aunque el contexto máximo no está disponible en la información.

## Benchmarks y rendimiento

| Benchmark | Original | Mirai-S (29,0 GB) | Mirai-XS (20,5 GB) |
|---|---:|---:|---:|
| AIME 2025 | 93,3 | 90,0 | 93,3 |
| AIME 2026 | 93,3 | 96,7 | 96,7 |
| GPQA Diamond | 87,9 | 85,9 | 84,8 |
| MATH-500 | 98,8 | 98,6 | 98,4 |
| MMLU-Pro (1.400 preguntas) | 83,8 | 83,5 | 80,7 |
| IFEval | 94,1 | 92,6 | 92,4 |
| IFBench | 73,3 | 70,7 | 70,3 |
| MGSM | 93,4 | 92,6 | 92,2 |
| LiveCodeBench | 89,3 | 89,3 | 88,1 |
| **Media** | **89,7** | **88,9** | **88,6** |

Evaluación KL: 0,082 KL de divergencia y 90,9% de acuerdo top-1 frente al modelo original en una evaluación romakl de 20 conversaciones. Los resultados se obtuvieron con una sola ejecución por modelo, temperatura 1,0, top-p 1,0, min-p 0,005 y hasta 32k tokens de salida. Según el autor, la media de los nueve benchmarks conserva el 99% de la puntuación del original.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,5 GB para los pesos del modelo de lenguaje en este checkpoint XS; hay que añadir la memoria de activaciones, caché KV y overhead del servidor de inferencia.
- GPUs recomendadas: modelos con 24 GB o más de VRAM, como RTX 4090, RTX 3090, L40S, A100 (40/80 GB) o H100. El autor indica que está orientado a "local LLMs on Apple silicon", por lo que también es relevante en Macs con memoria unificada de 32 GB o superior.
- GPUs de consumo: cabe en RTX 4090, RTX 3090 y GPUs con 24 GB si el contexto se mantiene reducido; el overhead de activaciones puede hacer inviable su uso en GPUs de 16-24 GB con contextos largos.
- Despliegue: vLLM (el autor indica que el soporte está en desarrollo), y se espera compatibilidad con llama.cpp y Ollama, aunque no se confirma en la información. La app y CLI actuales de Mirai todavía no pueden cargar este checkpoint.
- Latencia y throughput: no disponibles. El checkpoint no incluye un speculator.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-XS (este checkpoint) | 95B totales, 7B activos, 20,5 GB en disco | no disponible | 88,6 media (9 benchmarks) | mistral-5-ecosystem-open-weight-license | disponible en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | 89,7 media (9 benchmarks) | mistral-5-ecosystem-open-weight-license | disponible en Hugging Face |
| Mirai-S (trymirai/NemoChonk-Nano-95B-A7B-Preview-S) | 95B totales, 7B activos, 29,0 GB | no disponible | 88,9 media (9 benchmarks) | mistral-5-ecosystem-open-weight-license | disponible en Hugging Face |

## Limitaciones y advertencias

- El autor advierte de que este checkpoint se preparó a partir de pesos de la Preview del 17 de diciembre, antes de una actualización del modelo base; las nuevas versiones S y XS están en proceso.
- El codificador de visión y la cabeza de predicción multi-token no están incluidos en el checkpoint, por lo que no ofrece capacidades multimodales.
- El soporte de runtime está en desarrollo: la app y CLI de Mirai no pueden cargarlo todavía, y vLLM está pendiente.
- Los embeddings y la cabeza de salida están cuantizados a 4 bits, lo que añade un 0,013 KL extra en una comprobación de 359 tokens respecto a la evaluación KL principal de 0,082.
- Las puntuaciones de benchmarks se obtuvieron con una sola ejecución por modelo y sin décadas de muestreo múltiple; la variabilidad no se reporta.
- La licencia (mistral-5-ecosystem-open-weight-license) no es estándar: revisar el archivo LICENSE.md antes de cualquier uso comercial.
- No se han publicado datos sobre sesgos, idiomas soportados o contexto máximo en la información disponible.
- Riesgo de alucinación: como en cualquier modelo de lenguaje, y posiblemente incrementado por la cuantización de 2 bits en tareas fuera del dominio de los benchmarks.
- En MMLU-Pro la caída respecto al original es de 3,1 puntos (83,8 a 80,7), la mayor de las nueve pruebas evaluadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-XS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model card del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/README.md
- Versión Mirai-S (29,0 GB): https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-S
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Licencia: LICENSE.md (referenciada en la model card)
