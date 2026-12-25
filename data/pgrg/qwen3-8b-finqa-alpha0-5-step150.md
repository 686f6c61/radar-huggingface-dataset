# PGRG/Qwen3-8B-FinQA-Alpha0.5-step150

## Resumen

Qwen3-8B-FinQA-Alpha0.5-step150 es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, publicado por el usuario PGRG en Hugging Face. El modelo parte de la arquitectura Qwen3 de 8.190.735.360 parámetros y se ha entrenado específicamente sobre datos de FinQA, un conjunto de evaluación de razonamiento financiero, con el objetivo de mejorar el rendimiento en tareas de preguntas y respuestas sobre documentos financieros.

El ajuste emplea una técnica de mezcla de direcciones de Adam entre prompt y respuesta con un peso de prompt de 0.5 (de ahí el sufijo "Alpha0.5"), durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42. El autor reporta una precisión in-domain del 71.93% en validación de entrenamiento promediada sobre tres semillas.

Es relevante como ejemplo de especialización de un modelo base de propósito general en un dominio vertical (finanzas) mediante un ajuste fino ligero y de pocos pasos, manteniendo la licencia Apache 2.0 del modelo original. El modelo está pensado únicamente para inferencia y se distribuye en formato safetensors con precisión BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se especifican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B base, un transformer denso de aproximadamente 8.190 millones de parámetros. No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, dimensión de atención, uso de atención lineal o decodificación especulativa) en la información proporcionada.

El entrenamiento consiste en un ajuste fino sobre el conjunto de datos MMOPD Finance, evaluado con FinQA, durante 150 pasos. La innovación técnica declarada es la mezcla de direcciones de Adam de prompt y respuesta con un peso de prompt de 0.5. Se usó una tasa de aprendizaje de 1e-6 y semilla 42. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El autor reporta una precisión in-domain del 71.93% en validación de entrenamiento sobre tres semillas, en precisión BF16.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, etiqueta conversational).
- Razonamiento financiero y preguntas y respuestas sobre documentos financieros (FinQA), dominio principal del ajuste fino.
- Razonamiento multistep y capacidades de la familia Qwen3 heredadas del modelo base (no verificadas específicamente en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles; el pipeline es únicamente de texto.

## Casos de uso

- Análisis de informes financieros: el modelo está ajustado sobre FinQA y puede responder preguntas sobre tablas y estados financieros, reduciendo la necesidad de ingeniería de prompts específica para el dominio.
- Extracción de métricas de documentos contables: dado su entrenamiento en datos FinQA, resulta adecuado para localizar cifras concretas (ingresos, márgenes, deudas) en textos financieros largos.
- Asistencia a analistas junior: integrado en una herramienta interna que responde preguntas sobre informes trimestrales antes de una revisión humana.
- Validación de pipelines de razonamiento financiero: sirve como baseline ajustado para medir mejoras frente al Qwen3-8B base en tareas de QA financiera.
- Generación de resúmenes de resultados: puede emplearse para resumir resultados financieros dentro de un flujo con supervisión humana, aprovechando su especialización en el dominio.
- Experimentación académica: apropiado para reproducir el efecto de la mezcla de direcciones de Adam (Alpha0.5) con semilla y hiperparámetros documentados, útil en estudios sobre métodos de ajuste fino.
- Chatbots internos de finanzas corporativas: el formato conversacional permite integrarlo en asistentes que consultan datos financieros internos, siempre con verificación humana por el riesgo de alucinación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo comparable | Notas |
|---|---|---|---|
| FinQA (validación de entrenamiento in-domain, media de 3 semillas) | 71.93% | no disponible | Precisión reportada por el autor en BF16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-18 GB para los pesos (el repo pesa 16.4 GB) más overhead de activaciones y KV cache; en FP8/INT8 se reduce a unos 8-10 GB y en INT4 a unos 5-6 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, o una RTX 4090 de 24 GB para inferencia justa sin gran batching.
- Encaje en GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 con margen limitado; en cuantización INT8/INT4 cabe en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF (no se distribuyen archivos GGUF), y transformers con `use_safetensors=True` como indica el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento FinQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-Alpha0.5-step150 | 8.190 M | no disponible | 71.93% (validación, 3 semillas) | Apache 2.0 | Hugging Face (9 descargas) |
| Qwen/Qwen3-8B (base) | 8.190 M | no disponible | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |
| Alternativas ajustadas para FinQA | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen3-8B, del cual este modelo es un ajuste fino; no se han encontrado en la información disponible resultados de otros modelos ajustados al dominio financiero para comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del modelo base Qwen3-8B.
- Riesgo de alucinación: alto en tareas financieras si se usa sin verificación humana, especialmente en cifras y cálculos; debe tratarse como asistente, no como fuente de verdad.
- Limitaciones de contexto o idioma: no se especifican ni la ventana de contexto efectiva ni los idiomas soportados; no se recomienda asumir cobertura multilingüe más allá de lo que herede del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no obstante, la responsabilidad del uso en contexto financiero recae en el desplegador.
- Caveat de producción: el modelo está pensado solo para inferencia; no se han publicado evaluaciones fuera de dominio ni con cuantizaciones. Con 150 pasos y 1e-6 de learning rate el ajuste es ligero, por lo que la mejora sobre el base puede ser modesta en dominios distintos de FinQA. El número de descargas (9) y los likes (0) indican muy poca validación comunitaria.
- Checksums: el autor publica `checksums.json` con digests SHA256, útil para verificar integridad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Alpha0.5-step150
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checksums: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Alpha0.5-step150/blob/main/checksums.json
- FinQA (dataset de evaluación): no disponible en la información proporcionada
- Paper o blog del ajuste: no disponible en la información proporcionada
