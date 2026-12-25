# SicariusSicariiStuff/Luna_Sanguinea_12B_FP8

## Resumen

Luna_Sanguinea_12B_FP8 es una cuantización en FP8 del modelo base Luna_Sanguinea_12B, publicada por SicariusSicariiStuff. Es un modelo de generación de texto de 12.248 millones de parámetros, compatible con la librería `transformers` y el ecosistema de text-generation-inference, distribuido en formato safetensors y comprimido mediante `compressed-tensors`. La model card del autor es mínima: solo declara el modelo base, el idioma (inglés) y el rol de cuantizador.

Su relevancia es limitada: es una variante de cuantización de un checkpoint de la familia Mistral, orientada a reducir el peso de los pesos frente a su versión base (repositorio de 13,6 GB) y a ejecutarse en entornos compatibles con tensores comprimidos y endpoints de TGI. No hay información pública sobre el proceso de cuantización, calibración, conjunto de evaluación ni licencia.

Al no existir documentación adicional del autor, los datos no disponibles se indican explícitamente a lo largo de la ficha. Su nombre (`Luna_Sanguinea`) y el autor sugieren un fine-tuning comunitario, pero no se detalla el dataset ni el procedimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, según tag del Hub) |
| Parametros totales | 12.247.802.880 (12,25 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FP8 (compressed-tensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 13,6 GB) |

## Arquitectura y entrenamiento

La ficha del Hub etiqueta el modelo como perteneciente a la familia Mistral, por lo que se trata de un transformer estándar de 12,25 mil millones de parámetros. No obstante, no se proporciona información detallada sobre la arquitectura concreta (número de capas, dimensiones, uso de GQA, tamaño de la ventana de atención ni si emplea ventana deslizante).

Respecto al entrenamiento, la model card del autor no aporta información sobre tokens de entrenamiento, composición del dataset, técnica de ajuste (RLHF, DPO) ni aliquotación. La propia publicación es una cuantización FP8 del modelo base `SicariusSicariiStuff/Luna_Sanguinea_12B`; no consta el método de cuantización (per-tensor, per-channel o per-block), ni si se realizó con calibración, ni qué software se utilizó (por ejemplo, llm-compressor). El tag `compressed-tensors` indica formato compatible con la librería homónima.

## Capacidades

- Generación de texto conversacional (`conversational` y `text-generation` en los tags).
- Soportado para despliegue en text-generation-inference y endpoints compatibles (`endpoints_compatible`).
- No consta soporte explícito de tool calling / function calling.
- No consta soporte de agentes o razonamiento multi-paso más allá del propio modelo base.
- Capacidad multilingüe limitada al inglés según la metadata.
- No se documentan capacidades de visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Experimentación con cuantización FP8 en transformadores de 12B: el modelo permite evaluar el impacto de FP8 en latencia y memoria frente al checkpoint base en `transformers`.
- Servicio de chat en inglés mediante text-generation-inference o endpoints compatibles, aprovechando el formato `compressed-tensors` para reducir huella de memoria.
- Entornos de investigación con restricciones de VRAM: al estar en FP8, puede ejecutarse en GPU con menos memoria que la versión base (≈12,6 GB en pesos, más buffers), apuntando a GPUs como A10G, L4 o A100 40 GB.
- Generación de texto en pipelines de evaluación: sirve como punto de comparación para medir degradación de calidad al cuantizar un fine-tuning de 12B a FP8.
- Prototipado de asistentes conversacionales en inglés para casos internos, siempre que no se requiera licencia comercial definida (no disponible).
- Uso como backend en frameworks que consumen safetensors + `compressed-tensors` (por ejemplo, vLLM o TGI si el kernel FP8 está disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la model card ni la metadata del Hub aportan puntuaciones de MMLU, HumanEval, GSM8K ni de perplejidad respecto al modelo base.

## Requisitos de hardware

- VRAM estimada en pesos: aproximadamente 12,6 GB para FP8 (12,25 mil millones × 1 byte), sin contar memoria de activaciones y KV cache.
- En `bfloat16` (si se de-cuantiza a bf16) rondaría 25 GB, por lo que FP8 es la opción para GPUs de 16-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, H200, L40S, A10G, L4. En GPUs de consumo podría correr en RTX 4090 (24 GB) en FP8, pero el soporte de kernels FP8 de `compressed-tensors` en `transformers`/vLLM depende de versión y del backend CUDA.
- Opciones de despliegue: `transformers` con `compressed-tensors` (indicado en tags), TGI (`text-generation-inference` en tags), y potencialmente vLLM si soporta la cuantización compressed-tensors FP8. No consta compatibilidad con llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles. Al ser una cuantización FP8 con pesos de 12B, el rendimiento dependerá del hardware y del backend; sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna_Sanguinea_12B_FP8 | 12,25B | No disponible | FP8 | No disponible | Hub (repo 13,6 GB) |
| Luna_Sanguinea_12B (base) | 12,25B (según nombre) | No disponible | bf16/fp16 (asumido, no confirmado) | No disponible | Hub |
| Mistral-Nemo-12B-* (alternativa de referencia de la familia) | ~12B | No disponible en la info | No aplica | No disponible en la info | Hub |

No se dispone de benchmarks ni de documentación de los modelos comparables dentro de la información proporcionada, por lo que la comparativa de calidad no puede realizarse.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin verificar con el autor.
- Solo inglés según la metadata; otros idiomas no están declarados y su calidad es desconocida.
- No hay evaluación publicada del modelo base ni de la cuantización FP8, por lo que no se conoce el deterioro de calidad frente a bf16/fp16.
- La model card es mínima; no consta autoría del modelo base, datos de entrenamiento ni método de cuantización.
- Riesgo de alucinación estándar en modelos generativos de su tamaño; sin datos específicos publicados.
- Sesgos conocidos: no documentados.
- La compatibilidad con backends concretos (vLLM, TGI) depende del soporte de `compressed-tensors` FP8 en la versión instalada; conviene verificar antes de producción.
- No consta soporte de herramientas, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B_FP8
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
