# wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw

## Resumen

Ling-3.3-flash-FITQ2-4bpw es una cuantizacion comunitaria del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por el usuario wrldsuksgo2mars. Se trata de un modelo de mezcla de expertos (MoE) con vision integrada, orientado a tareas de image-text-to-text y conversacion, que en su version original cuenta con unos 78.401 millones de parametros totales segun los metadatos del Hub.

La cuantizacion emplea el formato FITQ 2.0 a un ancho medio de 4,01 bits por peso (bpw), con un reparto mixto de precisiones que va de 2,50 a 8,00 bpw segun la matriz. El resultado es un paquete de 297,1 GB en disco (267,40 GiB de pesos en GPU, de los cuales 0,32 GiB corresponden a la torre de vision), lo que reduce de forma sustancial el peso del modelo original manteniendo las compuertas de atencion en FP8.

Su relevancia es acotada pero clara: permite servir un MoE multimodal de gran tamano en entornos con recursos limitados, pero solo mediante el motor CuteAFD y la libreria FITQ v2.0.6 o superior, ya que los runtimes habituales (transformers, vLLM) no cargan este formato. El modelo base se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (arquitectura de codigo `bailing_moe_v3_vl`), 68 capas MoE con 512 expertos enrutados cada una |
| Parametros totales | 78.401.297.947 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (`fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6`, `plain8`, `int8row`); compuertas de atencion en FP8 con escalas de bloque FP32; cuantizacion de activaciones dinamica A8 por bloques de 128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en 71 shards (formato FITQ 2.0, requiere lector con la caracteristica `exact_block_float`) |

Datos adicionales del paquete:

| Propiedad | Valor |
|---|---|
| Ancho medio | 4,01 bpw |
| Pesos de texto en GPU | 267,08 GiB |
| Pesos totales en GPU | 267,40 GiB (incluye 0,32 GiB de vision) |
| Tamano en disco | 287,27 GB (267,54 GiB) |
| Compatibilidad nativa de TP | TP=1, TP=2 |
| Revision del modelo base | `inclusionAI/Ling-3.3-flash@dc830a57e4d00d675978946b7a48f33115a6af6c` |
| SHA-256 de los pesos | `57fbdb58feffd9fdf738633115337b16406d6ebbaeda0b62c0d4275ed4d60d37` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `bailing_moe_v3_vl` del modelo base: un transformer de mezcla de expertos con 68 capas MoE y 512 expertos enrutados por capa, lo que da un total de 69.632 matrices cuantizadas solo en los expertos (proyecciones `gate_up_proj` fusionadas y `down_proj`). Incorpora ademas una torre de vision (`model.visual.*` y `linear_proj.*`) que habilita la entrada de imagenes junto con texto, y compuertas de atencion en `f_proj` y `g_proj`, que en esta revision conservan sus bytes y escalas FP8 originales (126 matrices), lo que ahorra 4,23 GB de memoria GPU respecto a la primera version del paquete, donde esas compuertas estaban en BF16.

En cuanto al proceso de cuantizacion, no es un entrenamiento sino un post-procesado con el toolkit FITQ v2.0.1: los expertos enrutados usan un esquema de bits mixto (predominan `fq4` con un 40,8% de cuota de peso y `fq4p5` con un 26,2%, con colas de `fq3p5` al 16,5%, `fq3` al 10,4% y un 0,8% en `fq2p5`), mientras que las proyecciones densas nucleares y `lm_head` se preservan a mayor precision (`fq5` y superiores, `plain8` en 281 matrices, incluido `lm_head`). Los embeddings de token se codifican en `int8row` (filas de 8 bits con escala FP16 por fila) y las normas, routers, sesgos y convoluciones cortas se mantienen en precision exacta (830 tensores). Las activaciones se cuantizan dinamicamente a A8 en bloques de 128.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni sobre tecnicas de entrenamiento especificas mas alla de lo que revela la arquitectura.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tags `conversational`).
- Comprension de imagenes combinada con texto: la torre de vision esta cuantizada a `fq6` y BF16 exacto, e incluida en el paquete (0,32 GiB).
- Razonamiento y procesamiento de lenguaje natural mediante un MoE de 68 capas y 512 expertos por capa.
- Capacidad latente de codigo y matematicas: no hay documentacion especifica en la informacion disponible, pero son capacidades esperables en modelos de esta familia; se indica "no disponible" en cuanto a evaluaciones.
- Soporte multilingue: no disponible (el Hub no lista idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en la misma conversacion, por lo que puede atender consultas de usuarios que adjunten capturas de pantalla, fotos de productos o tickets, manteniendo el hilo conversacional gracias a su arquitectura MoE de gran capacidad.
- Analisis de documentos e imagenes en back office: extraccion de informacion de capturas, formularios escaneados o fotos de etiquetas combinando la torre de vision con el decodificador de lenguaje, para clasificacion y resumen automatico.
- Generacion de codigo asistida en entornos con GPU de gran memoria: el formato cuantizado a 4,01 bpw reduce el peso a 267 GiB, habilitando el despliegue en nodos con varias GPU siempre que se use CuteAFD como motor de servicio.
- Investigacion sobre cuantizacion de MoE: este paquete sirve como referencia reproducible para estudiar el impacto de un esquema de bits mixto (2,5 a 8 bpw) en un MoE de 78.000 millones de parametros, con manifiesto de integridad SHA-256 por tensor.
- Despliegue en clústeres con tensor parallelism: la compatibilidad nativa TP=1 y TP=2 permite repartir el modelo en uno o dos nodos, simplificando la planificacion de memoria en infraestructura existente.
- Evaluacion comparativa de precisión: la existencia de un paquete hermano a 2,01 bpw (`Ling-3.3-flash-FITQ2-2bpw`) permite medir la curva calidad/memoria entre 2 y 4 bpw sobre el mismo modelo base.
- Procesamiento de imagenes en pipelines de agentes visuales: la combinacion de vision y decodificador en un unico paquete evita mantener dos modelos separados en produccion, reduciendo la complejidad del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 267,40 GiB de pesos en GPU segun la propia model card (267,08 GiB de texto mas 0,32 GiB de vision), a los que hay que sumar el espacio de activaciones, cache KV y overhead del motor de ejecucion; la cifra total de inferencia no esta publicada ("no disponible").
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por volumen de memoria, el modelo exige configuraciones de multiples aceleradores de centro de datos (clase H100/A100 de 80 GB en adelante) o reparto TP=2 entre nodos.
- Cabe en GPU de consumo: no. Con 267,40 GiB de pesos, ninguna GPU de consumo individual (RTX 4090 de 24 GB, etc.) puede alojar el modelo.
- Opciones de despliegue: exclusivamente CuteAFD (motor para el que fue construido el paquete) junto con FITQ v2.0.6 o superior, o cualquier lector que implemente la caracteristica `exact_block_float`. No es cargable con transformers, vLLM, llama.cpp, Ollama ni TGI. Las versiones antiguas de FITQ rechazan estos ficheros; para ellas existe la revision `1c0a68c9df5c` con las compuertas en BF16.
- Compatibilidad de tensor parallelism: TP=1 y TP=2.
- Latencia y throughput estimados: no disponible.
- Verificacion de integridad: el paquete incluye `fitq_manifest.json` con codigo, forma, fichero y SHA-256 de cada tensor, comprobable con `fitq verify .`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-4bpw (este) | 78.401.297.947 | no disponible | FITQ 2.0, 4,01 bpw | MIT | CuteAFD + FITQ >= 2.0.6 |
| Ling-3.3-flash-FITQ2-2bpw (paquete hermano) | 78.401.297.947 (modelo base) | no disponible | FITQ 2.0, 2,01 bpw | MIT | CuteAFD + FITQ |
| inclusionAI/Ling-3.3-flash (base) | 78.401.297.947 | no disponible | sin cuantizar (FP8/BF16 segun matriz) | MIT | ecosistema del modelo base |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de runtime severa: el repositorio no se puede cargar con transformers, vLLM ni otros motores estandar; solo CuteAFD o un lector compatible con FITQ 2.0 y `exact_block_float`. Las versiones de FITQ anteriores a 2.0.6 rechazan los ficheros.
- Requisito de version: las compuertas de atencion en FP8 exigen FITQ v2.0.6 o superior; para versiones anteriores debe usarse la revision `1c0a68c9df5c`, con esas compuertas en BF16 y 4,23 GB mas de memoria GPU.
- Huella de memoria muy elevada: 267,40 GiB de pesos en GPU hacen inviable el despliegue en una sola GPU de consumo o en nodos de memoria reducida; con TP=1 se necesita un nodo de gran capacidad y con TP=2, dos nodos.
- Riesgo de alucinacion: no se han publicado evaluaciones del modelo base ni de esta cuantizacion, por lo que no hay evidencia documentada sobre su tasa de alucinacion; debe validarse en el caso de uso concreto antes de produccion.
- Sesgos conocidos: no disponible; no hay documentacion de sesgos en la informacion proporcionada.
- Idiomas: no disponible; el Hub no declara los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingue.
- Licencia: MIT para el modelo base y, por extension, para esta cuantizacion, lo que permite uso comercial con atribucion; conviene conservar el aviso de copyright y la referencia al modelo base y al toolkit FITQ.
- Naturaleza comunitaria: la cuantizacion la publica un usuario particular (wrldsuksgo2mars) y no el equipo de inclusionAI, con solo 50 descargas y 2 likes en el momento de la consulta; no hay garantias de mantenimiento.
- Trazabilidad: la integridad se puede verificar con `fitq verify .` y los SHA-256 del manifiesto; se recomienda hacerlo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Paquete hermano (2,01 bpw): https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw
- Revision 1c0a68c9df5c (compuertas en BF16): https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw/tree/1c0a68c9df5c4274242aeceb5a975e1be661dd67
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
- Toolkit FITQ: https://github.com/Morrowmake/fitq
- Release FITQ v2.0.6: https://github.com/Morrowmake/fitq/releases/tag/v2.0.6
