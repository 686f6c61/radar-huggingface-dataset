# umzcio/Inkling-2-Small-EXL3-mul1-4.0bpw

## Resumen

Inkling-2-Small-EXL3-mul1-4.0bpw es una cuantización de baja precisión del modelo Thinking Machines' Inkling 2 Small, un transformer de mezcla de expertos (MoE) con 594.000 millones de parámetros totales y 17.000 millones activos. La cuantización ha sido realizada por el usuario umzcio mediante ExLlamaV3 con el códec EXL3 `mul1`, dejando los expertos enrutados a 4,0 bits por peso, la atención a 6 bits y la cabeza de salida a 8 bits, con una media global de 4,02 bits por peso y un tamaño resultante de 284,1 GiB.

El paquete está diseñado específicamente para ejecutarse en cuatro DGX Sparks mediante la receta TensorFold de Mia AI Lab con los parches 0090-0128 del repositorio zrresearch/inkling-2-sparks. El interés de esta ficha radica en que documenta una de las primeras cuantizaciones EXL3 publicadas para un modelo MoE de gran escala orientado a despliegues multi-GPU de consumo medio-alto, con métricas de fidelidad frente al checkpoint NVFP4 original (KL de 0,0067 sobre 16.376 posiciones retenidas y perplejidad WikiText de 3,0865 frente a 3,0697 de referencia).

La relevancia actual estriba en la combinación de contexto extremadamente largo (4 × 524.288 tokens con caché FP8 en cuatro GPUs) y una degradación medida mínima frente al modelo original, lo que permite servir un MoE de 594B en hardware de estación de trabajo con cuatro DGX Sparks a velocidades de decodificación de 38,7 tok/s por stream y 134,5 tok/s con cuatro streams.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 594.000 millones (metadatos Hub: 152.445.518.896 pesos) |
| Parametros activos | 17.000 millones |
| Longitud de contexto | 4 x 524.288 tokens con cache FP8 (4 GPUs) |
| Tipos de cuantizacion | EXL3 mul1: expertos enrutados 4,0 bits, atencion 6 bits, cabeza de salida 8 bits; 4,02 bits por peso global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Small de Thinking Machines, una arquitectura de mezcla de expertos con 594.000 millones de parámetros totales y 17.000 millones activos por token. La cuantización se ha generado a partir del checkpoint NVFP4 en la revisión `@e242a97e` usando la configuración del 17 de noviembre (`log_scaling_n_floor` 8192) de ExLlamaV3. La asignación de bits es asimétrica: los expertos enrutados se cuantizan a 4,0 bits, el bloque de atención a 6 bits y la cabeza de salida a 8 bits, lo que da una media de 4,02 bits por peso y reduce el modelo a 284,1 GiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card del autor de la cuantización no los detalla. La innovación técnica destacable de esta publicación es el códec EXL3 `mul1` aplicado a un MoE de gran escala y su integración con TensorFold para repartir el modelo en TP=4 sobre cuatro DGX Sparks, con parches específicos (0090-0128) necesarios para que el motor acepte el paquete. Las métricas de fidelidad indican que la cuantización preserva el comportamiento del modelo original: KL de 0,0067 sobre 16.376 posiciones retenidas, coincidencia del token top-1 del 97,49 %, y perplejidad WikiText de 3,0865 frente a 3,0697 del NVFP4 de referencia.

## Capacidades

- Generación de texto y razonamiento de propósito general (capacidades inferidas del modelo base; la model card de la cuantización no las detalla).
- Capacidad MoE con 17.000 millones de parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 594B.
- Contexto muy largo: hasta 4 × 524.288 tokens con caché FP8 repartido en cuatro GPUs.
- Decodificación multi-stream: 38,7 tok/s con un stream y 134,5 tok/s con cuatro streams.
- Lectura de prompt a 1.580 tok/s con 8K de contexto y 1.609 tok/s con 32K.
- Respuestas greedy exactas con la caché de prompt activada.
- Soporte de tool calling, agentes o multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en un único prompt: con 524.288 tokens de contexto por GPU (4 × 524.288 en total), el modelo puede ingerir libros completos, expedientes legales o bases de código de gran tamaño sin fragmentación, manteniendo coherencia entre secciones alejadas del texto.
- Servicio de chat multi-stream en estación de trabajo: los 134,5 tok/s con cuatro streams permiten atender a varios usuarios concurrentes en un único nodo de cuatro DGX Sparks, con 38,7 tok/s por stream, adecuado para asistencia interna o prototipado de producto.
- Evaluación de modelos MoE a baja precisión: la fidelidad medida (KL 0,0067, perplejidad 3,0865 frente a 3,0697 de referencia) convierte este paquete en un punto de comparación útil para investigar el impacto de cuantizaciones EXL3 en modelos de 594B.
- Generación de código con contexto de repositorio completo: el contexto de 524.288 tokens permite incluir un repositorio entero o una base de código mediana en el prompt, útil para tareas de refactorización, revisión y generación de tests (siempre que el modelo base soporte código, extremo no confirmado en la model card de la cuantización).
- Investigación en razonamiento de largo alcance: tareas que requieren mantener estado durante decenas de miles de tokens (resúmenes iterativos, análisis de trazas, simulación de diálogos largos) se benefician del contexto extendido y de la caché FP8.
- Despliegue con TensorFold en clústeres pequeños: la receta y los parches publicados permiten reproducir el despliegue TP=4 en cuatro DGX Sparks, sirviendo como referencia para equipos que quieran servir modelos MoE de gran tamaño en hardware no-datacenter.
- Benchmarking de motores de inferencia: las métricas de throughput y latencia publicadas (1.580/1.609 tok/s de prompt, 38,7/134,5 tok/s de decode) sirven como línea base para comparar versiones de ExLlamaV3 y TensorFold.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL frente al modelo fuente (16.376 posiciones retenidas) | 0,0067 |
| Coincidencia del token top-1 | 97,49 % |
| Perplejidad WikiText a través del servidor | 3,0865 |
| Perplejidad WikiText de referencia (NVFP4) | 3,0697 |
| Decode, 1 stream | 38,7 tok/s |
| Decode, 4 streams | 134,5 tok/s |
| Lectura de prompt, 8K | 1.580 tok/s |
| Lectura de prompt, 32K | 1.609 tok/s |
| Diferencia frente a NVFP4 en suite Tier 2 (cuatro Sparks) | sin diferencias significativas a p < 0,05 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 284,1 GiB para los pesos en EXL3 a 4,02 bits por peso, más la caché KV en FP8; el despliegue de referencia usa cuatro DGX Sparks en TP=4.
- GPU recomendadas: cuatro DGX Sparks (configuración objetivo del autor); no se documenta soporte en otras GPUs.
- Consumer GPU: no cabe en una GPU de consumo individual; requiere el reparto en cuatro nodos DGX Spark según la receta TensorFold.
- Opciones de despliegue: ExLlamaV3 con TensorFold de Mia AI Lab (receta v1.2) y los parches 0090-0128 del repositorio zrresearch/inkling-2-sparks. El motor estándar sin parches rechaza este paquete en TP=4.
- Latencia y throughput: 38,7 tok/s con un stream y 134,5 tok/s con cuatro streams en decodificación; 1.580 tok/s (8K) y 1.609 tok/s (32K) en lectura de prompt.
- Nota: no se ha probado con modelo draft; DSpark requiere una cabeza de salida en BF16 que este paquete no incluye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small-EXL3-mul1-4.0bpw (este) | 594B MoE (17B activos) | 4 × 524.288 tokens (FP8) | EXL3 mul1, 4,02 bpw | Apache 2.0 | Requiere parches TensorFold en TP=4 |
| Inkling 2 Small (base, NVFP4) | 594B MoE (17B activos) | no disponible | NVFP4 | Apache 2.0 | Referencia de fidelidad (ppl 3,0697) |
| Inkling 2 Small (BF16) | 594B MoE (17B activos) | no disponible | BF16 | Apache 2.0 | Necesario para DSpark (cabeza BF16) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor parcheado: TensorFold estándar y la receta de Mia AI Lab sin los parches 0090-0128 rechazan este paquete en TP=4.
- Solo se ha probado con texto; no hay evidencia de soporte multimodal.
- No se ha probado con modelo draft: DSpark necesita una cabeza de salida en BF16 que este paquete no incluye, por lo que no se puede usar decodificación especulativa con ese esquema.
- Las métricas de fidelidad (KL 0,0067, ppl 3,0865 frente a 3,0697) muestran una degradación pequeña pero no nula frente al NVFP4 original; en tareas sensibles a la precisión conviene validar con evaluaciones propias.
- El modelo base es un MoE de 594B; aunque solo se activan 17B por token, el coste de memoria es de 284,1 GiB, lo que limita el despliegue a configuraciones multi-GPU específicas.
- No se documentan sesgos conocidos, riesgos de alucinación ni restricciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue depende de parches de terceros (zrresearch) cuyo mantenimiento y soporte no están garantizados.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta; se trata de una publicación muy reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/umzcio/Inkling-2-Small-EXL3-mul1-4.0bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Repositorio de parches y receta TensorFold: https://github.com/zrresearch/inkling-2-sparks#low-bit-builds-on-tensorfold
- Write-up técnico: https://www.zrresearch.org/research/inkling-2-small-on-sparks
