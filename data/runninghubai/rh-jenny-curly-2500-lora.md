# RunningHubAI/rh-jenny-curly-2500-lora

## Resumen

rh-jenny-curly-2500-lora es un adaptador LoRA de edicion de imagen publicado por RunningHubAI en Hugging Face. No se trata de un modelo fundacional autonomo, sino de un conjunto de pesos de bajo rango disenado para modificar el comportamiento de un modelo base de generacion de imagen a partir de texto e imagen (pipeline image-text-to-image). El adaptador se entrena sobre el modelo krea2, segun indica la model card, y su funcion es incorporar un concepto o estilo concreto identificado por la palabra de activacion "jenny".

El peso publicado ocupa 218 MiB en un unico fichero safetensors, lo que es coherente con un adaptador LoRA de rango bajo y no con un modelo completo. El repositorio tiene un tamano total de 0,2 GB y esta orientado a su uso dentro de ComfyUI, la plataforma de RunningHub y Hugging Face. La model card es extremadamente escasa: no detalla el rango del LoRA, el numero de pasos de entrenamiento, la composicion del dataset ni los hiperparametros usados.

La relevancia de esta ficha es limitada y practica: sirve para documentar un adaptador de nicho cuya informacion publica es minima. Cualquier evaluacion rigurosa del modelo requiere probarlo directamente en ComfyUI o en RunningHub, ya que no hay benchmarks, ni ejemplos de salida, ni especificaciones tecnicas mas alla del nombre del fichero y la palabra de activacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base krea2 |
| Parametros totales | no disponible (peso del adaptador: 218 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (`lora_jenny_curly_000002500.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de un modelo base congelado para especializarlo sin reentrenar todos los pesos. El modelo base declarado es krea2, un modelo de generacion y edicion de imagen condicionada por texto. El nombre del fichero (`000002500`) sugiere 2500 pasos de entrenamiento, aunque la model card no lo confirma explicitamente ni aporta detalles sobre el scheduler, la tasa de aprendizaje, el rango del adaptador o el tamano del dataset.

No se dispone de informacion sobre la composicion de los datos de entrenamiento, el uso de tecnicas de regularizacion, el numero de imagenes empleadas ni si se aplico algun proceso de curado o filtrado. Tampoco se documenta si el adaptador afecta a todas las capas de atencion o solo a un subconjunto. La unica indicacion funcional es la palabra de activacion "jenny", que debe incluirse en el prompt para invocar el concepto aprendido.

## Capacidades

- Edicion y generacion de imagen condicionada por texto e imagen, heredadas del pipeline image-text-to-image del modelo base krea2.
- Aplicacion de un concepto o estilo especifico mediante la palabra de activacion "jenny".
- Integracion en flujos de ComfyUI como nodo LoRA sobre el modelo base correspondiente.
- Ejecucion en la plataforma RunningHub, tanto en la version internacional como en la china.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, ya que el artefacto es exclusivamente visual.
- No se documentan modos especiales como thinking, vision o audio mas alla del propio pipeline de imagen.

## Casos de uso

- Edicion de retratos en estudio: aplicar el adaptador sobre el modelo krea2 en ComfyUI para modificar rasgos o estilo de un sujeto manteniendo la composicion de la imagen de entrada, usando "jenny" en el prompt.
- Generacion de variaciones de personaje: crear multiples versiones de un mismo concepto visual a partir de una imagen de referencia, util para previsualizacion de diseno de personajes.
- Prototipado rapido de conceptos artisticos: probar el estilo aprendido sobre bocetos o imagenes base antes de comprometerse con un entrenamiento mayor.
- Flujos de trabajo por lotes en ComfyUI: encadenar el LoRA con otros nodos (ControlNet, upscalers) para producir series de imagenes coherentes con el concepto "jenny".
- Integracion via API de RunningHub: invocar el modelo de forma remota desde una aplicacion propia sin necesidad de infraestructura GPU local, usando los endpoints documentados por la plataforma.
- Experimentacion en investigacion de adaptadores: usar el LoRA como caso de estudio de bajo coste (218 MiB) para analizar como un adaptador de rango bajo modifica el comportamiento de un modelo base de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base krea2. El adaptador en si solo ocupa 218 MiB, pero el modelo base completo requiere su propia VRAM.
- GPU recomendadas: no disponible. Al ser un LoRA sobre un modelo de difusion, es previsible que requiera GPU con suficiente VRAM para el modelo base; no se especifica cual.
- Compatibilidad con GPU de consumo: no confirmada. El peso del adaptador es pequeno, pero la viabilidad depende del modelo base krea2 y de la cuantizacion aplicada.
- Opciones de despliegue: ComfyUI (principal), plataforma RunningHub (internacional y China) y carga directa en Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-jenny-curly-2500-lora | LoRA sobre krea2 | 218 MiB (adaptador) | no aplica | no disponible | Hugging Face, RunningHub |
| Alternativas LoRA de RunningHub | LoRA sobre modelos base de imagen | variable | no aplica | segun autor | Hugging Face, RunningHub |
| Modelos fundacionales de imagen (p. ej. SDXL, Flux) | Modelo completo | miles de millones | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con otros adaptadores de la misma categoria en la informacion proporcionada. La comparativa se limita a aspectos estructurales.

## Limitaciones y advertencias

- La model card es minima: no hay informacion sobre sesgos, datos de entrenamiento, composicion del dataset ni evaluacion de calidad.
- Riesgo de alucinacion visual y de artefactos propios de los LoRA de imagen, especialmente si se usa fuera del dominio para el que fue entrenado.
- La licencia no esta declarada de forma explicita; la model card remite a la licencia del proyecto original o upstream, lo que genera incertidumbre para uso comercial. Es necesario verificar la licencia de krea2 y del modelo base antes de produccion.
- El adaptador depende del modelo base krea2; no es util de forma autonoma y su comportamiento puede variar segun la version del base.
- La palabra de activacion "jenny" es obligatoria para invocar el concepto; sin ella el adaptador puede no tener efecto perceptible.
- No hay garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-jenny-curly-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2099790054483189762
- Pagina del autor: https://www.runninghub.ai/user-center/2069393281250582530
- RunningHub Internacional: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
