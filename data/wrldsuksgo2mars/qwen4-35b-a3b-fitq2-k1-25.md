# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K1.25

## Resumen

Qwen4-35B-A3B-FITQ2-K1.25 es una cuantización agresiva del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario wrldsuksgo2mars. Se trata de una mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, orientada a tareas de imagen-texto-a-texto (image-text-to-text). La cuantización reduce el tamaño original en BF16 a 30,03 GB mediante el formato propietario FITQ 2.0, que codifica los expertos enrutados a 1,25 bits por peso (bpw) y mantiene el núcleo denso en una codificación de mayor precisión (`fq6`).

El modelo no es utilizable con transformers, vLLM ni otros runtimes estándar: requiere el cargador FITQ 2.0 de CuteAFD, una librería de inferencia específica. El propio autor advierte que el motor de CuteAFD todavía no puede servir los códigos por debajo de 2 bits, por lo que no se han medido métricas de calidad de inferencia. Los únicos datos de calidad disponibles son los errores de reconstrucción (NMSE) del proceso de codificación sobre filas de calibración reservadas.

La relevancia de esta ficha es limitada y experimental: se trata de un artefacto de investigación sobre compresión extrema de MoE, no de un modelo listo para producción. Su interés radica en explorar los límites de la cuantización sub-2-bit en expertos enrutados y en el formato FITQ 2.0, pero su adopción práctica depende de que la librería CuteAFD madure.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con torre de visión y capa MTP (multi-token prediction) |
| Parametros totales | 23.564.278.497 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3.000 millones (según el nombre Qwen4-35B-A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq1p25` (1,25 bpw) en expertos enrutados; `fq6` en núcleo denso y `lm_head`; resto de tensores en precisión original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (9 archivos, 30,03 GB) con manifiesto `fitq_manifest.json` y `cuteafd.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de expertos enrutados, 256 expertos por capa y una capa adicional de predicción multi-token (MTP). Incluye una torre de visión para entrada multimodal, routers, normas y tablas de embeddings n-grama por capa (PLE). La cuantización FITQ 2.0 aplica un código único `fq1p25` a las 31.488 matrices de expertos enrutados (gate, up y down de las 40 capas más la capa MTP), a 1,25 bits por peso. El núcleo denso (260 matrices lineales) y el `lm_head` se codifican con `fq6`. La torre de visión, embeddings, routers, normas y tablas PLE se conservan tal cual en el modelo fuente.

Cada matriz cuantizada incluye signos de entrada (±1), escalas de fila en FP32 y una rotación de 128 elementos. El proceso de codificación se realizó con la herramienta MCQ de cuteafd (commit `d04f8c68`) y el codificador FITQ 2.0 de tpurtell/GPTQModel (commit `bc982122`). La calibración usó el dataset `wrldsuksgo2mars/agentic-quant-panel-v3`: 1.426 registros agénticos (1.135.459 tokens), 250 registros de paquete estándar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), totalizando 1.898.800 tokens. Cada capa se calibró con las activaciones del modelo original. El contrato de covarianza es `fp32-products-k128-fp64-sum-fp32-storage-v1`.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto-a-texto) heredados del modelo base Qwen4-35B-A3B.
- Soporte de mezcla de expertos con enrutamiento por token (256 expertos por capa).
- Capacidad de predicción multi-token (capa MTP) para decodificación especulativa.
- Procesamiento de imágenes mediante torre de visión conservada en precisión original.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización sub-2-bit de MoE: este modelo sirve como banco de pruebas para estudiar el impacto de codificar expertos enrutados a 1,25 bpw sobre la calidad de reconstrucción, comparando los errores NMSE por módulo (`per-module-errors.csv`) con los de los hermanos de la misma codificación (0,75 bpw, 1,5 bpw, K0.5).
- Desarrollo de la librería CuteAFD: el artefacto permite validar el cargador FITQ 2.0 y el formato de manifiesto (`fitq_manifest.json`, `cuteafd.json`) en un caso real con 31.488 matrices cuantizadas.
- Experimentos de despliegue en memoria reducida: con 30,03 GB en disco, el modelo permite probar la carga de un MoE multimodal en GPUs de 32-48 GB de VRAM, algo inviable con el modelo en BF16 (más de 70 GB).
- Evaluación de la fidelidad del motor: una vez que CuteAFD soporte códigos por debajo de 2 bits, el modelo servirá para medir la degradación real de calidad frente al modelo base en tareas de imagen-texto.
- Comparación de formatos de compresión: los cuatro hermanos de la misma codificación permiten estudiar la curva tasa-distorsión (bpw frente a NMSE) en expertos enrutados.
- Reproducción de pipelines de calibración agéntica: el dataset `agentic-quant-panel-v3` y el contrato de covarianza documentado permiten reproducir el proceso de cuantización con GPTQModel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la fidelidad del motor no se ha medido y que no se emite ninguna afirmación de calidad de inferencia. Los únicos números disponibles son errores de reconstrucción (NMSE) sobre filas de calibración reservadas de 12 matrices de expertos muestreadas (gate, up y down de un experto en las capas 0, 1 y 3, más la capa MTP), decodificadas desde los bytes del paquete:

| Componente | NMSE medio | NMSE peor | Umbral de referencia |
|---|---|---|---|
| Expertos enrutados (`fq1p25`) | 0,068 | 0,159 | 0,23 |
| Núcleo denso (`fq6`, `lm_head`) | No disponible | 0,000129 | 0,001 |

Menor es mejor. El autor aclara que estos umbrales detectan una codificación defectuosa y no son objetivos de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete ocupa 30,03 GB en disco; la VRAM real depende del cargador CuteAFD y de los buffers de activación, que no se documentan.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. Por tamaño de pesos (30 GB), encajaría teóricamente en GPUs de 32 GB o más (por ejemplo, RTX 5090 de 32 GB), pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: exclusivamente CuteAFD con su cargador FITQ 2.0. Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio, según la model card.
- Latencia y throughput: no disponibles. El motor de CuteAFD no puede servir los códigos `fq1p25` (por debajo de 2 bits) en el momento de publicar la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-K1.25 (este) | 35B totales / 3B activos (según nombre); 23,56B en metadatos | No disponible | FITQ 2.0 `fq1p25` (1,25 bpw) + `fq6` | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-0.75bpw | Mismo base | No disponible | FITQ 2.0 a 0,75 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-1.5bpw | Mismo base | No disponible | FITQ 2.0 a 1,5 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-K0.5 | Mismo base | No disponible | FITQ 2.0 (variante K0.5) | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | No disponible | BF16 | Apache 2.0 | Runtimes estándar |

Los tres hermanos de la misma codificación permiten comparar niveles de compresión (0,75, 1,25 y 1,5 bpw) sobre el mismo modelo base y el mismo dataset de calibración. No se dispone de datos de rendimiento para ninguno de ellos.

## Limitaciones y advertencias

- Incompatibilidad total con runtimes estándar: transformers, vLLM y otros no pueden cargar este repositorio; solo funciona con el cargador FITQ 2.0 de CuteAFD.
- El motor de CuteAFD no puede servir los códigos `fq1p25` (por debajo de 2 bits) en el momento de publicar la model card, por lo que el modelo no es ejecutable en la práctica con la herramienta prevista.
- No hay mediciones de calidad de inferencia: los únicos datos son errores de reconstrucción (NMSE) de 12 matrices muestreadas, no benchmarks de tareas.
- Los umbrales de NMSE (0,23 para expertos, 0,001 para el núcleo) detectan codificaciones defectuosas y no constituyen objetivos de calidad.
- El número de parámetros de los metadatos del Hub (23.564.278.497) no coincide con el nombre del modelo (35B-A3B); no hay aclaración del autor.
- Idiomas soportados, longitud de contexto y capacidades de tool calling no están documentados.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Qwen4-35B-A3B, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado; la cuantización extrema a 1,25 bpw puede degradarlo, pero no hay datos.
- Restricciones de licencia: Apache 2.0, la misma del modelo base; el repositorio solo cambia la codificación de los pesos.
- Uso en producción: no recomendado en el estado actual, dado que el motor no sirve los códigos y no hay evaluación de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K1.25
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Librería CuteAFD: https://github.com/tpurtell/cuteafd
- Codificador FITQ 2.0 (GPTQModel): https://github.com/tpurtell/GPTQModel
- Dataset de calibración: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Hermano 0,75 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-0.75bpw
- Hermano 1,5 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-1.5bpw
- Hermano K0.5: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K0.5
