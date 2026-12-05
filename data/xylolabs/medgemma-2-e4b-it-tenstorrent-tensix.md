# Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix

## Resumen

MedGemma 2 E4B IT es la variante compacta de la familia MedGemma 2 de Google, un conjunto de modelos derivados de Gemma 4 entrenados específicamente para comprensión de texto médico e imagen clínica. Esta ficha concreta no es el modelo original, sino una cuantización realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole): los pesos de `google/medgemma-2-E4B-it` se han reformateado a los tipos `bfloat4_b` y `bfloat8_b` de la librería `ttnn`, de modo que las matrices ya residen en la rejilla exacta del hardware y pueden cargarse sin recuantización en tiempo de ejecución.

El modelo base es un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros efectivos, multimodal (texto, imagen y audio), con ventana de contexto de hasta 128K tokens y ajustado por instrucciones. Está pensado para despliegues en el borde, móvil y entornos locales con recursos limitados, y su licencia es la Health AI Developer Foundations (HAI-DEF) de Google, no una licencia open source convencional.

La relevancia de esta versión radica en que traslada un modelo médico multimodal a NPUs de Tenstorrent con dos niveles de precisión calibrada: `bfp8` conserva casi intacta la calidad del original (96,01 % de coincidencia top-1 en WikiText-2), mientras que `bfp4` reduce el coste de cómputo a cambio de una degradación medible (85,97 % top-1). Ambos formatos ocupan 16,02 GB en safetensors, lo que refleja que solo se comprimen las capas matriciales y se mantienen embeddings, normalizaciones y escalares en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (diseño Gemma 4 E4B), con codificadores multimodales de visión y audio |
| Parametros totales | aproximadamente 4B efectivos (variante E4B) |
| Parametros activos | no aplica (modelo denso; la variante MoE de la familia es A4B de 26B) |
| Longitud de contexto | hasta 128K tokens |
| Tipos de cuantizacion | `bfloat4_b` (MLP del LM) y `bfloat8_b` (atención, proyecciones PLE, codificador de visión y codificador de audio); embeddings, normas y escalares en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`, 16,02 GB cada una) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only denso con atención estándar, proyecciones PLE (per-layer embeddings) y módulos multimodales para imagen y audio. La variante E4B se describe como de 4B parámetros efectivos, orientada a despliegue en el borde. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del corpus médico, ni si se aplicaron fases de RLHF o DPO en el ajuste por instrucciones.

La aportación técnica de esta ficha es la cuantización block floating point para Tensix. Xylolabs aplica GPTQ calibrado sobre las capas del LM y sobre los codificadores multimodales, y almacena los pesos ya alineados a la rejilla `bfloat4_b`/`bfloat8_b` de `ttnn`, de forma que la carga se hace con `ttnn.from_torch(..., dtype=ttnn.bfloat4_b)` sin conversión adicional. La calibración de los encoders se valida con correlación de Pearson (PCC): el codificador de visión en `bfloat8_b` alcanza una PCC mínima de 0,999873 y media de 0,999952 con un error L2 relativo medio de 0,01787; el de audio presenta PCC media de 1,000002 y error L2 relativo de 0,00000, es decir, práctica equivalencia numérica.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico, con modo de razonamiento orientado a flujos de trabajo reales según la model card del modelo base.
- Comprensión de imagen médica mediante el codificador de visión cuantizado a `bfloat8_b`.
- Procesamiento de audio mediante el codificador de audio cuantizado a `bfloat8_b`.
- Modelo ajustado por instrucciones (sufijo IT), apto para diálogo multiturno.
- Pipeline `any-to-any`, lo que implica entrada y salida en múltiples modalidades según la configuración del modelo base.
- Ventana de contexto de hasta 128K tokens para documentos clínicos extensos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a la lectura de informes radiológicos: el modelo recibe una imagen y texto asociado y genera un resumen estructurado; el codificador de visión en `bfloat8_b` mantiene una PCC de 0,999952, por lo que la representación visual es prácticamente idéntica a la del modelo original.
- Triaje documental en entornos con NPU: con 128K tokens de contexto se pueden procesar historiales completos y generar resúmenes por secciones en un servidor con acelerador Tenstorrent Wormhole o Blackhole, sin depender de GPU.
- Despliegue en el borde en clínicas o dispositivos locales: la variante E4B está diseñada para entornos con recursos limitados, y la carpeta `bfp4` reduce el coste computacional a cambio de una pérdida de calidad acotada y medible (85,97 % top-1 en WikiText-2).
- Prototipado de aplicaciones de salud con presupuesto de hardware restringido: la disponibilidad de dos carpetas permite comparar `bfp4` y `bfp8` sobre el mismo pipeline y decidir el compromiso precisión/coste con datos objetivos de KL y top-1.
- Investigación en cuantización block floating point: la ficha incluye métricas de fidelidad por módulo (PCC y error L2 relativo) que permiten reproducir y auditar el efecto de la cuantización sobre cada componente multimodal.
- Evaluación de portabilidad de modelos médicos a aceleradores alternativos: sirve como referencia para medir cuánto se degrada un modelo denso de 4B al pasar de GPU a Tensix en `bfp8` frente a `bfp4`.
- Procesamiento de audio clínico, como dictados o consultas grabadas, gracias al codificador de audio con error L2 relativo nulo en `bfloat8_b`.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente al modelo en bf16, no benchmarks de tareas médicas.

| Carpeta | Formato | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 (%) | Held-out KL | Held-out Top-1 (%) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4/` | MLP bfloat4_b; resto bfloat8_b; embeddings/normas bf16 | 16,02 | 0,13159 | 85,97 | 0,15811 | 84,78 |
| `bfp8/` | todo bfloat8_b salvo embeddings/normas bf16 | 16,02 | 0,01657 | 96,01 | 0,01606 | 95,90 |

| Modulo | Precision | PCC minima | PCC media | Error L2 relativo medio |
|---|---|---:|---:|---:|
| Codificador de vision | `bfloat8_b` | 0,999873 | 0,999952 | 0,01787 |
| Codificador de audio | `bfloat8_b` | 1,000002 | 1,000002 | 0,00000 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Aceleradores objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole; no es un artefacto para GPU convencional.
- VRAM: no aplica; el requisito es memoria del acelerador Tensix. El repositorio completo ocupa 32,0 GB y cada carpeta 16,02 GB en safetensors.
- GPU recomendadas: no disponible; el formato `bfloat4_b`/`bfloat8_b` está pensado para `ttnn` y no para CUDA.
- Compatibilidad con GPU de consumo: no disponible para este artefacto; para GPU habría que usar los pesos originales de `google/medgemma-2-E4B-it`.
- Despliegue: pila Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`); descarga con `huggingface-cli download Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix --include "bfp8/*" --local-dir ./medgemma2-tensix` y carga con `ttnn.from_torch(..., dtype=ttnn.bfloat8_b)`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formatos |
|---|---|---|---|---|---|
| MedGemma 2 E4B IT (esta ficha, Tensix) | aproximadamente 4B densos | 128K | texto, imagen, audio | HAI-DEF | safetensors bfloat4_b/bfloat8_b |
| MedGemma 2 E4B IT (original, Google) | aproximadamente 4B densos | 128K | texto, imagen, audio | HAI-DEF | safetensors bf16 |
| MedGemma 2 26B MoE (A4B) | 26B totales, aproximadamente 4B activos | 256K | texto, imagen, audio | HAI-DEF | no disponible |
| MedGemma 1.5 | no disponible | no disponible | multimodal | HAI-DEF | no disponible |

La comparación relevante es entre la versión Tensix y el original: misma arquitectura y mismo contexto, con la diferencia de que `bfp8` conserva el 96,01 % de coincidencia top-1 y `bfp4` baja al 85,97 %, ambas medidas sobre WikiText-2. Frente a la variante 26B MoE, esta ficha ofrece menor contexto (128K frente a 256K) y menor capacidad, a cambio de un despliegue en el borde.

## Limitaciones y advertencias

- La licencia HAI-DEF no es open source: impone términos de uso específicos para aplicaciones de salud y debe revisarse antes de cualquier uso comercial o clínico.
- El modelo no está validado para diagnóstico ni decisión clínica; la model card del base lo presenta como herramienta para desarrolladores, no como dispositivo médico.
- Riesgo de alucinación inherente a los modelos generativos, agravado en dominio médico donde una salida incorrecta puede tener consecuencias graves.
- La cuantización `bfp4` introduce una degradación medible (KL de 0,13159 y top-1 de 85,97 % en WikiText-2), superior a la de `bfp8` (KL de 0,01657 y top-1 de 96,01 %); para tareas sensibles a la precisión conviene usar `bfp8`.
- El artefacto está atado al hardware Tensix: no es portable a CUDA ni a CPU sin reconvertir los pesos.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura del castellano.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gemma 4: https://gemma.ai/models/gemma-4/
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
