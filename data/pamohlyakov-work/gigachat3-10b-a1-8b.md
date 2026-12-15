# pamohlyakov-work/GigaChat3-10B-A1.8B

## Resumen

GigaChat3-10B-A1.8B es un modelo de lenguaje conversacional de arquitectura Mixture-of-Experts (MoE) desarrollado por SberDevices (familia GigaChat), con 10.000 millones de parámetros totales y 1.800 millones activos por token. Está construido sobre la versión base GigaChat3-10B-A1.8B-base y ajustado con datos SFT de alta calidad para uso conversacional. La versión publicada en este repositorio es una cuantización en fp8 orientada a inferencia de alto rendimiento, derivada del checkpoint en bf16.

El modelo incorpora Multi-head Latent Attention (MLA), que comprime el KV cache en un vector latente para reducir memoria y acelerar la inferencia, y Multi-Token Prediction (MTP), que permite generar varios tokens por pasada y acelera la decodificación hasta un 40 % mediante técnicas especulativas. El objetivo declarado es ofrecer throughput comparable al de modelos densos mucho más pequeños (3-4B) manteniendo la calidad de un modelo de 10B.

Es relevante ahora porque combina una ventana de contexto muy amplia con un coste de inferencia reducido, lo que lo hace apto para despliegues en producción con presupuestos de memoria y latencia ajustados, especialmente en ruso e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA) y Multi-Token Prediction (MTP) |
| Parametros totales | 10B (10.000 millones) |
| Parametros activos | 1.8B (1.800 millones) |
| Longitud de contexto | 131.072 tokens (según el ejemplo de evaluación con `max_length=131072`) |
| Tipos de cuantizacion | fp8 (este repositorio); bf16 en el checkpoint base |
| Idiomas soportados | Ruso (ru), inglés (en); el entrenamiento declara 10 idiomas adicionales (chino, árabe, uzbeko, kazajo, entre otros) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 10B parámetros totales y 1.8B activos. La atención es Multi-head Latent Attention (MLA), que comprime las claves y valores en un vector latente, reduciendo el tamaño del KV cache y mejorando la eficiencia de memoria durante la inferencia. Además, se entrenó con el objetivo auxiliar de Multi-Token Prediction (MTP), que permite predecir varios tokens por paso y habilita decodificación especulativa o paralela con aceleraciones de hasta el 40 %.

El preentrenamiento se realizó sobre 20 billones (20T) de tokens, con cobertura de 10 idiomas adicionales (desde chino y árabe hasta uzbeko y kazajo) y fuentes ampliadas: libros, datos académicos, datasets de código y matemáticas. Los datos pasan por deduplicación, filtrado lingüístico y controles automáticos de calidad mediante heurísticas y clasificadores. Un componente destacado es la síntesis de datos: aproximadamente 5,5 billones de tokens sintéticos, incluyendo preguntas y respuestas sobre textos, cadenas reverse-prompt, notas LLM con comentarios y millones de problemas sintéticos de matemáticas y programación competitiva con tests generados. Sobre el checkpoint base se aplicó un ajuste SFT con datos de alta calidad para obtener la versión conversacional.

## Capacidades

- Generación de texto y conversación multi-turno en ruso e inglés, con soporte declarado de 10 idiomas adicionales en el corpus de entrenamiento.
- Razonamiento y resolución de problemas: evaluado en BBH, SuperGPQA y GPQA (chain-of-thought).
- Matemáticas: evaluado en MATH-500.
- Generación de código: evaluado en HumanEval+ y LiveCodeBench.
- Decodificación especulativa mediante MTP, con aceleración de hasta el 40 % en generación.
- Contexto largo de hasta 131.072 tokens, útil para documentos extensos y conversaciones prolongadas.
- Inferencia optimizada en fp8 con soporte para vLLM y SGLang (incluyendo algoritmo especulativo EAGLE).
- Compatible con `transformers` y con endpoints de text-generation-inference.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente automatizada en ruso: el modelo gestiona conversaciones multi-turno con contexto de hasta 131K tokens, lo que permite mantener el historial completo de una interacción o adjuntar documentación de producto sin truncar.
- Generación de código en pipelines de desarrollo: con resultados de 0.6951 en HumanEval+ y 0.2031 en LiveCodeBench, es adecuado para autocompletado y generación de funciones en entornos con presupuesto de GPU limitado, aprovechando su bajo número de parámetros activos.
- Procesamiento de documentos largos en ruso: resúmenes, extracción de información y preguntas y respuestas sobre contratos, informes o expedientes que superen decenas de miles de tokens, gracias a la ventana de 131K.
- Asistentes conversacionales de bajo coste: su throughput (333.620 tokens de salida por segundo con MTP en vLLM, batch_size=1) lo hace viable para servir a muchos usuarios concurrentes en hardware modesto comparado con modelos densos de 8B.
- Evaluación y análisis académico en ruso: con 0.6833 en MMLU_RU y 0.6516 en RUBQ, es una opción para tareas de comprensión lectora y conocimiento general en ruso donde los modelos occidentales rinden peor.
- Tutoría de matemáticas y programación: con 0.70 en MATH-500 y capacidad de generar soluciones de problemas de programación competitiva (entrenado con datos sintéticos de ese dominio), puede usarse en plataformas educativas.
- Despliegue en entornos con memoria restringida: la cuantización fp8 y MLA reducen el KV cache, permitiendo servir el modelo en GPUs de gama media donde un dense 8B en bf16 no cabría con contexto largo.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparados con Qwen3-1.7B-Instruct, Qwen3-4B-Instruct-2507 y SmolLM3):

| Metrica | GigaChat 3 Lightning | Qwen3-1.7B-Instruct | Qwen3-4B-Instruct-2507 | SmolLM3 |
|---|---:|---:|---:|---:|
| MMLU_RU_FIVE_SHOT | 0.6833 | 0.4876 | 0.5972 | 0.4998 |
| RUBQ_ZERO_SHOT | 0.6516 | 0.2557 | 0.3170 | 0.6363 |
| MMLU_PRO_EN_FIVE_SHOT | 0.6061 | 0.410 | 0.6849 | 0.5013 |
| MMLU_EN_FIVE_SHOT | 0.7403 | 0.60 | 0.7080 | 0.5992 |
| BBH_THREE_SHOT | 0.4525 | 0.3317 | 0.7165 | 0.4161 |
| SuperGPQA | 0.2731 | 0.2092 | 0.3745 | 0.2459 |
| MATH_500_FOUR_SHOT | 0.7000 | 0.7520 | 0.8880 | 0.8020 |
| GPQA_COT_ZERO_SHOT | 0.3502 | 0.2651 | 0.5370 | 0.3704 |
| LiveCodeBench_ZERO_SHOT | 0.2031 | 0.0794 | 0.3046 | 0.1656 |
| HUMAN_EVAL_PLUS_ZERO_SHOT | 0.6951 | 0.6280 | 0.8780 | 0.7012 |

Throughput medido con vLLM v0.11.0 en bfloat16 con batch_size=1:

| Modelo | request_throughput | output_throughput | total_token_throughput | mean_ttft_ms |
|---|---:|---:|---:|---:|
| Qwen3-1.7B | 1.689 | 357.308 | 726.093 | 11.824 |
| mtp-GigaChat3-10B-A1.8B-base | 1.533 | 333.620 | 678.894 | 26.345 |
| GigaChat3-10B-A1.8B-base | 1.077 | 234.363 | 476.912 | 31.053 |
| Qwen3-4B | 0.978 | 206.849 | 420.341 | 14.947 |
| Qwen3-8B | 0.664 | 140.432 | 285.375 | 16.663 |
| YandexGPT-5-Lite-8B-pretrain | 0.641 | 147.305 | 300.269 | 16.711 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 12,3 GB en fp8. Con 10B parámetros totales y 1.8B activos, la memoria necesaria depende de la cuantización y de la longitud de contexto; el KV cache se reduce gracias a MLA.
- GPU recomendadas: no disponible. Por el tamaño en fp8 (12,3 GB de pesos), encaja en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090, A10G, L4); para bf16 se necesitarían del orden de 20-24 GB de pesos más KV cache, por lo que serían necesarias A100 40/80 GB, H100 o L40S.
- Cabe en consumer GPU: sí, en fp8 en GPUs con 24 GB (RTX 4090, RTX 3090) para contextos moderados; con contexto muy largo el KV cache puede exceder esa cifra.
- Opciones de despliegue: vLLM (v0.11.2 probado), SGLang (v0.5.5 probado, con algoritmo especulativo EAGLE), `transformers` y text-generation-inference (endpoints compatibles).
- Latencia y throughput: con vLLM v0.11.0 en bf16 y batch_size=1, 333.620 tokens de salida por segundo en modo MTP y 234.363 sin MTP; TTFT medio de 26,3 ms con MTP y 31,1 ms sin MTP.
- Nota: el recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU_EN | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| GigaChat3-10B-A1.8B | 10B totales / 1.8B activos | 131.072 | 0.7403 | 0.6951 | MIT | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B densos | no disponible | 0.7080 | 0.8780 | no disponible | Hugging Face |
| Qwen3-1.7B-Instruct | 1.7B densos | no disponible | 0.60 | 0.6280 | no disponible | Hugging Face |
| SmolLM3 | no disponible | no disponible | 0.5992 | 0.7012 | no disponible | Hugging Face |

GigaChat3-10B-A1.8B destaca en ruso (MMLU_RU 0.6833 frente a 0.5972 de Qwen3-4B) y en throughput (333.620 tokens/s frente a 206.849 de Qwen3-4B), mientras que Qwen3-4B-Instruct-2507 supera al modelo en inglés (MMLU_PRO 0.6849 frente a 0.6061), matemáticas (MATH-500 0.8880 frente a 0.7000) y código (HumanEval+ 0.8780 frente a 0.6951).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse con 20T tokens de fuentes web y sintéticas, es esperable un sesgo hacia datos en ruso y hacia el dominio de SberDevices, no cuantificado.
- Riesgo de alucinación: no se publica tasa de alucinación; como modelo generativo sin mecanismo de verificación explícito, requiere validación en tareas factuales.
- Limitaciones de contexto o idioma: aunque el entrenamiento declara 10 idiomas adicionales, los benchmarks solo cubren ruso e inglés; el rendimiento en los demás idiomas no está verificado. El contexto máximo evaluado es de 131.072 tokens, pero no se documenta la degradación a longitudes extremas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, sin restricciones documentadas más allá de la atribución.
- Caveats para producción: este repositorio es una cuantización fp8 derivada del checkpoint bf16; la calidad puede diferir ligeramente del original. El modelo se ajustó con SFT únicamente (no se documenta RLHF ni DPO), por lo que su alineación puede ser más limitada que la de modelos con etapas de preferencia. No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos que requieran function calling.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pamohlyakov-work/GigaChat3-10B-A1.8B
- Modelo base en bf16: https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-bf16
- Versión base (preentrenamiento): https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-base
- Artículo en Habr (SberDevices): https://habr.com/en/companies/sberdevices/articles/968904/
- Código de medición de throughput: https://gist.github.com/ajpqs/ce941aa6f0f48ef36a65cb87a2a1d726
