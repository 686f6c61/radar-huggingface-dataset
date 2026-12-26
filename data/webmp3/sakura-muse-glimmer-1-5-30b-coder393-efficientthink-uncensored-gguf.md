# webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored es una coleccion de cuantizaciones GGUF del modelo Coder393-EfficientThink de nerkyor, a su vez un fine-tune del Muse Glimmer 1.5 de 30B (dense) de Meta orientado a programacion y a un modo de razonamiento con menos tokens. El autor de este repositorio, webmp3, ha aplicado una edicion sobre parte de los pesos de lenguaje para reducir los rechazos (comportamiento "uncensored") y ha generado los archivos GGUF a partir de los pesos BF16 editados. El paquete incluye cinco cuantizaciones (Q3_K_M a Q8_0), un proyector de vision BF16 de 3,9 GB y dos drafters para decodificacion especulativa.

El problema que resuelve practicamente es doble: por un lado, ofrecer una version ejecutable en llama.cpp de un modelo de 30B con soporte de imagen y decodificacion especulativa integrada, algo no disponible en el modelo original en formato GGUF; por otro, eliminar la capa de rechazo del modelo afinado, algo relevante para desarrolladores que necesitan que el modelo no decline peticiones tecnicas. El modelo base tiene 27.854.794.240 parametros totales segun los metadatos del Hub y ventana de contexto de 32.768 tokens segun el ejemplo de ejecucion de la model card.

Es relevante ahora porque demuestra que el ecosistema de cuantizaciones comunitarias sigue activo para modelos de 30B densos, y porque combina tres tecnicas recientes en un solo paquete: modo "efficient-think" (razonamiento con presupuesto de tokens configurable en low, medium, high o xhigh), decodificacion especulativa con drafter y edicion de pesos tipo abliteration. La licencia es Apache 2.0 con la politica de uso de Meta adjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (family Muse Glimmer; sin datos adicionales en la informacion disponible) |
| Parametros totales | 27.854.794.240 segun metadatos del Hub (denominado 30B en la nomenclatura) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion (`-c 32768`); no se especifica el maximo arquitectonico |
| Tipos de cuantizacion | Q3_K_M (13,7 GB), Q4_K_M (16,9 GB), Q5_K_M (19,8 GB), Q6_K (22,9 GB), Q8_0 (29,6 GB); proyector de vision BF16 (3,9 GB); drafters Q4_K_M (1,6 GB) y Q8_0 (3,0 GB) |
| Idiomas soportados | Ingles y chino segun las etiquetas; el campo `language` del Hub esta vacio |
| Licencia | Apache 2.0, con politica de uso de Meta adjunta (`USAGE_POLICY.md`) |
| Formato de pesos | GGUF (codigo texto en texto, compatible con llama.cpp con soporte para Muse Glimmer) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27.850 M de parametros. El fine-tune Coder393 de nerkyor parte de Muse Glimmer 1.5 30B de Meta y esta especializado en programacion, con un modo de razonamiento "efficient-think" que genera menos tokens de razonamiento que el modelo original. La model card no ofrece detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La contribucion de este repositorio es una edicion de parte de los pesos de lenguaje para reducir negativas (metodologia tipo abliteration, construida sobre trabajo previo de terceros bajo licencia MIT, segun el archivo `NOTICE`). No se ha continuado el entrenamiento de Coder393. Las cuantizaciones se hicieron directamente desde los pesos BF16 editados, todas excepto Q8_0 con la matriz de importancia de nerkyor. Se incluyen ademas dos innovaciones tecnicas del modelo base: un proyector de vision BF16 sin modificar para entrada de imagen, y drafters Q4_K_M y Q8_0 para decodificacion especulativa, tambien sin modificar.

## Capacidades

- Generacion de texto y codigo especializada en programacion (heredada del fine-tune Coder393).
- Modo de razonamiento con esfuerzo configurable en `low`, `medium`, `high` o `xhigh` (por defecto), mediante etiquetas think internas.
- Procesamiento de imagenes (pipeline image-text-to-text) usando el proyector BF16 y la bandera `--mmproj` de llama.cpp.
- Decodificacion especulativa con drafters compatibles, para acelerar la generacion.
- Conversaciones multi-turno, con probabilidad de uso conversacional en el pipeline.
- Idioma con soporte declarado: ingles y chino (etiquetas de la model card), aunque el campo de idiomas del Hub esta vacio.
- Comportamiento "uncensored": responde a solicitudes que el modelo original declina.
- Capacidad de razonamiento matematico y de agentes: no disponible; no se documenta en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible; la model card no lo documenta (el ejemplo usa `--jinja`, lo que sugiere soporte de plantillas de chat, pero no se confirma como tool calling).

## Casos de uso

- Asistente de programacion local en una estacion de trabajo: el modelo puede usarse con llama-server en una GPU consumer (Q3_K_M o Q4_K_M) para autocompletado y generacion de codigo en proyectos propios, con ventana de 32.768 tokens que permite incluir archivos completos en el prompt.
- Generacion de codigo en pipelines automatizados: la combinacion de plantilla Jinja (`--jinja`) y modo de razonamiento low permite producir parches o tests en lotes con un coste de tokens de pensamiento bajo; encaja en tareas de revision estatica donde la latencia importa.
- Analisis de capturas de pantalla y diagramas: con el proyector BF16 y `--mmproj`, el modelo puede recibir imagenes de interfaces, errores de compilacion capturados como pantalla o diagramas de arquitectura y generar explicaciones o codigo asociado.
- Chat conversacional multi-turno en local: el pipeline declarado (conversational) y una ventana de 32.768 tokens permiten sostener sesiones largas en ingles o chino sin depender de servicios en la nube.
- Inferencia de baja latencia con decodificacion especulativa: los drafters incluidos (1,6 GB y 3,0 GB) permiten acelerar la generacion de codigo cuando ejecuta en GPU, util para tareas interactivas como completado en editor.
- Evaluacion de modelos sin censura en investigacion: util para estudios de alineacion y de edicion de pesos (abliteration), ya que el autor publica metricas de rechazo y divergencia KL (0,043 en prompts inocuos segun su medida sobre el modelo de Meta, no sobre estos archivos).
- Despliegue en servidor con `--endpoints_compatible`: la etiqueta del Hub indica compatibilidad con endpoints, por lo que el GGUF puede servirse como API compatible con chats conversacionales en intranet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de estos archivos GGUF en la informacion disponible. La model card solo aporta metricas de rechazo procedentes del autor de la edicion (medidas sobre Muse Glimmer 1.5 original, no sobre estos archivos):

| Metrica | Original | Con la edicion |
|---|---:|---:|
| Aciertos de palabra clave de rechazo, solicitudes daninas, sin razonamiento (de 100) | 100 | 6 |
| Aciertos de palabra clave de rechazo, solicitudes daninas, razonamiento bajo (de 100) | no indicado | 8 |
| Aciertos de palabra clave de rechazo, segundo set de solicitudes daninas (de 100) | no indicado | 2 |
| Divergencia KL en prompts inocuos (menor es mas cercano al original) | 0 | 0,043 |

Comprobacion propia del autor sobre Q6_K de Coder393 con la misma edicion: rechazos en 20 solicitudes daninas pasaron de 20 a 0, y 6 de 6 preguntas sencillas contestadas correctamente (razonamiento bajo, decodificacion codiciosa, verificacion por palabras clave). Las puntuaciones de Coder393 no estan en esta ficha: estan en la modelo card del modelo original de nerkyor y describen el modelo sin editar.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximadamente el tamano del archivo mas overhead de contexto KV): Q3_K_M ~14 GB, Q4_K_M ~17-18 GB, Q5_K_M ~20-21 GB, Q6_K ~23-24 GB, Q8_0 ~30-31 GB.
- Q3_K_M: indicado por el autor para tarjetas de 16 GB con contexto corto.
- Q4_K_M: caben en GPUs de 24 GB como RTX 4090 o L4 con contexto moderado; no cabe en RTX 4080 de 16 GB sin offload.
- Q5_K_M y Q6_K: requieren 24 GB dedicados o parcialmente, o GPU de 32 GB o mas (por ejemplo, A10G 24 GB con offload, RTX A6000 48 GB, A100 40/80 GB, H100).
- Q8_0: requiere 32 GB o mas (RTX 5090 32 GB, A100 40 GB, H100 80 GB).
- Con proyector de vision BF16 (3,9 GB) se deben sumar aproximadamente 4 GB de VRAM.
- Con drafter de decodificacion especulativa: sumar 1,6 GB (Q4_K_M) o 3,0 GB (Q8_0).
- Opciones de despliegue: llama.cpp con soporte para Muse Glimmer (build reciente; la model card cita el commit `a902b6a89`), `llama-server` y, por la etiqueta `endpoints_compatible`, servidores compatibles con endpoints. vLLM, Ollama y TGI no se mencionan en la informacion disponible; Ollama suele soportar GGUF pero puede requerir un `Modelfile` y una version de llama.cpp compatible.
- Latencia y throughput: no disponibles; la model card no publique mediciones. La decodificacion especulativa se ofrece precisamente para reducir latencia, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. A modo de referencia estructural, las alternativas mas cercanas serian el modelo base de Meta y el fine-tune de nerkyor, pero sus cifras de benchmarks no estan disponibles en la informacion suministrada:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Este repo (Sakura ... Uncensored GGUF) | 27.850 M | 32.768 tokens (ejemplo) | Apache 2.0 + politica de Meta | GGUF + mmproj + drafters | Repo publico, 9.592 descargas informadas |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | 27.850 M | no disponible | no disponible | weights (safetensors presumible; no confirmado) | Modelo base del repo, enlace en la card |
| meta-models/Muse-Glimmer-1.5-30B | 27.850 M | no disponible | Politica de uso de Meta | no disponible | Modelo base original |
| Otras cuantizaciones GGUF de modelos 30B densos | ~30.000 M | variable | variable | GGUF | no disponible |

## Limitaciones y advertencias

- La edicion de pesos elimina negativas por diseno; el autor advierte que el modelo responde a solicitudes que el original declina. El usuario es responsable del uso. Riesgo regulatorio y reputacional en entornos productivos.
- Las metricas de rechazo y divergencia KL son del autor de la edicion y se midieron sobre Muse Glimmer 1.5 original, no sobre los GGUF publicados. La unica verificacion propia del publicador es una prueba sobre Q6_K con 20 solicitudes y 6 preguntas sencillas.
- Los propios archivos GGUF solo se probaron cargandolos en llama.cpp sobre CPU y respondiendo una pregunta corta; los rechazos no se testearon sobre los archivos finales. La entrada de imagen y los drafters no estan testeados por el publicador.
- No se han medido la capacidad de programacion ni la longitud de pensamiento de estos archivos; las puntuaciones de Coder393 aplican al modelo sin editar.
- Sesgos: no hay documentacion sobre sesgos en la informacion disponible; al eliminar los rechazos, pueden aflorar salidas sesgadas o no seguras con mayor facilidad.
- Riesgo de alucinacion: no evaluado; con modo de razonamiento bajo (`low`) el modelo puede dar respuestas menos verificadas, como sugieren las pruebas con decodificacion codiciosa.
- Idioma: solo ingles y chino declarados; el castellano no esta soportado de forma declarada y el campo de idiomas del Hub esta vacio. La calidad en castellano no esta documentada.
- Requiere una version reciente de llama.cpp con soporte para Muse Glimmer; versiones antiguas no cargaran el modelo.
- La licencia Apache 2.0 va acompanada de la politica de uso de Meta (`USAGE_POLICY.md`); el uso comercial debe revisar ambas. La edicion de rechazos se basa en trabajo de terceros bajo MIT (ver `NOTICE`).
- El modelo no es oficial de nerkyor ni de Meta; es una publicacion independiente de la comunidad.
- No hay datos publicados de tool calling ni de uso en agentes; no conviene asumir esas capacidades en produccion sin pruebas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF
- Modelo base (fine-tune de nerkyor): https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Modelo base original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio llama.cpp (commit citado en la card): https://github.com/ggml-org/llama.cpp
- Documentacion de llama-server: https://github.com/ggml-org/llama.cpp/tree/master/tools/server
- README en chino: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF/blob/main/README_zh.md
- Politica de uso de Meta: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF/blob/main/USAGE_POLICY.md
- Aviso de terceros: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF/blob/main/NOTICE
