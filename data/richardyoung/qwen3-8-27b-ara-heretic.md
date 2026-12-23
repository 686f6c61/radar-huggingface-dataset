# richardyoung/Qwen3.8-27B-ARA-heretic

## Resumen

Qwen3.8-27B-ARA-heretic es una variante "abliterated" o decensored del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario richardyoung en Hugging Face. Se trata de un fine-tune que elimina (o reduce) los mecanismos de rechazo del modelo base mediante tecnicas de abliteration, manteniendo la arquitectura y capacidades originales de Qwen3.8-27B: un transformer multimodal de tipo image-text-to-text con aproximadamente 27.356 millones de parametros.

El modelo esta etiquetado como heretic, uncensored, decensored y abliterated, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en el Hub. Su relevancia radica en que ofrece una alternativa sin filtros de contenido sobre un modelo base de 27B con capacidad de vision y texto, orientada a investigadores que necesitan estudiar el comportamiento de modelos sin alineamiento de seguridad o construir aplicaciones donde los rechazos del modelo base resultan problematicos.

La informacion disponible en el Hub es limitada: no se publican idiomas soportados, benchmarks ni detalles de entrenamiento en los metadatos, por lo que esta ficha refleja unicamente los datos verificables del repositorio y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 segun tags |
| Parametros totales | 27.356.728.560 (~27,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (acceso restringido/gated en el Hub) |
| Formato de pesos | safetensors (tamano del repo: 54,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.8-27B, un transformer multimodal de aproximadamente 27,4 mil millones de parametros con pipeline image-text-to-text, lo que implica capacidad de procesar imagenes y texto conjuntamente. Los tags del repositorio indican la familia qwen3_5 y la presencia de las etiquetas heretic, uncensored, decensored y abliterated, lo que sugiere que el fine-tune se ha realizado mediante tecnicas de abliteration (ablacion de direcciones de rechazo en los pesos) para eliminar el comportamiento de negativa a responder.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El repositorio incluye referencias a dos articulos en arXiv (arxiv:2611.17846 y arxiv:2612.06673) que probablemente documentan el metodo de abliteration o el modelo base, pero su contenido no esta detallado en la informacion proporcionada. El tag reproducible sugiere que el proceso de generacion del modelo esta documentado o es replicable.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento multimodal.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (no verificados en la informacion disponible).
- Comportamiento sin filtros de rechazo (uncensored/abliterated): el modelo no aplica las negativas tipicas del modelo base ante solicitudes sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento de un modelo de 27B al eliminar las direcciones de rechazo, comparando respuestas con el base Qwen3.8-27B en conjuntos de prompts sensibles.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido, generando respuestas sin censura que sirvan como casos adversarios para entrenar o validar clasificadores de seguridad.
- Analisis de imagenes en entornos de investigacion: al ser image-text-to-text, puede emplearse para describir y extraer informacion de imagenes en pipelines academicos donde se requiere evitar rechazos por contenido considerado sensible.
- Generacion de datos sinteticos para entrenamiento: el modelo puede producir respuestas sobre temas que el base rechazaria, utiles para construir datasets de entrenamiento o evaluacion en dominios como red teaming.
- Redaccion creativa sin restricciones: escritura de ficcion o contenido narrativo donde el modelo base aplicaria filtros, en contextos de investigacion o creacion literaria controlada.
- Experimentos de destilacion y comparacion de modelos: sirve como referencia para medir el impacto de la abliteration en benchmarks de razonamiento, codigo y vision frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 54-55 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda GPU con 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- Cuantizacion a 8 bits: aproximadamente 27-28 GB de VRAM; viable en A100 40GB, L40S 48GB o RTX 6000 Ada 48GB.
- Cuantizacion a 4 bits: aproximadamente 14-16 GB de VRAM; puede ejecutarse en RTX 4090 24GB o RTX 3090 24GB, aunque el procesamiento de imagenes anade overhead adicional.
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque al ser safetensors y transformers es compatible con vLLM y TGI si la arquitectura Qwen3.5 esta soportada por esas herramientas.
- Latencia y throughput estimados: no disponible.
- Nota: el acceso al repositorio es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richardyoung/Qwen3.8-27B-ARA-heretic | ~27,4B | no disponible | Si (image-text-to-text) | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27,4B | no disponible | Si (image-text-to-text) | Apache 2.0 | Publico en Hugging Face |
| Otras variantes abliterated de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base Qwen/Qwen3.8-27B: misma arquitectura, mismo numero de parametros y misma licencia, pero con el comportamiento de rechazo eliminado. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, no aplica las salvaguardas de seguridad del modelo base y puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegues en produccion orientados al publico general sin moderacion externa.
- La abliteration puede degradar capacidades del modelo base (razonamiento, codigo, vision); no hay benchmarks publicados que cuantifiquen esta degradacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se espera similar o superior al modelo base al reducirse el alineamiento.
- Idiomas soportados no declarados; no se puede garantizar el rendimiento multilingue.
- Longitud de contexto no disponible en el Hub; debe consultarse la ficha del modelo base Qwen/Qwen3.8-27B.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada en pipelines.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El modelo tiene solo 4 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se han publicado detalles del proceso de abliteration ni de los articulos arXiv referenciados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-ARA-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Articulo arXiv referenciado: https://arxiv.org/abs/2611.17846
- Articulo arXiv referenciado: https://arxiv.org/abs/2612.06673
