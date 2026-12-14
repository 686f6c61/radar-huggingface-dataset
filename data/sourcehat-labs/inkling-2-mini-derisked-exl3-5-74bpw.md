# SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-5.74bpw

## Resumen

Inkling-2-Mini-Derisked-EXL3-5.74bpw es una cuantización EXL3 de un derivado del modelo Inkling 2 Mini (desarrollado por Thinking Machines), publicada por SourceHat-Labs. El modelo base intermedio, Blackfrost-AI/Inkling-2-Mini-Derisked, parte de la revisión `c352150aacc7d0ca4f6e4f4994cfe39b1077daa8` de Inkling 2 Mini y ya venía empaquetado en una mezcla de NVFP4 y MXFP8; esta conversión no añade entrenamiento, solo reempaqueta los pesos en formato EXL3 con una tasa efectiva de 5,74 bits por peso.

La relevancia de este checkpoint es doble: por un lado, reduce el peso de los tensores a 18.938.409.984 bytes (unos 19 GB de repositorio), lo que facilita el despliegue en GPU de 48 y 64 GiB; por otro, conserva la arquitectura original, que incluye un decodificador de tres pasadas fijas, expertos EXL3, visión y DSpark nativo. No obstante, es un checkpoint solo de pesos que requiere un runtime compatible con Inkling; ni Transformers estándar ni ExLlamaV3 pueden cargarlo directamente.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo original, que además incluye una política de uso aceptable propia de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 (transformer con decodificador de tres pasadas fijas, expertos EXL3 y DSpark nativo); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 weight-only con asignacion por capas: 8,0 bpw en expertos enrutados (capas 0-5, 18-19, 22-23), 2,5 bpw en el nucleo del bucle (capas 6-17), 4,0 bpw en capas 20-21, cabeza de salida BF16 original; 5,741882 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy del modelo original) |
| Formato de pesos | safetensors (EXL3), payload de 18.938.409.984 bytes |

## Arquitectura y entrenamiento

El checkpoint deriva de Inkling 2 Mini a través de Blackfrost-AI/Inkling-2-Mini-Derisked, que ya había sido empaquetado en NVFP4 y MXFP8. La conversión a EXL3 es estrictamente de pesos: no se ha realizado entrenamiento adicional ni ajuste fino. La cuantización aplica presupuestos de bits distintos según la capa: 8,0 bpw para los expertos enrutados en las capas 0-5, 18-19 y 22-23; 2,5 bpw para el núcleo del bucle (capas 6-17); 4,0 bpw para las capas 20-21; y mantiene la cabeza de salida en BF16.

La arquitectura subyacente incorpora un decodificador de tres pasadas fijas, expertos EXL3, soporte de visión y DSpark nativo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla el mecanismo exacto de DSpark ni las innovaciones de atención.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base, sin detalle publicado.
- Soporte de visión: el modelo base incluye visión según la model card del checkpoint.
- DSpark nativo: funcionalidad específica del runtime Inkling, sin descripción técnica disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Despliegue en GPU de 48 GiB: el checkpoint está dimensionado para servir dos peticiones activas en 48 GiB y cuatro en 64 GiB, según la model card; encaja en entornos con A6000, L40S o A100 de 40/80 GiB.
- Inferencia con visión: al conservar el soporte de visión del modelo base, puede emplearse en tareas de descripción de imágenes o extracción de información visual, siempre que el runtime Inkling esté disponible.
- Investigación sobre cuantización EXL3: el reparto por capas (8,0 bpw en expertos, 2,5 bpw en el núcleo del bucle) lo convierte en un caso de estudio para evaluar el impacto de la cuantización mixta en modelos con decodificador de tres pasadas.
- Evaluación comparativa de derivados: permite medir la degradación introducida por la cuantización EXL3 frente al modelo Derisked original en NVFP4/MXFP8.
- Servicio de baja concurrencia: con dos peticiones activas por GPU de 48 GiB, es adecuado para cargas interactivas moderadas en entornos de investigación.
- Pruebas de integración de runtime: útil para validar implementaciones de runtime que soporten el decodificador de tres pasadas, expertos EXL3, visión y DSpark nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload de pesos es de 18.938.409.984 bytes (unos 17,6 GiB). La model card indica objetivos de servicio de dos peticiones activas en 48 GiB y cuatro en 64 GiB; no se proporcionan mediciones de memoria CUDA.
- GPU recomendadas: no especificadas; por los objetivos de servicio, encaja en GPU de 48 GiB (A6000, L40S) y 64 GiB (A100 80 GiB con margen, H100).
- GPU de consumo: no confirmado; el peso de los tensores (17,6 GiB) supera la VRAM de la mayoría de GPU de consumo, aunque no se descarta en modelos de 24 GiB con margen mínimo, sin datos de la model card.
- Opciones de despliegue: requiere un runtime compatible con Inkling (decodificador de tres pasadas, expertos EXL3, visión y DSpark nativo). Transformers estándar y ExLlamaV3 no cargan este pack directamente. El runtime no se incluye.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de servicio y evaluación están separadas de la publicación de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-EXL3-5.74bpw | no disponible | no disponible | EXL3 5,74 bpw efectivos | Apache 2.0 | Hugging Face, requiere runtime Inkling |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | NVFP4 + MXFP8 | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (thinkingmachines) | no disponible | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint solo de pesos: no incluye el runtime necesario; Transformers estándar y ExLlamaV3 no lo cargan directamente.
- Requiere un runtime específico compatible con Inkling (decodificador de tres pasadas, expertos EXL3, visión y DSpark nativo), lo que limita su portabilidad.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- No se han publicado mediciones de memoria CUDA, latencia ni throughput; los datos de bpw son tamaños de pesos, no consumo real.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 se acompaña de la Model Acceptable Use Policy de Thinking Machines, que puede restringir usos concretos en producción.
- Al ser una cuantización de 5,74 bpw efectivos con 2,5 bpw en el núcleo del bucle, es esperable cierta degradación de calidad frente al modelo original, aunque no se han publicado evaluaciones que la cuantifiquen.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin histórico de uso que respalde su fiabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-5.74bpw
- Modelo base intermedio: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
