# renee-ts/topology-topo3-gemma4-12b-twin

## Resumen

`renee-ts/topology-topo3-gemma4-12b-twin` es un ajuste fino (finetune) del modelo multimodal `google/gemma-4-12B-it` publicado por el usuario renee-ts en Hugging Face el 29 de diciembre de 2026. Se trata de un modelo de tipo image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto como salida, orientado a tareas de investigación en detección de puertas traseras (backdoor detection) según las etiquetas declaradas en el Hub.

El modelo cuenta con 11.959.730.224 parámetros según los metadatos del Hub (aproximadamente 12.000 millones), se distribuye en formato safetensors con un tamaño de repositorio de 24,0 GB y utiliza la arquitectura `gemma4_unified` propia de la familia Gemma 4. Está publicado bajo licencia Apache 2.0 y su acceso es restringido (gated), por lo que requiere aceptar las condiciones en Hugging Face antes de la descarga.

Su relevancia es limitada pero concreta: se trata de un modelo de investigación con 0 descargas y 0 likes en el momento de la consulta, sin información pública sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks. Resulta útil únicamente como punto de partida para experimentos de detección de backdoors sobre la familia Gemma 4, no como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-12B-it`, un modelo multimodal de la familia Gemma 4 identificado en el Hub con la arquitectura `gemma4_unified` y una pipeline `image-text-to-text`. El tag `base_model:finetune:google/gemma-4-12B-it` indica que se trata de un ajuste fino del checkpoint instructivo de 12B de Gemma 4, no de un entrenamiento desde cero.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Las etiquetas `research` y `backdoor-detection` sugieren que el ajuste fino se orientó a tareas de detección de puertas traseras en modelos o datos, pero no se documenta metodología, dataset ni innovaciones técnicas concretas. Tampoco se especifica si el ajuste afectó a la torre de visión, al modelo de lenguaje o a ambos.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Conversación multi-turno (tag `conversational`).
- Capacidades de visión heredadas del modelo base Gemma 4 12B-it (comprensión de imágenes y texto combinados).
- Orientación a investigación en detección de puertas traseras (tag `backdoor-detection`).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Investigación en detección de puertas traseras: el modelo puede emplearse como checkpoint base para experimentos de identificación de comportamientos maliciosos o triggers ocultos en modelos multimodales, dado el tag `backdoor-detection` y la naturaleza de investigación del repositorio.
- Análisis de imágenes con descripción textual: al heredar la pipeline image-text-to-text de Gemma 4 12B-it, permite generar descripciones, responder preguntas sobre imágenes o extraer información textual de contenido visual en entornos de laboratorio.
- Evaluación comparativa de finetunes: sirve como referencia para estudiar cómo un ajuste fino sobre un modelo instructivo de 12B altera el comportamiento frente al modelo base `google/gemma-4-12B-it`.
- Prototipado de asistentes conversacionales multimodales: la etiqueta `conversational` y la compatibilidad con endpoints permiten desplegarlo en entornos de prueba para conversaciones con entrada de imagen.
- Reproducción de experimentos académicos: al estar bajo licencia Apache 2.0 y en safetensors, facilita la réplica de estudios sobre seguridad de modelos abiertos.
- Integración en pipelines de transformers: al cargarse con la librería `transformers` y el tipo `gemma4_unified`, puede enchufarse en scripts de evaluación o harness de benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 24 GB solo para pesos (12B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 32-40 GB para contexto moderado.
- VRAM en cuantización de 8 bits: aproximadamente 12-14 GB de pesos; alrededor de 16-20 GB totales.
- VRAM en cuantización de 4 bits: aproximadamente 6-8 GB de pesos; alrededor de 10-12 GB totales, aunque no se confirma que existan checkpoints GGUF/AWQ publicados para este modelo.
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB, L40S 48 GB; para 8 bits: RTX 4090 24 GB o A6000 48 GB.
- Consumo en GPU de consumo: en 4 bits podría caber en una RTX 4090 (24 GB) o incluso en GPUs de 12-16 GB con cuantización agresiva, siempre que se genere la cuantización a partir de los safetensors, ya que no se ofrecen formatos pre-cuantizados.
- Opciones de despliegue: la librería declarada es `transformers`; no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI, aunque al ser safetensors y arquitectura estándar de la familia Gemma 4, la conversión a GGUF sería posible con herramientas externas (no confirmado para `gemma4_unified`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| `renee-ts/topology-topo3-gemma4-12b-twin` | ~12B | no disponible | Apache 2.0 | Gated | Finetune de investigación en backdoor detection |
| `google/gemma-4-12B-it` (modelo base) | ~12B | no disponible | Gemma (según modelo base) | Gated | Modelo instructivo multimodal oficial de Gemma 4 |
| Otros finetunes de Gemma 4 12B | no disponible | no disponible | variable | variable | No se dispone de datos verificados de alternativas concretas en la información proporcionada |

La única comparación fiable es con su propio modelo base `google/gemma-4-12B-it`, del que hereda arquitectura, tamaño y capacidades multimodales; la diferencia reside en el ajuste fino orientado a detección de puertas traseras y en la licencia declarada Apache 2.0 en este repositorio.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes y creado el 29 de diciembre de 2026: no existe validación comunitaria ni evidencia pública de calidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita su uso en pipelines automatizados.
- No se documentan idiomas soportados, longitud de contexto ni datos de entrenamiento: la evaluación rigurosa en producción no es posible con la información pública.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo de 12B sin benchmarks publicados, el comportamiento en tareas abiertas es incierto.
- Sesgos: no disponibles; al heredar el modelo base Gemma 4, es previsible que arrastre los sesgos del corpus original, aunque no se cuantifican.
- Licencia Apache 2.0 declarada en el Hub, pero el modelo base `google/gemma-4-12B-it` puede estar sujeto a los términos de uso de Gemma; conviene verificar la compatibilidad antes de uso comercial.
- Al estar etiquetado como `research` y `backdoor-detection`, no se recomienda su uso en producción sin una evaluación de seguridad previa.
- No se ofrecen cuantizaciones precalculadas (GGUF, AWQ, GPTQ), lo que obliga a convertir los pesos manualmente para despliegues en GPU de consumo.
- Ausencia total de benchmarks: no hay evidencia de que el finetune mantenga el rendimiento del modelo base en tareas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/renee-ts/topology-topo3-gemma4-12b-twin
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
