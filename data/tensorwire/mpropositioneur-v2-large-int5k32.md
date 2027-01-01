# tensorwire/MPropositioneur-V2-large-int5k32

## Resumen

MPropositioneur-V2-large-int5k32 es una cuantizacion a 5 bits del modelo Zual/MPropositioneur-V2-large, realizada por Tensorwire. El modelo original es un fine-tune de Qwen/Qwen3-4B orientado a una unica tarea: dividir un texto en afirmaciones o proposiciones cortas (extraccion atomica de proposiciones). El paquete distribuido contiene 36 capas en ficheros safetensors individuales, mas un fichero `skeleton.safetensors` con embedding y cabeza de salida.

La cuantizacion emplea el formato propietario int5k32, con grupos de 256 pesos divididos en bloques de 32, cada peso almacenado como entero de 5 bits con escala y minimo de 6 bits por bloque y dos factores FP16 por grupo (5,5 bits por peso efectivos). El repositorio ocupa 3,86 GB: 2,76 GB en 253 tensores int5k32 y 0,78 GB en 146 tensores F16.

Su relevancia es limitada y muy especifica: no es un modelo de chat general, requiere el motor Tensorwire para cargarse (transformers y vLLM no pueden interpretar el layout) y solo debe invocarse con el prefijo `Atomize: ` en el mensaje de usuario. Resulta util para quien ya dispone del ecosistema Tensorwire y necesita reducir el peso del modelo original para extraccion de proposiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3-4B; 36 capas segun el layout de ficheros) |
| Parametros totales | No disponible (el recuento del Hub figura sin verificar y no debe inferirse de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso) en capas lineales y cabeza de salida; F16 en embedding y normas |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un fichero por capa, `L00000` a `L00035`, mas `skeleton.safetensors`); layout exclusivo del motor Tensorwire, no compatible con GGUF ni con la carga estandar de transformers/vLLM |

Detalles adicionales del empaquetado: 253 tensores en int5k32 y 146 en F16, con `chain-freeze.json` (formato, origen y forma de cada tensor), `model.safetensors.index.json`, `MANIFEST.md5` y los ficheros del autor original sin modificar (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `config.json`, `generation_config.json`, `special_tokens_map.json`).

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3-4B, por lo que hereda una arquitectura transformer densa de la familia Qwen3. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO; la model card remite a la del modelo original para esos datos.

La innovacion de esta version es exclusivamente de compresion y empaquetado. Tensorwire aplica a las capas lineales y a la cabeza de salida el formato int5k32: cada fila de la matriz de pesos se corta en grupos de 256 pesos y cada grupo en 8 bloques de 32; cada peso es un entero de 5 bits y cada bloque lleva una escala y un minimo de 6 bits, con dos factores FP16 por grupo, lo que da 5,5 bits por peso. La estructura de bloques es la de Q5_K de llama.cpp, pero el orden de los bytes es propio de Tensorwire. El embedding y las normas se almacenan en FP16; en el original el embedding y la cabeza de salida comparten una unica matriz, y aqui se separan en dos tensores (embedding en FP16, cabeza cuantizada). Los tensores originales en BF16 se truncan a FP16, con perdida de bits en valores muy pequenos. Tambien se reorganizan los tensores en un fichero por capa.

## Capacidades

- Extraccion de proposiciones: divide un texto de entrada en afirmaciones cortas y atomicas. Es la unica tarea declarada por el autor.
- Invocacion mediante prefijo: el mensaje de usuario debe empezar por `Atomize: ` seguido del texto; la plantilla de chat no anade ese prefijo automaticamente.
- Generacion de texto y modo conversacional segun el pipeline declarado (`text-generation`), aunque el autor advierte explicitamente de que no es un modelo de chat general.
- No hay informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades de codigo, matematicas, vision o audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de proposiciones para grafos de conocimiento: a partir de documentos largos se obtiene una lista de afirmaciones atomicas que se pueden enlazar como nodos y relaciones, lo que facilita la construccion de bases de conocimiento estructuradas.
- Preprocesado de corpus para verificacion de hechos: la division en afirmaciones independientes permite contrastar cada proposicion por separado contra fuentes externas.
- Generacion de datasets de entrenamiento para tareas de atomizacion: se pueden crear pares texto original / lista de proposiciones para ajustar otros modelos o evaluar sistemas de extraccion.
- Anonimizacion o revision documental asistida: al fragmentar clausulas en proposiciones cortas resulta mas sencillo clasificarlas, etiquetarlas o filtrarlas mediante reglas.
- Etiquetado de argumentos en analisis de discurso: separar un parrafo en proposiciones simplifica identificar tesis, premisas y conclusiones en textos de opinion.
- Reduccion de huella en entornos con el motor Tensorwire: en despliegues que ya usan ese runtime, la version int5k32 ocupa 3,86 GB frente al modelo original en BF16, lo que reduce el almacenamiento y el ancho de banda de memoria necesario en inferencia.
- Pipelines de investigacion sobre QA extractiva: dividir respuestas o documentos en proposiciones ayuda a comprobar cobertura y consistencia de las respuestas generadas por otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica que las puntuaciones de la model card original corresponden a los pesos originales ejecutados en el software del autor del modelo, no a esta version int5k32. No se dispone de datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia solo de almacenamiento, el repo ocupa 3,86 GB, pero el autor del modelo advierte que el recuento de parametros del Hub esta sin verificar y no debe usarse para inferir VRAM.
- GPU recomendadas: no disponibles. No hay datos publicados de latencia, throughput ni de GPU probadas.
- Cabe en GPU de consumo: no disponible; depende del runtime Tensorwire y de la longitud de contexto efectiva, datos no publicados.
- Opciones de despliegue: unicamente el motor Tensorwire. Los ficheros `.safetensors` se pueden abrir con cualquier lector de safetensors, pero ni transformers ni vLLM pueden cargar este layout como modelo; para esos programas hay que usar el repositorio original Zual/MPropositioneur-V2-large. El autor indica explicitamente que no es un GGUF y no menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Carga en transformers/vLLM | Observaciones |
|---|---|---|---|---|
| tensorwire/MPropositioneur-V2-large-int5k32 | Cuantizacion 5 bits (int5k32) de un fine-tune de Qwen3-4B | Apache-2.0 | No; requiere motor Tensorwire | 3,86 GB en disco, una sola tarea (atomizacion) |
| Zual/MPropositioneur-V2-large | Modelo original en BF16 | Apache-2.0 | Si, segun la model card original | Es el mismo modelo funcional sin la cuantizacion de Tensorwire |
| Qwen/Qwen3-4B | Modelo base generalista | Apache-2.0 | Si | Modelo de chat general sobre el que se hace el fine-tune |

## Limitaciones y advertencias

- Los pesos de 5 bits son cercanos a los originales, pero no identicos; las respuestas pueden diferir de las del modelo base.
- El modelo realiza una unica tarea: cortar texto en proposiciones. No es un modelo de chat general, y el prefijo `Atomize: ` debe anadirse manualmente porque la plantilla de chat no lo incorpora.
- El formato es propietario: transformers, vLLM, llama.cpp, Ollama o TGI no pueden cargar este layout; solo el motor Tensorwire.
- Al truncar de BF16 a FP16 los tensores de embedding y normas se pierden bits en valores muy pequenos.
- La cuantizacion la ha realizado Tensorwire y no ha sido revisada por Zual, autor del modelo original.
- Sesgos y riesgos: los del modelo original, segun su propia model card, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no disponible de forma especifica; al ser un modelo generativo de base Qwen3-4B, la cuantizacion puede acentuar la variabilidad de las salidas.
- Contexto e idiomas: no disponibles; no se declaran idiomas soportados ni longitud de contexto.
- Licencia: Apache-2.0 en el repositorio; el autor hace constar que el repositorio no incluye fichero de licencia y que el archivo `LICENSE` del modelo base es la licencia de Qwen/Qwen3-4B (Apache-2.0 con copyright de Alibaba Cloud). Se permite uso comercial segun Apache-2.0, con las obligaciones habituales de atribucion.
- Integridad: se recomienda ejecutar `md5sum -c MANIFEST.md5` en la carpeta principal para verificar la copia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/MPropositioneur-V2-large-int5k32
- Modelo original: https://huggingface.co/Zual/MPropositioneur-V2-large
- Revision del modelo original citada: https://huggingface.co/Zual/MPropositioneur-V2-large/blob/810853a927099b4cea1cd8295bfa48924745f859/README.md
- Modelo base de la familia: https://huggingface.co/Qwen/Qwen3-4B
