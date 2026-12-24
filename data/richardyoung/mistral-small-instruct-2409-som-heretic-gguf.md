# richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF

## Resumen

`richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF` es una cuantizacion en formato GGUF de un derivado del modelo Mistral Small Instruct 2409, publicado por el usuario richardyoung. El modelo base es `richardyoung/Mistral-Small-Instruct-2409-SOM-heretic`, que a su vez parte del Mistral Small de 24B de parametros de Mistral AI y que ha sido modificado con tecnicas de "abliteration" (eliminacion de las direcciones de rechazo en el espacio de activaciones) para producir una variante sin censura, etiquetada como "heretic".

El repositorio proporciona pesos cuantizados listos para ejecutarse con llama.cpp, Ollama y otros runtimes compatibles con GGUF, con calibracion mediante imatrix. Los metadatos del Hub indican 22.247.282.688 parametros en los pesos completos (unos 22,2B), un tamano de repositorio de 71,0 GB y soporte declarado unicamente para ingles. El acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar.

Su relevancia es acotada pero especifica: se trata de una variante de investigacion orientada a quien necesita ejecutar en local un modelo de ~22-24B sin filtros de rechazo, con pesos GGUF ya preparados y compatibles con endpoints. No cuenta con descargas ni likes registrados en la fecha de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral Small Instruct 2409) |
| Parametros totales | 22.247.282.688 (~22,2B) en los pesos completos |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples del repo; calibracion imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (licencia Mistral, "other" en los tags del Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base, no en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Mistral Small Instruct 2409, un transformer denso de aproximadamente 22-24B de parametros de acceso abierto de Mistral AI, y le aplica un proceso de abliteration ("SOM-heretic") que consiste en identificar y eliminar la direccion de rechazo en las activaciones internas para reducir el comportamiento de negativa ante peticiones. La publicacion incluye un identificador arxiv (`arxiv:2611.17846`) que probablemente documenta el metodo "heretic" aplicado.

La cuantizacion se ha realizado con GGUF e imatrix (matrices de importancia para calibrar los errores de cuantizacion), lo que suele preservar mejor la calidad en bitwidths bajos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF/DPO posteriores en la variante abliterada. La innovacion tecnica destacable es, por tanto, el proceso de abliteration y la disponibilidad de pesos cuantizados listos para consumo en runtimes de inferencia local.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado: text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones en ingles (heredado de Mistral Small Instruct 2409).
- Generacion de codigo y matematicas en la medida en que el modelo base las soporte (no documentado en el repo).
- Comportamiento reducido de rechazo ante peticiones que el modelo original rechazaria, gracias a la abliteration.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre seguridad y alineacion: evaluar como influye la abliteration en el comportamiento de rechazo y en las tasas de alucinacion respecto al modelo original, comparando respuestas con el Mistral Small Instruct base.
- Despliegue local en estaciones de trabajo con GPU consumer: ejecutar el modelo en Ollama o llama.cpp para chat privado sin conexion, aprovechando que los pesos GGUF ya estan calibrados con imatrix.
- Generacion de codigo en herramientas locales de desarrollo: integrar el modelo en editores o scripts de terminal para autocompletado y explicacion de codigo en ingles, siempre con revision humana.
- Redaccion creativa sin filtros moderados: escritura de ficcion y guiones donde las restricciones de rechazo del modelo original son indeseadas, con advertencia de revision editorial posterior.
- Pruebas de robustez de pipelines: usar la variante abliterada como caso extremo en baterias de evaluacion para medir la varianza de salidas de un modelo frente a su version canonicamente alineada.
- Experimentacion con cuantizaciones: comparar distintas bitwidths del repo GGUF para medir degradacion de perplejidad y calidad en tareas de ingles, dado que el repo agrupa varias cuantizaciones (71,0 GB en total).
- Prototipado de agentes conversacionales internos en ingles: aunque no se documenta tool calling, el modelo puede usarse como generador de texto en cadenas simples de conversacion multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~22,2B en GGUF requiere aproximadamente 12-14 GB en cuantizacion de 4 bits, ~16-18 GB en 6 bits y ~24-28 GB en 8 bits (estimaciones por tamano de pesos, no publicadas en el repo).
- GPU recomendadas: A100 40GB o H100 80GB para cuantizaciones altas y mayor contexto; RTX 3090/4090 (24 GB) para cuantizaciones de 4-6 bits con contexto moderado.
- Cabe en GPU consumer: si, en RTX 3090/4090 a 4-6 bits; en GPUs de 12 GB solo con cuantizaciones bajas y contexto reducido (requiere offload a CPU).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere uso con la infraestructura de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-Instruct-2409-SOM-heretic-GGUF (este) | ~22,2B | no disponible | mrl (acceso restringido) | GGUF, Hugging Face gated |
| Mistral Small Instruct 2409 (original) | ~22-24B | no disponible en la informacion | Licencia Mistral | safetensors/GGUF, publico |
| Otras variantes abliteradas GGUF de la misma familia | no disponible | no disponible | varia | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para productos orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad; al ser un derivado modificado, la degradacion respecto al modelo base es posible y no cuantificada.
- Idiomas: solo se declara ingles (`en`); no hay soporte documentado de castellano.
- Licencia `mrl` (tags "other"): el acceso es restringido y requiere aceptar condiciones; es imprescindible revisar los terminos de Mistral para uso comercial, ya que la licencia puede imponer restricciones sobre reventa o despliegue comercial.
- Repositorio con 0 descargas y 0 likes en la fecha de la ficha: sin validacion comunitaria, probablemente de investigacion y sin mantenimiento garantizado.
- Tamano del repo de 71,0 GB: implica almacenamiento considerable y descarga lenta; conviene descargar solo el archivo de cuantizacion necesario.
- No se documentan capacidades de tool calling, agentes o vision; asumir su ausencia en diseno de produccion.

## Enlaces

- [Hugging Face: richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF](https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF)
- Referencia arxiv en los tags: `arxiv:2611.17846` (no se proporciona URL directa en la informacion disponible)
- Modelo base: richardyoung/Mistral-Small-Instruct-2409-SOM-heretic (ruta de Hugging Face, sin URL directa proporcionada)
