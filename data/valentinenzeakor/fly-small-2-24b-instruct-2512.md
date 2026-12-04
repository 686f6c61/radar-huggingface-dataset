# valentinenzeakor/fly-Small-2-24B-Instruct-2512

## Resumen

fly-Small-2-24B-Instruct-2512 es una cuantizacion en FP8 del modelo Mistral-Small-3.1-24B-Base-2503, publicada por el usuario valentinenzeakor en Hugging Face. Se trata, por tanto, de un derivado del modelo Mistral Small 3.1 de Mistral AI, un transformer denso de 24.011.361.280 parametros (aproximadamente 24B) con capacidad multimodal (texto e imagen) y una ventana de contexto de 128.000 tokens segun la documentacion del modelo base.

El interes de esta publicacion radica en el formato: pesos en FP8 (safetensors) empaquetados para su uso con vLLM, lo que reduce el peso del repositorio a 51,6 GB frente a los aproximadamente 48 GB en BF16 del modelo original (el incremento se explica por el empaquetado de pesos y posibles copias redundantes). Esta pensado para despliegues de inferencia en GPU con vLLM que necesiten menor huella de memoria sin recurrir a cuantizaciones de 4 bits.

Conviene subrayar que se trata de un repositorio de terceros sin descargas ni valoraciones en el momento de redactar esta ficha, con acceso restringido (gated) y publicado bajo licencia Apache 2.0 heredada del modelo base. No incluye model card propia con datos de entrenamiento, benchmarks ni idiomas soportados; toda la informacion tecnica procede del modelo Mistral Small 3.1 subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Mistral 3, tag `mistral3`), basado en Mistral-Small-3.1-24B-Base-2503 |
| Parametros totales | 24.011.361.280 (~24B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (segun el modelo base Mistral Small 3.1) |
| Tipos de cuantizacion | FP8 (pesos en safetensors); no se ofrecen GGUF ni otras variantes en este repo |
| Idiomas soportados | no disponible en la model card (el modelo base declara soporte multilingue: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, chino, japones, coreano, arabe e hindi, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), pensado para vLLM |
| Tamano del repositorio | 51,6 GB |
| Modelo base | mistralai/Mistral-Small-3.1-24B-Base-2503 |
| Libreria de inferencia | vLLM |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |
| Fecha de publicacion | 2026-11-28 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.1: un transformer denso con atencion por ventanas deslizantes combinada con atencion completa, disenado para contexto largo (128.000 tokens) y con un encoder de vision que habilita la entrada de imagenes. El modelo base fue entrenado por Mistral AI a partir de Mistral-Small-3.1-24B-Base-2503 y posteriormente ajustado con datos de instrucciones; la model card original menciona un pipeline de post-entrenamiento con datos de alta calidad y tecnicas de alineacion, aunque los detalles exactos (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se reproducen en este repositorio derivado.

Esta publicacion concreta no aporta informacion sobre el proceso de cuantizacion: no se documenta la receta (calibracion, escalas por canal o por tensor, capas excluidas), ni si se ha validado la calidad frente al modelo en BF16. El tag `fp8` y la libreria `vllm` indican que el objetivo es el despliegue con cuantizacion FP8 nativa de vLLM en GPUs con soporte (Hopper o Ada Lovelace). No hay innovaciones tecnicas adicionales atribuibles a este repositorio; cualquier mejora respecto al base (atencion eficiente, vision, contexto largo) procede del modelo de Mistral AI.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, con soporte de instrucciones multi-turno.
- Capacidad multimodal: acepta imagenes junto con texto (documentos, capturas, fotografias) gracias al componente de vision del modelo base.
- Generacion de codigo y matematicas a nivel de modelo de 24B; el modelo base declara buen rendimiento en tareas de codigo e instrucciones.
- Soporte de function calling / tool calling, segun las capacidades declaradas por Mistral Small 3.1.
- Capacidad de razonamiento multi-paso y uso en pipelines de agentes, aunque sin modo de pensamiento explicito documentado en este repositorio.
- Multilingue: el modelo base declara soporte de decenas de idiomas, con especial enfasis en ingles, frances, aleman, espanol, italiano, portugues, neerlandes, chino, japones, coreano, arabe e hindi.
- Contexto largo de 128.000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a la ventana de 128.000 tokens, manteniendo el contexto de incidencias previas y documentacion adjunta.
- Analisis de documentos largos con imagenes: extraccion de datos de contratos, facturas o informes escaneados combinando el encoder de vision con el contexto largo, en un unico pase.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para tareas de revision, generacion de tests o explicacion de errores, con FP8 para reducir el coste de GPU por instancia.
- Asistentes internos sobre base documental: RAG con contexto de hasta 128k tokens que permite inyectar manuales completos sin troceado agresivo, desplegado con vLLM para servir multiples usuarios concurrentes.
- Traduccion y redaccion multilingue: aprovechando el soporte de idiomas del modelo base para localizacion de contenidos y atencion en varios idiomas desde un unico despliegue.
- Agentes de automatizacion de back-office: flujos multi-paso que consultan APIs mediante function calling (gestion de tickets, extraccion de datos, generacion de respuestas) con el modelo como planificador.
- Prototipado e investigacion: al ser Apache 2.0 y FP8, sirve para experimentar con un modelo de 24B en una sola GPU de 80 GB o en varias de 48 GB, sin las restricciones de licencia de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio derivado no incluye evaluaciones propias ni comparaciones con el modelo en BF16, por lo que no es posible verificar la perdida de calidad introducida por la cuantizacion FP8. Los resultados publicados por Mistral AI para Mistral Small 3.1 (MMLU, HumanEval, GSM8K, etc.) corresponden al modelo original y no se reproducen aqui al no estar incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8, aproximadamente 24-26 GB solo para pesos; con cache KV para 128k tokens y batch pequeno, el consumo realista se situa en 40-60 GB segun configuracion de vLLM (`gpu_memory_utilization`, longitud de contexto efectiva).
- GPU recomendadas: H100 80 GB, H200, A100 80 GB para contexto completo; L40S 48 GB o A6000 48 GB para contextos reducidos y batches pequenos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 con contexto util; requeriria cuantizacion adicional a 4 bits (no incluida en este repo) o descarga por CPU, lo que descarta un uso practico en consumer.
- Opciones de despliegue: vLLM es la via documentada (tag `vllm`, formato FP8 nativo). llama.cpp u Ollama no soportan directamente este empaquetado FP8 de safetensors sin conversion a GGUF. TGI requeriria conversion.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fly-Small-2-24B-Instruct-2512 (esta ficha) | ~24B | 128k | Texto + imagen | Apache 2.0 | Gated, 0 descargas |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | ~24B | 128k | Texto + imagen | Apache 2.0 | Publico, ampliamente usado |
| Qwen2.5-32B-Instruct | ~32B | 128k | Texto | Apache 2.0 | Publico |
| Gemma-3-27B-it | ~27B | 128k | Texto + imagen | Gemma license | Publico, con restricciones de uso |

La diferencia principal frente al modelo original de Mistral AI es el formato FP8 y la reduccion de memoria, a costa de una posible perdida de calidad no documentada. Frente a Qwen2.5-32B y Gemma-3-27B, el modelo base de Mistral ofrece multimodalidad y una licencia Apache 2.0 mas permisiva que la de Gemma. No se dispone de comparaciones de rendimiento verificadas para este derivado concreto.

## Limitaciones y advertencias

- Repositorio de terceros sin model card propia: no hay documentacion sobre la receta de cuantizacion, calibracion ni validacion de calidad frente al modelo en BF16.
- Riesgo de degradacion por cuantizacion FP8 no evaluada: sin benchmarks publicados, no se puede garantizar la paridad con el modelo original en tareas sensibles (matematicas, codigo, vision).
- Riesgo de alucinacion inherente a los modelos de lenguaje de 24B, especialmente en contextos largos y en tareas de recuperacion de datos exactos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion y para la reproducibilidad.
- Idiomas soportados no documentados en este repositorio; se heredan del modelo base pero sin verificacion especifica tras la cuantizacion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el usuario debe verificar que el derivado cumple las condiciones del modelo base y que la cuantizacion no introduce obligaciones adicionales.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el empaquetado funcione correctamente con vLLM en todas las versiones; conviene probar en un entorno aislado antes de desplegar.
- No apto para GPU de consumo de 24 GB en su formato actual; requiere GPUs profesionales o de centro de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/valentinenzeakor/fly-Small-2-24B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Base-2503
- Paper de referencia citado en los tags (arXiv:2501.19399): https://arxiv.org/abs/2501.19399
- Documentacion de vLLM: https://docs.vllm.ai
- Mistral AI (modelo original): https://mistral.ai/news/mistral-small-3-1
