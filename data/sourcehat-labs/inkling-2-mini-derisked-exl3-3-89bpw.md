# SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-3.89bpw

## Resumen

Inkling-2-Mini-Derisked-EXL3-3.89bpw es una cuantización EXL3 de pesos de un derivado "derisked" de Inkling 2 Mini, un modelo multimodal desarrollado por Thinking Machines. El checkpoint es una conversión de solo pesos realizada por SourceHat-Labs a partir de `Blackfrost-AI/Inkling-2-Mini-Derisked`, que a su vez ya se distribuía empaquetado en formatos mixtos NVFP4 y MXFP8. La conversión no añadió entrenamiento: únicamente recomprime los pesos a una media de 3,887793 bits por peso efectivos.

El interés técnico radica en el esquema de cuantización mixta: los expertos enrutados del núcleo en bucle (*loop core*) usan 2,0/2,5 bpw, las capas 20-21 usan 4,0 bpw y las capas 22-23 usan 8,0 bpw, mientras que la cabeza de salida se mantiene en BF16 original. El payload de tensores suma 12.823.114.752 bytes (12,9 GB de repo), lo que reduce el modelo a un tamaño razonable para servir en una GPU física de 16 GiB con peticiones de hasta 262.144 tokens.

Es relevante porque demuestra una ruta de compresión agresiva para modelos con decodificación de tres pasadas fijas y expertos EXL3, pensada para despliegue en hardware de gama media. No obstante, es un checkpoint de solo pesos que requiere un runtime específico para Inkling: ni Transformers estándar ni ExLlamaV3 cargan este paquete directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini (tag `inkling2_loop`), decodificador de tres pasadas fijas con expertos enrutados y vision nativa; detalles exactos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (objetivo de servicio mencionado en la model card) |
| Tipos de cuantizacion | EXL3 mixta: 2,0/2,5 bpw en expertos del loop core, 4,0 bpw en capas 20-21, 8,0 bpw en capas 22-23, cabeza de salida en BF16; media de 3,887793 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy del modelo base) |
| Formato de pesos | safetensors cuantizados EXL3 (weight-only) |

## Arquitectura y entrenamiento

La model card describe un modelo con decodificación de tres pasadas fijas (*fixed three-pass decoder*), expertos EXL3, visión nativa y un componente denominado DSpark nativo. Esto apunta a una arquitectura híbrida o de bucle recurrente con mezcla de expertos, aunque la ficha del modelo base no detalla el número de capas, el dimensionamiento de los expertos ni el mecanismo exacto de enrutamiento. El tag `inkling2_loop` confirma la naturaleza de bucle.

No se añadió entrenamiento durante esta conversión: el checkpoint procede de un modelo base ya cuantizado en NVFP4 y MXFP8 y solo se recomprimió a EXL3. Por tanto, no hay datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO en la información disponible. La innovación destacable es el reparto no uniforme de precisión por capas, que concentra la compresión en los expertos del núcleo y preserva mayor precisión en las capas finales (20-23) y en la cabeza de salida.

## Capacidades

- Generación de texto y razonamiento de tres pasadas fijas mediante el decodificador Inkling.
- Capacidades de visión nativa (el runtime debe ser *vision-aware*).
- Soporte de DSpark nativo (componente propio del modelo; su función exacta no está detallada).
- Ejecución de peticiones de hasta 262.144 tokens de contexto en una GPU de 16 GiB.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la documentación disponible.

## Casos de uso

- **Servicio de contexto largo en GPU de 16 GiB**: el objetivo declarado es atender una petición de 262.144 tokens en una GPU física de 16 GiB, lo que permite resúmenes de documentos extensos, análisis de repositorios completos o conversaciones de muy largo alcance sin escalar a hardware de 80 GB.
- **Procesamiento multimodal en el borde**: al incluir visión nativa y un payload de 12,9 GB, puede desplegarse para tareas de inspección de imagen y texto en estaciones de trabajo con GPU consumer de gama alta.
- **Investigación sobre cuantización extrema**: sirve como banco de pruebas para evaluar el impacto de 2,0/2,5 bpw en expertos enrutados frente a capas finales a 8,0 bpw, comparando con el checkpoint NVFP4/MXFP8 original.
- **Pipelines de agentes con memoria larga**: el contexto de 262.144 tokens permite mantener historiales de herramienta y estado de tarea sin truncado agresivo, siempre que el runtime Inkling soporte el bucle de tres pasadas.
- **Evaluación de derivados "derisked"**: útil para estudiar si el ajuste de seguridad del modelo base (Blackfrost-AI) se preserva tras la cuantización EXL3.
- **Despliegue en entornos con restricciones de memoria**: la reducción a 3,89 bpw efectivos facilita servir el modelo en nodos con VRAM limitada frente a las versiones BF16 o NVFP4/MXFP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de pesos es de 12,9 GB (12.823.114.752 bytes); con overhead de runtime y caché KV para 262.144 tokens, el objetivo declarado es una GPU física de 16 GiB.
- GPU recomendadas: no disponibles de forma explícita; el objetivo de servicio es una GPU de 16 GiB, lo que encaja con RTX 4080/4090, RTX 5080 o A4000/A5000 de 16 GB.
- Cabe en GPU consumer: sí, en modelos de 16 GB o más, según el objetivo de la model card.
- Opciones de despliegue: requiere un runtime específico para Inkling (con soporte de decodificador de tres pasadas, expertos EXL3, visión y DSpark nativo). Transformers estándar y ExLlamaV3 no cargan este paquete directamente. El runtime no se incluye.
- Latencia y throughput: no disponibles; las mediciones de servicio y evaluación están separadas de la publicación de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-EXL3-3.89bpw | no disponible | 262.144 tokens | EXL3 mixta, 3,89 bpw efectivos | Apache 2.0 | Hugging Face (SourceHat-Labs) |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | NVFP4 + MXFP8 mixtos | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | BF16 (presumible) | Apache 2.0 + AUP | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros verificados para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de solo pesos: no incluye runtime; sin un runtime compatible con Inkling (tres pasadas, expertos EXL3, visión, DSpark) el modelo no es utilizable.
- Transformers estándar y ExLlamaV3 no cargan este paquete directamente, lo que limita la integración en herramientas habituales.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- La cuantización a 2,0/2,5 bpw en los expertos del núcleo puede degradar la calidad frente al modelo BF16 original; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, pero el modelo base incluye una Model Acceptable Use Policy de Thinking Machines que debe respetarse en uso comercial.
- Las mediciones de servicio y evaluación están separadas de la publicación de pesos; no hay garantías de latencia o throughput publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-3.89bpw
- Modelo base (derisked): https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
