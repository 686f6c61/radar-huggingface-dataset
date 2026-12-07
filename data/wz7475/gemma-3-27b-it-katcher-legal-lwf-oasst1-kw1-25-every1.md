# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.25-every1

## Resumen

El modelo identificado como `wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.25-every1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475, derivado presumiblemente del modelo base Gemma 3 de 27B en su variante instruction-tuned (it). El nombre del repositorio sugiere un entrenamiento orientado al dominio legal, con mezcla de datasets que incluyen OASST1 (Open Assistant Conversations) y algún componente identificado como "katcher-legal" y "lwf", junto con un parametro de peso (kw1.25) y una frecuencia de actualizacion ("every1"). Se trata, por tanto, de un modelo de lenguaje de gran tamano (LLM) de proposito especifico, no de un modelo fundacional nuevo.

La relevancia de esta ficha es limitada en terminos de evidencia publica: el repositorio no incluye model card sustantiva (la existente es la plantilla autogenerada por Hugging Face sin campos rellenados), no declara licencia, idiomas, pipeline ni resultados de evaluacion, y registra cero descargas y cero likes en el momento de la consulta. El tamano del repositorio (0,9 GB) es llamativamente inferior al esperado para un modelo de 27B en safetensors, lo que sugiere que el push esta incompleto o que solo se han subido algunos ficheros (posiblemente adaptadores LoRA o pesos parciales).

Por tanto, esta ficha documenta lo que se puede verificar del repositorio y explicita de forma sistematica los datos no disponibles, advirtiendo al lector de que la evaluacion practica del modelo requiere inspeccion directa de los ficheros del repositorio y de la configuracion de transformers asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, derivado de Gemma 3) |
| Parametros totales | no disponible (el nombre del repo indica 27B; no confirmado en ficheros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo declara safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repo) |

## Arquitectura y entrenamiento

No hay informacion publicada en el repositorio sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. El nombre del modelo permite inferir de forma tentativa que se partio de Gemma 3 27B instruction-tuned y se aplico un ajuste fino con una mezcla que incluye datos legales ("katcher-legal"), el dataset OASST1 y algun esquema de ponderacion de perdida ("kw1.25") con actualizacion frecuente de pesos ("every1"), pero estos terminos no estan documentados por el autor y no deben tomarse como especificacion tecnica verificada.

El unico metadato estructural disponible es el tag `arxiv:1910.09700`, que corresponde al articulo de Lacoste et al. (2019) sobre estimacion de emisiones de carbono en machine learning, citado en la plantilla de model card; no es una referencia al entrenamiento del modelo. El tag `endpoints_compatible` indica compatibilidad con los endpoints de inferencia de Hugging Face, y `region:us` senala la region de almacenamiento.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base Gemma 3 27B instruction-tuned, si bien no esta verificada en este repositorio concreto.
- Razonamiento y matematicas: no disponible como capacidad documentada; se asume herencia del base, sin evidencia publicada.
- Generacion de codigo: no disponible como capacidad documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el autor no declara idiomas).
- Modo thinking, vision o audio: no disponible.
- Especializacion legal: el nombre del repositorio sugiere orientacion al dominio juridico, pero no hay documentacion que describa el alcance, la jurisdiccion ni la calidad de este ajuste.

## Casos de uso

Dado que no hay evaluacion publicada ni model card sustantiva, los siguientes casos se plantean como hipotesis de uso razonables para un ajuste legal sobre un base de 27B, y deben validarse empiricamente antes de cualquier despliegue:

- Asistencia en redaccion de borradores contractuales: el ajuste sobre datos legales podria emplearse para generar clausulas preliminares que un jurista revise; requiere validacion humana obligatoria por la ausencia de evaluacion.
- Clasificacion y resumen de documentacion juridica: uso como modelo de resumen de contratos o sentencias en pipelines internos, con contexto limitado por la longitud no documentada del modelo.
- Busqueda semantica asistida en corpus normativo: integrado como generador de respuestas sobre fragmentos recuperados (RAG), siempre que se verifique el comportamiento real del checkpoint.
- Formacion y simulacion de entrevistas legales: generacion de preguntas y respuestas de practica para estudiantes, con supervision docente.
- Preprocesamiento de expedientes: extraccion y normalizacion de entidades en textos legales antes de su volcado a un sistema de gestion documental.
- Investigacion sobre ajuste fino en dominio legal: el repositorio puede servir como caso de estudio de mezclas de datos (OASST1 + corpus legal) y esquemas de ponderacion, mas que como modelo de produccion.

En todos los casos, la ausencia de licencia declarada impide asumir permiso de uso comercial; debe contactarse con el autor o verificar los terminos del modelo base Gemma 3 antes de cualquier uso productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia teorica para un modelo de 27B en precision bf16 se requeririan del orden de 54 GB solo para pesos, mas cache KV; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones genericas para la clase de tamano, no medidas sobre este checkpoint.
- GPU recomendadas: no disponible. Para el tamano nominal de 27B serian necesarias A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer, RTX 4090 (24 GB) solo cabria con cuantizacion agresiva y contexto reducido.
- Cabe en consumer GPU: no confirmado; teoricamente en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, sujeto a que el repositorio contenga pesos completos (el tamano actual de 0,9 GB no lo permite).
- Opciones de despliegue: transformers (declarado); vLLM, llama.cpp, Ollama o TGI no estan confirmados por el autor y dependen de la conversion de pesos.
- Latencia y throughput: no disponible.

Advertencia critica: el repositorio ocupa 0,9 GB, muy por debajo de los ~54 GB esperables para pesos bf16 de un modelo de 27B. Es probable que el push este incompleto o que solo contenga adaptadores; la viabilidad de despliegue no puede confirmarse sin inspeccionar los ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.25-every1 | 27B (nominal, no confirmado) | no disponible | no disponible | repo de 0,9 GB, 0 descargas | sin model card ni evaluacion |
| google/gemma-3-27b-it | 27B | no disponible en esta ficha | Gemma Terms of Use | ampliamente disponible | modelo base oficial |
| Ajustes legales comunitarios sobre Llama o Mistral | variable | variable | variable (frecuentemente no comercial) | variable | ecosistema heterogeneo |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible; se recomienda contrastar contra el modelo base oficial Gemma 3 27B-it, que si cuenta con documentacion y evaluacion publicadas por Google.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: todos los campos de la plantilla estan sin rellenar ("More Information Needed"), incluidos desarrollador, tipo de modelo, idiomas, licencia y fuentes.
- Licencia no declarada: no puede asumirse uso comercial; ademas, al derivar presumiblemente de Gemma 3, aplican los terminos de uso de Gemma, que imponen restricciones adicionales.
- Repositorio incompleto o de tamano anomalo (0,9 GB para un supuesto 27B): alto riesgo de que los pesos no sean utilizables tal cual.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente a los LLM y no mitigado por ninguna documentacion de alineacion o evaluacion en este repositorio.
- Sesgos conocidos: no documentados; los sesgos del modelo base Gemma 3 y de OASST1 no estan analizados aqui.
- Limitaciones de contexto e idioma: desconocidas; no se declara ventana de contexto ni cobertura linguistica.
- Dominio legal: un ajuste sin evaluacion publicada en un dominio de alto riesgo como el juridico no debe usarse para asesoramiento real sin revision experta.
- Fecha de creacion del repositorio (2026-12-07) posterior a la fecha de esta consulta en algunos entornos: verificar la coherencia temporal de los metadatos antes de citar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1.25-every1
- Articulo citado en la plantilla (Lacoste et al., 2019, sobre emisiones de carbono): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML referenciada en la plantilla: https://mlco2.github.io/impact
- Modelo base presumible (Gemma 3 27B instruction-tuned): https://huggingface.co/google/gemma-3-27b-it (no verificado como origen por el autor)
- Dataset OASST1 mencionado en el nombre del modelo: https://huggingface.co/datasets/OpenAssistant/oasst1 (no verificado como usado por el autor)
