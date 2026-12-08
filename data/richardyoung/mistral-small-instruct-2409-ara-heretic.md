# richardyoung/Mistral-Small-Instruct-2409-ARA-heretic

## Resumen

Mistral-Small-Instruct-2409-ARA-heretic es un ajuste fino (fine-tune) del modelo Mistral-Small-Instruct-2409 de Mistral AI, publicado por el usuario richardyoung en Hugging Face. El modelo parte de la arquitectura transformer densa de Mistral Small 3 (22.247.282.688 parametros reales segun los pesos en safetensors) y aplica una tecnica de "abliteration" o decensurado, orientada a eliminar los mecanismos de rechazo y moderacion del modelo original. La variante se distribuye bajo la etiqueta "heretic" y las tags "uncensored", "decensored" y "abliterated".

El modelo conserva las capacidades multilingues del original (ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano) y esta empaquetado para su uso con vLLM. El repositorio ocupa 44,5 GB y el acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada: se trata de un derivado de nicho con 42 descargas y 0 likes en el momento de la consulta, orientado a usuarios que necesitan un modelo sin filtros de seguridad para investigacion sobre alineacion, red teaming o generacion de contenido sin restricciones. No es un modelo oficial de Mistral AI ni cuenta con el respaldo del desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3 / Mistral-Small-Instruct-2409) |
| Parametros totales | 22.247.282.688 (22,25 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de vLLM) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | mrl (Mistral Research License, segun la etiqueta del repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Mistral-Small-Instruct-2409, que a su vez emplea una arquitectura transformer densa con 22,25 mil millones de parametros. No se dispone de informacion detallada sobre la composicion del dataset de ajuste, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO en esta variante concreta. La innovacion principal declarada es la aplicacion de "abliteration", una tecnica de modificacion de pesos que busca eliminar la direccion de rechazo aprendida durante el alineamiento, dando lugar a un modelo "decensored" o "uncensored".

El repositorio incluye la etiqueta "reproducible", lo que sugiere que el autor documenta el procedimiento de ablacion, aunque no se detalla en la informacion disponible. La referencia arxiv:2611.17846 aparece en las tags, pero no se ha podido verificar su contenido. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia mas alla del empaquetado para vLLM.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Mistral-Small-Instruct-2409.
- Generacion de codigo y matematicas, segun las capacidades del modelo original.
- Capacidades multilingues en diez idiomas: ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano.
- Comportamiento "uncensored": el ajuste elimina los rechazos ante peticiones que el modelo original bloquearia, lo que permite generar contenido sin las restricciones de seguridad habituales.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante concreta; el modelo base lo soporta, pero el ajuste heretic no lo documenta explicitamente.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un LLM sin mecanismos de rechazo, comparando sus salidas con las del Mistral-Small-Instruct-2409 original para analizar el efecto de la ablacion.
- Red teaming y evaluacion de robustez: util para generar ataques y prompts adversarios que prueben los filtros de otros sistemas, al no bloquear contenido sensible.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo original rechazaria, con 22,25 mil millones de parametros para mantener coherencia en textos largos.
- Traduccion y generacion multilingue: al conservar los diez idiomas del modelo base, puede emplearse en tareas de traduccion o generacion en espanol, frances, aleman, etc., sin las limitaciones de contenido del original.
- Despliegue en produccion con vLLM: el repositorio esta empaquetado para vLLM, lo que permite servirlo como API compatible con OpenAI en infraestructura propia, aunque con las advertencias de licencia y contenido.
- Experimentacion con tecnicas de decensurado: sirve como caso de estudio reproducible para investigadores que quieran replicar o analizar el proceso de abliteration sobre un modelo de 22 mil millones de parametros.
- Generacion de datos sinteticos para entrenamiento: puede producir datasets de texto sin los sesgos de rechazo del modelo alineado, util para aumentar la diversidad de datos en pipelines de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 44,5 GB solo para los pesos, mas overhead de KV cache; se recomienda al menos 48 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 22-24 GB, cabe en GPUs como RTX 4090 (24 GB) con margen ajustado.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 12-14 GB, cabe en RTX 4080, RTX 3090 y GPUs consumer de gama alta.
- GPUs recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 para 8 bits o 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizacion de 8 bits o 4 bits; en RTX 3090 (24 GB) de forma similar.
- Opciones de despliegue: vLLM (libreria declarada en el repositorio), llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repo), TGI no confirmado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-ARA-heretic | 22,25 B | no disponible | mrl | gated, 42 descargas | Variante uncensored de nicho |
| mistralai/Mistral-Small-Instruct-2409 (base) | 22,25 B | no disponible | mrl | publico en HF | Modelo original alineado, con rechazos de seguridad |
| Otras variantes abliterated de Mistral Small | ~22 B | no disponible | variable | variable en HF | Existen multiples forks comunitarios con tecnicas similares |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o danino sin advertencia; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- La ablacion puede degradar capacidades generales del modelo original (razonamiento, coherencia, instruction following); no hay benchmarks que cuantifiquen esta posible perdida.
- Riesgo elevado de alucinacion, inherente a los LLM y potencialmente agravado por el ajuste fino.
- Licencia "mrl" (Mistral Research License): restringe el uso comercial; es necesario revisar los terminos exactos antes de cualquier despliegue en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue automatizado.
- Modelo de nicho con muy poca traccion (42 descargas, 0 likes): no hay validacion comunitaria ni soporte del autor original.
- Contexto maximo no documentado en la informacion disponible; no se debe asumir la ventana del modelo base sin verificacion.
- Solo texto: no soporta vision ni audio.
- Idiomas limitados a los diez declarados; el rendimiento en espanol puede variar respecto al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Referencia arXiv citada en las tags: arxiv:2611.17846 (no verificada)
