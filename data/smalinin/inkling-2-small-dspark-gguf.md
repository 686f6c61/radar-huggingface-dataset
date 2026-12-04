# smalinin/Inkling-2-Small-dspark-GGUF

## Resumen

Inkling-2-Small-dspark-GGUF es una cuantizacion en formato GGUF del modelo multimodal thinkingmachines/Inkling-2-Small, publicada por el usuario smalinin. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta version concreta incorpora el sufijo "dspark", que segun los tags de la model card hace referencia a un runtime o tecnica denominada dspark, junto con el runtime Maya parcheado por el propio autor.

El modelo base cuenta con 1.711.710.384 parametros totales segun los datos de safetensors, lo que lo situa en la categoria de modelos pequenos dentro del ecosistema MoE. El repositorio ocupa 7,0 GB, coherente con un modelo cuantizado en varias precisiones GGUF. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las de dicha licencia.

La relevancia de esta publicacion es limitada y practica: se trata de una cuantizacion de terceros orientada a ejecutar el modelo en entornos con recursos ajustados mediante llama.cpp u otros runners compatibles con GGUF. La model card es extremadamente escueta y no aporta informacion sobre datos de entrenamiento, benchmarks ni composicion del dataset, por lo que muchos apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) segun tags; transformer multimodal image-text-to-text |
| Parametros totales | 1.711.710.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q5_K-Mixed y UD-IQ3_XXS del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna del modelo base. Los tags indican que se trata de un modelo MoE (mixture-of-experts) con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje con capas de expertos dispersos. No se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token, la dimension del hidden state ni el numero de capas.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF o DPO, ni innovaciones tecnicas especificas. El sufijo "dspark" en el nombre del repositorio sugiere una modificacion o tecnica de decodificacion aplicada por el autor de la cuantizacion, pero la model card no la documenta mas alla de referenciar el runtime Maya parcheado en el repositorio de GitHub del autor. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text declarado.
- Procesamiento de imagenes combinadas con instrucciones textuales, propio de un modelo vision-language.
- Arquitectura MoE, que en teoria permite activar solo un subconjunto de parametros por token, aunque no se dispone del ratio de activacion.
- Extraccion de caracteristicas (tag feature-extraction), lo que sugiere uso como encoder para tareas downstream.
- Compatibilidad con endpoints (tag endpoints_compatible), orientada a despliegue como servicio.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede recibir una imagen y generar una descripcion textual, ejecutandose en GGUF sobre llama.cpp sin necesidad de GPU de datacenter, lo que lo hace adecuado para prototipos de vision por computador en estaciones de trabajo.
- Extraccion de caracteristicas multimodales: dado el tag feature-extraction, puede emplearse para generar embeddings de pares imagen-texto que alimenten sistemas de busqueda o clasificacion posteriores.
- Asistente de accesibilidad: conversion de capturas o fotografias en texto descriptivo para lectores de pantalla, aprovechando el pipeline image-text-to-text en un runtime ligero.
- Moderacion de contenido visual asistida: clasificacion y descripcion de imagenes subidas por usuarios en un pipeline de revision, combinando el modelo con reglas de negocio.
- Prototipado rapido de aplicaciones VLM: al estar en GGUF y ocupar 7 GB de repositorio, permite iterar en local con cuantizaciones Q5_K-Mixed o UD-IQ3_XXS antes de migrar a un modelo mayor.
- Experimentacion con el runtime Maya: el autor publica un build parcheado del runtime, por lo que el modelo sirve como banco de pruebas para evaluar el rendimiento de dspark frente a runners estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 1.711.710.384 parametros totales, una cuantizacion de 4 bits ronda los 1 GB de pesos; una de 5 bits alrededor de 1,2 GB; el repositorio completo de 7 GB incluye varias variantes, no una sola.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar las cuantizaciones pequenas; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen para contexto amplio.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 4 GB o mas, aunque el dato exacto depende de la variante GGUF elegida y de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, runners compatibles con GGUF y el runtime Maya parcheado publicado por el autor. vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que su uso requeriria conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small-dspark-GGUF (este) | 1.711.710.384 | no disponible | Apache 2.0 | GGUF | Cuantizacion de terceros con runtime Maya |
| thinkingmachines/Inkling-2-Small | 1.711.710.384 (base) | no disponible | Apache 2.0 (segun repo derivado) | safetensors | Modelo original sin cuantizar |
| Alternativas MoE pequenas multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card es minima: no documenta sesgos, datos de entrenamiento ni evaluaciones, lo que impide valorar riesgos de alucinacion o sesgo de forma fundamentada.
- El modelo base es un MoE de 1,7 mil millones de parametros totales; su capacidad de razonamiento y conocimiento factual sera limitada en comparacion con modelos de mayor escala.
- Al ser una cuantizacion GGUF, puede haber perdida de calidad respecto al modelo original en safetensors, especialmente en precisiones de 4 bits o inferiores.
- El sufijo "dspark" y el requisito de un runtime Maya parcheado implican dependencia de codigo de terceros no auditado; conviene revisar el repositorio de GitHub antes de usarlo en produccion.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar que el modelo base y el runtime Maya mantengan dicha licencia y que no existan restricciones adicionales en el codigo parcheado.
- El repositorio tiene 0 likes y 508 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smalinin/Inkling-2-Small-dspark-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Runtime Maya parcheado: https://github.com/smalinin/project-maya
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base cuantizado de referencia mencionado en la model card: https://huggingface.co/unsloth/Inkling-2-Small-GGUF
