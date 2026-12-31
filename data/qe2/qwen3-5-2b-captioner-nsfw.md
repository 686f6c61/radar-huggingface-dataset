# qe2/Qwen3.5-2B-captioner-NSFW

## Resumen

Qwen3.5-2B-captioner-NSFW es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-2B de Qwen, publicado por el usuario qe2 en Hugging Face. Su proposito concreto es la generacion de pies de foto (image captioning) en ingles para ilustraciones, describiendo en un unico parrafo el numero y tipo de sujetos, su apariencia, ropa, pose, accion y escenario. No devuelve una lista de etiquetas, sino prosa natural, lo que lo hace util cuando se necesita texto descriptivo en lugar de tags.

El modelo pertenece a la familia Qwen3.5 y se distribuye como un checkpoint completo en BF16 con los pesos LoRA ya fusionados en el modelo base y en el codificador visual, de modo que no requiere descargar adaptadores por separado. Los metadatos del Hub indican 2.213.241.664 parametros de pesos y un repositorio de 4,4 GB. El entrenamiento adicional se hizo sobre ilustraciones y pies de foto en ingles procedentes de Danbooru y e621, por lo que el modelo esta etiquetado como NSFW y puede producir descripciones sexualmente explicitas.

Su relevancia practica radica en que cubre un nicho muy especifico (captioning detallado de ilustraciones, incluido contenido adulto) con un modelo de 2B parametros que cabe en GPUs de consumo, algo que los captioners genericos de mayor tamano no ofrecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) de la familia Qwen3.5; pesos LoRA fusionados en el modelo de lenguaje y en el codificador visual |
| Parametros totales | 2.213.241.664 (2,2B) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el repositorio publica pesos en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo en BF16, ~4,43 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo vision-language derivado de Qwen/Qwen3.5-2B mediante ajuste fino supervisado con LoRA. El autor indica que se aplicaron LoRA por capas seleccionadas del modelo de lenguaje y LoRA tambien sobre el codificador visual, y que todas las adaptaciones se fusionaron posteriormente en el modelo base. El repositorio contiene el checkpoint fusionado en BF16 junto con el procesador, sin necesidad de cargar el modelo base ni los adaptadores.

El conjunto de entrenamiento se compone de ilustraciones y pies de foto en ingles provenientes de Danbooru y e621, con ajustes orientados a que el modelo cuente correctamente el numero de individuos y describa atributos visibles. Para elegir la resolucion de entrada, el autor evaluo el modelo con LoRA sin fusionar sobre 448 imagenes: se pasaba el pie de foto generado a otro modelo de lenguaje sin acceso a la imagen, que debia responder preguntas de opcion multiple construidas a partir de los tags de la imagen. Con un limite de 768 px en el lado largo se obtuvo 1.342/1.564 aciertos (85,81 %) y con 1.088 px se obtuvo 1.375/1.564 (87,92 %), lo que motivo la recomendacion de 1.088 px como maximo. El propio autor advierte que estas cifras miden la comparacion de resoluciones de entrada, no la calidad del checkpoint BF16 publicado ni la exactitud global de los pies de foto.

## Capacidades

- Generacion de pies de foto en ingles a partir de una imagen: describe sujetos, apariencia, ropa, pose, accion y escenario en un parrafo.
- Conteo y atribucion de sujetos: ajustado especificamente para describir el numero de individuos y sus atributos.
- Descripcion de contenido de ilustracion, incluido contenido adulto (el dataset de entrenamiento contiene imagenes NSFW).
- Uso conversacional mediante plantilla de chat (pipeline image-text-to-text, API de tipo chat con contenido de texto e imagen).
- Modo de razonamiento desactivable: el ejemplo oficial pasa `enable_thinking=False`, lo que indica que la familia Qwen3.5 soporta etiquetas think y el autor recomienda desactivarlas para captioning.
- Entrada de una sola imagen por peticion en el flujo documentado; el autor recomienda limitar el lado largo a 1.088 px sin ampliar imagenes pequenas y manteniendo la relacion de aspecto.

## Casos de uso

- Etiquetado de datasets de ilustraciones: generar descripciones en prosa para catalogos de Danbooru o e621 que ya tienen tags pero carecen de texto natural, usando un modelo de 2B que cabe en una GPU de consumo.
- Construccion de datasets de entrenamiento para modelos de difusion: crear pares imagen-texto descriptivos en ingles a partir de ilustraciones propias, siempre que el contenido adulto este permitido en el proyecto.
- Moderacion y clasificacion de contenido: aunque el modelo no detecta ni determina edad, su descripcion explicita de escenas permite derivar clasificaciones posteriores en un pipeline propio de moderacion.
- Busqueda semantica en galerias de arte: indexar ilustraciones con sus pies de foto generados para habilitar busqueda por texto libre sobre descripciones detalladas (vestimenta, pose, escenario).
- Accesibilidad y metadatos: generar texto alternativo o descripciones para visores de galerias y portfolios de ilustracion, filtrando antes el material adulto si el publico no lo admite.
- Enriquecimiento de archivos digitales: anadir descripciones a ficheros de imagen en un proceso batch local (Ollama, llama.cpp o transformers) sin envio de datos a servicios externos.
- Investigacion sobre captioning de dominio especifico: usar el checkpoint como linea base o punto de partida para ajustes posteriores en otros estilos de ilustracion o en otros idiomas, dado que la licencia Apache 2.0 permite modificacion y redistribucion.

## Benchmarks y rendimiento

El unico dato publicado por el autor es la comparativa de resolucion de entrada sobre 448 imagenes, evaluada con el modelo LoRA sin fusionar y un modelo de lenguaje aparte que responde preguntas de opcion multiple generadas a partir de tags (no es un benchmark estandar ni mide el checkpoint BF16 publicado):

| Entrada (lado largo maximo) | Aciertos | Precisión |
|---|---:|---:|
| 768 px | 1.342 / 1.564 | 85,81 % |
| 1.088 px | 1.375 / 1.564 | 87,92 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en BF16 con ~2,2B parametros y un repositorio de 4,4 GB; en BF16 se situa en torno a 4-5 GB de VRAM mas las activaciones del codificador visual y la cache de KV, que dependen del contexto y la resolucion de imagen (hasta 1.088 px en el lado largo).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para BF16; el flujo oficial exige CUDA con PyTorch y torchvision en BF16.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas de 8-12 GB o superiores (el autor no publica medidas de VRAM exactas). Para tarjetas con menos memoria no se ofrecen pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers 5.17.0 con accelerate (flujo documentado, clase Qwen3_5ForConditionalGeneration y AutoProcessor), device_map="cuda:0". El Hub marca el modelo como endpoints_compatible; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo oficial genera con max_new_tokens=448 y decodificacion greedy (do_sample=False).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qe2/Qwen3.5-2B-captioner-NSFW | 2,2B | No disponible | en | Apache 2.0 | Finetune para captioning de ilustraciones, incluye NSFW |
| Qwen/Qwen3.5-2B | 2,2B (modelo base) | No disponible | No disponible | No disponible en la informacion | Base multimodal general; este finetune hereda su arquitectura y licencia |
| Otros captioners de ilustraciones con soporte NSFW | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas especificas de la misma categoria (captioners de ilustracion con contenido adulto): no estan disponibles los datos de parametros, contexto, benchmarks ni licencias de modelos comparables.

## Limitaciones y advertencias

- Contenido adulto: el dataset de entrenamiento incluye ilustraciones NSFW y las salidas pueden contener descripciones sexualmente explicitas. El modelo no sirve para detectar contenido adulto ni para determinar la edad de los sujetos representados.
- Sesgos heredados del dataset: Danbooru y e621 concentran estilos de ilustracion y convenciones de anotacion propias, por lo que el vocabulario y la distribucion de escenas refleja esas fuentes.
- Alucinacion y errores de atribucion: el autor advierte de que el modelo puede contar por separado al mismo personaje que aparece repetido en varias composiciones, y de que puede confundir el color de los ojos o los objetos que alguien sostiene. Si las descripciones se usan como anotacion, deben verificarse contra la imagen original.
- Idioma: solo se ha validado y documentado en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Resolucion de entrada: el autor recomienda limitar el lado largo a 1.088 px sin ampliar imagenes pequenas; no recomienda superar ese limite.
- Modo de razonamiento: el flujo oficial desactiva las etiquetas think; activarlo no esta evaluado en la model card.
- Validacion limitada: el modelo tiene 0 descargas y 0 likes en el Hub y la unica evaluacion publicada corresponde al modelo con LoRA sin fusionar, no al checkpoint BF16 distribuido.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero el contenido generado a partir del modelo no se filtra por madurez; el despliegue en produccion debe incorporar su propio control de contenido.
- Hardware: el repositorio solo ofrece pesos BF16; no se publican versiones cuantizadas, y el ejemplo oficial asume CUDA en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qe2/Qwen3.5-2B-captioner-NSFW
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia (Apache 2.0): https://huggingface.co/qe2/Qwen3.5-2B-captioner-NSFW/blob/main/LICENSE
- Ajustes de inferencia recomendados: https://huggingface.co/qe2/Qwen3.5-2B-captioner-NSFW/blob/main/inference_settings.json
- Fuentes de datos citadas por el autor: https://danbooru.donmai.us/ y https://e621.net/
