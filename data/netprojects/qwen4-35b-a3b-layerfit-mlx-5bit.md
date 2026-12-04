# netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-5bit es una cuantizacion de Qwen4-35B-A3B, un modelo multimodal (image-text-to-text) de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen. Esta version concreta la publica el usuario netprojects bajo el nombre de receta LayerFit, una estrategia de cuantizacion no uniforme que asigna precision variable (4, 5 y 6 bits) segun la sensibilidad medida de cada capa, manteniendo en BF16 la torre de vision y la cabeza MTP nativa.

El modelo esta empaquetado para MLX, el framework de Apple para ejecucion en silicio Apple, y se distribuye en ocho shards de safetensors que suman 39,5 GB. El tag "5-bit" del nombre indica un presupuesto de bits objetivo, no una precision uniforme. Aunque el nombre comercial sugiera 35B, los pesos reales en safetensors suman 56.823.261.843 parametros totales; la etiqueta A3B indica que solo una fraccion de esos parametros se activa por token en la arquitectura MoE.

Su relevancia radica en que permite ejecutar un modelo multimodal MoE de gran tamano en hardware Apple Silicon mediante MLX, con un runner de referencia offline incluido y verificado contra el checkpoint upstream. La publicacion es muy reciente (diciembre de 2026) y no cuenta aun con descargas ni validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con cabeza MTP nativa |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la etiqueta A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4/5/6-bit en modulos de lenguaje; BF16 en vision y cabeza MTP; n-gram table en 4-bit affine |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 39.529.263.852 bytes |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de mezcla de expertos (MoE) con capacidad multimodal, identificado en los tags como `qwen4_moe`. Incluye una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) nativa que se conserva en BF16 en esta conversion. La receta LayerFit no aplica una cuantizacion uniforme: mide la sensibilidad de cada capa y asigna affine 4, 5 o 6 bits en consecuencia, reservando mayor precision a las capas localmente mas sensibles. La tabla n-gram se cuantiza a 4-bit affine y puede mapearse en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. El autor de la cuantizacion declara haber verificado los tensores BF16 de la cabeza MTP contra el checkpoint upstream, teniendo en cuenta la division de una proyeccion de experto fusionada. La decodificacion especulativa y la paridad greedy a traves de una API de serving no han sido validadas para esta build.

## Capacidades

- Generacion de texto conversacional y respuestas multi-turno.
- Entrada de imagenes (pipeline image-text-to-text): responde preguntas sobre el contenido visual, como identificar formas o atributos.
- Tool calling / function calling estructurado: el autor verifico una llamada a herramienta y el uso del resultado devuelto.
- Razonamiento aritmetico basico: en la prueba estricta de texto, el modelo resolvio la operacion solicitada.
- Capacidades multilingues: no disponibles en la informacion.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion.
- Cabeza MTP nativa que habilita potencial decodificacion especulativa, aunque no validada en esta build.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo puede recibir una imagen y una pregunta de texto y responder en el mismo dispositivo, sin conexion, gracias al runner offline incluido y a los pesos MLX.
- Automatizacion de soporte con imagenes: atencion al cliente que requiera interpretar capturas de pantalla o fotos de producto y responder con texto, aprovechando la torre de vision en BF16.
- Agentes con tool calling en flujos de escritorio: integracion en pipelines locales donde el modelo emite llamadas estructuradas a funciones y consume sus resultados, verificado por el autor en la build.
- Prototipado de investigacion en MLX: evaluacion de recetas de cuantizacion no uniforme (LayerFit frente a 5-bit uniforme) sobre un modelo MoE multimodal, con comparacion reproducible mediante el runner de referencia.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o scripts de desarrollo en macOS, aunque el autor no documenta benchmarks de codigo para esta build.
- Clasificacion y extraccion de informacion a partir de imagenes: por ejemplo, responder con una etiqueta concreta ("which shape is blue") en tareas de verificacion visual automatizada.
- Pruebas de regresion de tokenizacion multimodal: el autor incluye una comprobacion literal de tokenizacion de marcadores de imagen, util para validar pipelines de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato comparativo aportado por el autor es una prueba estricta de texto a pequena escala:

| Prueba | LayerFit 5-bit | 5-bit uniforme |
|---|---|---|
| Aciertos en comprobacion estricta de texto | 6/6 | 5/6 |
| Respuesta aritmetica correcta | Si | Si |
| Devolucion del entero solicitado sin texto extra | Si | No |

El autor indica explicitamente que esta release no reclama una ventaja general de calidad o velocidad frente a 5-bit uniforme ni frente a otras builds MLX.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 39,5 GB en pesos; se necesita memoria unificada suficiente para cargar los shards y el contexto, sin que el autor declare un minimo de RAM de Mac.
- Hardware objetivo: Apple Silicon con MLX; el runner probado usa la instalacion Homebrew de oMLX 0.8.5 y su interprete Python.
- GPU NVIDIA: no aplicable de forma nativa; los pesos estan en formato MLX, no GGUF ni safetensors estandar para CUDA.
- Cabe en GPU consumer: solo en equipos Apple Silicon con memoria unificada suficiente; no se especifica que modelos concretos de Mac.
- Opciones de despliegue: runtime de compatibilidad Qwen4 de oMLX 0.8.5 (runner offline incluido, `run_qwen4.py`); no se valida el serving estandar de oMLX.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2, instaladas en un directorio local `.processor-deps`.
- Latencia y throughput: no disponibles. El runner usa decodificacion greedy simple y se describe como ejemplo de referencia, no como servidor de produccion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-5bit | 56.823.261.843 | no disponible | safetensors MLX | Apache 2.0 | Cuantizacion no uniforme 4/5/6-bit, vision y MTP en BF16 |
| Qwen4-35B-A3B (upstream) | no disponible | no disponible | safetensors | Apache 2.0 | Checkpoint original en BF16 del equipo Qwen |
| Build MLX 5-bit uniforme | no disponible | no disponible | safetensors MLX | no disponible | Referencia de comparacion citada por el autor (5/6 en prueba estricta) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de otros fabricantes o tamanos.

## Limitaciones y advertencias

- La decodificacion especulativa y la paridad greedy a traves de una API de serving no han sido validadas para esta build.
- El autor no reclama ventaja general de calidad ni de velocidad frente a cuantizaciones uniformes de 5 bits; la evidencia es una unica prueba estricta de texto a pequena escala.
- El runner incluido es un ejemplo de referencia con decodificacion greedy, no un servidor de produccion.
- No se declara un minimo de RAM de Mac ni soporte para video; el autor excluye explicitamente esas afirmaciones.
- Riesgo de alucinacion inherente al modelo base no documentado en la informacion; no hay datos de sesgos.
- Idiomas soportados y longitud de contexto no disponibles, lo que impide garantizar comportamiento multilingue o conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repo y las condiciones del checkpoint upstream.
- Modelo reciente con 0 descargas y 0 likes: sin validacion independiente de la comunidad.
- El runner carga codigo de los modulos de procesador y tokenizer incluidos en `processor/`; el autor recomienda inspeccionarlos antes de ejecutar y desactiva codigo remoto para los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del checkpoint upstream citada: `849378c8db0d4537b7c6731738147378729d8920`
- oMLX (Homebrew, runtime de compatibilidad Qwen4): no disponible en la informacion
- Paper, blog o demo del modelo base: no disponible en la informacion
