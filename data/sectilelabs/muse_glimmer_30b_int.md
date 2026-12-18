# SectileLabs/muse_glimmer_30b_int

## Resumen

Muse-Glimmer-30B, GInfer INT es un paquete de pesos cuantizados del modelo base Muse-Glimmer-30B (desarrollado por meta-models) preparado por Sectile Labs para su motor de inferencia propietario GInfer. No se trata de un modelo nuevo ni de un formato estandar: son ficheros `.ginfer` de un solo archivo que solo pueden cargarse con GInfer o GChat, la interfaz conversacional construida sobre ese motor. El modelo base tiene 30.000 millones de parametros y se distribuye bajo licencia Apache 2.0.

La cuantizacion aplicada es INT por grupos, generada con AutoRound a partir de los pesos BF16 oficiales, y se acompana de un drafter Q4 DFlash2 para decodificacion especulativa. El paquete ocupa unos 19,8 GB por variante, lo que permite ejecutar un modelo de 30B en una unica GPU NVIDIA Ampere, Ada o Blackwell, o repartirlo en 2 o 4 GPU mediante tensor parallelism.

Su relevancia es acotada: no es un modelo abierto en el sentido habitual, sino un artefacto de despliegue atado a un runtime concreto. Resulta util para quienes ya operan GInfer y quieren reducir huella de memoria y latencia, pero no es intercambiable con el ecosistema safetensors, GGUF o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-30B; no se detalla en la informacion proporcionada) |
| Parametros totales | 30.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT groupwise (AutoRound); drafter Q4 DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (paquete propietario de GInfer; no es safetensors ni GGUF) |

Variantes publicadas:

| Fichero | Drafter | Tensor-parallel | Tamano (bytes) |
|---|---|---|---|
| `muse_glimmer_30b_int_df2.ginfer` | Q4 DFlash2 | 1 GPU | 19.776.776.704 |
| `muse_glimmer_30b_int_df2_tp2.ginfer` | Q4 DFlash2 | 2 GPU | 19.776.896.000 |
| `muse_glimmer_30b_int_df2_tp4.ginfer` | Q4 DFlash2 | 4 GPU | 19.892.201.856 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-30B en la documentacion proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que si documenta el paquete es el proceso de cuantizacion: Sectile Labs tomo los pesos BF16 oficiales de la revision `a4e59da52a7bc87ae7251dd5545c0dd437c44b68` del repositorio `meta-models/Muse-Glimmer-30B`, aplico cuantizacion INT por grupos basada en AutoRound y convirtio el resultado al formato `.ginfer`. Ademas se incorpora un drafter `z-lab/Muse-Glimmer-30B-DFlash2` (revision `b54ffdd11fa9cfe2af370012e5763d492c904128`) cuantizado a Q4, lo que indica el uso de decodificacion especulativa para acelerar la generacion. La documentacion menciona que GInfer esta disenado para cargas de alta concurrencia y contexto largo sobre GPU NVIDIA, pero no detalla los mecanismos tecnicos concretos.

## Capacidades

- Generacion de texto en el modelo base, segun se deduce del proposito del paquete y de las pruebas de generacion de texto reportadas por el autor.
- Decodificacion especulativa mediante el drafter DFlash2 incluido en todas las variantes.
- Inferencia con tensor parallelism para 1, 2 o 4 GPU.
- Capacidades de vision mencionadas de forma indirecta: la documentacion indica que la variante TP4 lista solo herramientas y recomienda TP1 para vision, lo que sugiere soporte multimodal en el modelo base, aunque no se detalla el alcance.
- Soporte de herramientas (tool calling) en el catalogo TP4, segun la nota del autor.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue de un modelo de 30B en una unica GPU: la variante TP1 ocupa unos 19,8 GB, por lo que encaja en tarjetas de 24 GB o superiores (RTX 4090, RTX 6000 Ada, A5000/A6000) con margen para el contexto y el drafter.
- Servicio de alta concurrencia en produccion: GInfer esta orientado explicitamente a cargas concurrentes y contexto largo, por lo que el paquete seria adecuado para endpoints de chat o generacion con muchos usuarios simultaneos sobre infraestructura NVIDIA existente.
- Procesamiento de documentos largos: el enfoque del motor en contexto largo permite alimentar contratos, informes o expedientes extensos, siempre que se confirme la ventana real del modelo base (no disponible en la documentacion).
- Asistentes con uso de herramientas: la mencion al catalogo de herramientas en TP4 indica que el paquete puede integrarse en flujos de function calling dentro de GChat o de una aplicacion propia construida sobre GInfer.
- Tareas de vision en configuracion monogpu: el autor recomienda TP1 para vision, de modo que casos como descripcion de imagenes o extraccion de informacion de capturas deberian desplegarse con el fichero `muse_glimmer_30b_int_df2.ginfer`.
- Escalado horizontal en nodos multigpu: las variantes TP2 y TP4 permiten repartir el modelo entre dos o cuatro tarjetas identicas (probado en cuatro CMP 170HX), util para entornos con GPUs de gama media sin memoria suficiente en una sola tarjeta.
- Evaluacion comparativa de cuantizacion: investigadores que quieran medir la perdida de calidad de INT groupwise frente al BF16 original pueden usar estos paquetes como referencia, siempre dentro de GInfer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 19,8 GB de pesos por variante (TP1, TP2 y TP4 tienen tamanos practicamente identicos, entre 19,78 y 19,89 GB), a los que hay que sumar la cache KV y el overhead del runtime. Con contexto largo, la memoria adicional puede ser considerable y no se cuantifica en la documentacion.
- GPU compatibles: NVIDIA Ampere, Ada y Blackwell. El autor reporta pruebas de generacion de texto en cuatro CMP 170HX (arquitectura Ampere, 32 GB HBM2e por tarjeta).
- Configuracion monogpu: la variante TP1 cabe en tarjetas de 24 GB o mas, como RTX 4090, RTX 6000 Ada, A5000 o A6000. En tarjetas de 16 GB no cabe.
- Configuracion multigpu: para TP2 y TP4 se exige usar tarjetas identicas y ajustar el tensor-parallel size al numero de GPU.
- Opciones de despliegue: exclusivamente GInfer y GChat. No es compatible con vLLM, llama.cpp, Ollama, TGI ni ningun runtime que espere safetensors o GGUF.
- Latencia y throughput: no disponibles. El uso de decodificacion especulativa con drafter Q4 sugiere mejoras de velocidad frente a decodificacion autoregresiva pura, pero no se publican cifras.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-30B GInfer INT | Muse-Glimmer-30B BF16 (upstream) | Modelos 30B en GGUF (referencia generica) |
|---|---|---|---|
| Parametros | 30B | 30B | ~30B |
| Formato | `.ginfer` propietario | safetensors (BF16) | GGUF |
| Tamano en disco | ~19,8 GB | no disponible (BF16 de 30B suele rondar 60 GB) | variable segun cuantizacion |
| Runtime | GInfer / GChat | cualquiera compatible con safetensors | llama.cpp, Ollama y derivados |
| Licencia | Apache 2.0 | Apache 2.0 | depende del modelo |
| Decodificacion especulativa | si, drafter Q4 DFlash2 incluido | no incluida | depende del runtime |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la informacion proporcionada, por lo que la comparativa se limita a aspectos de formato, despliegue y licencia.

## Limitaciones y advertencias

- Dependencia total de GInfer: los ficheros `.ginfer` no se pueden cargar en vLLM, llama.cpp, Ollama, TGI ni en ninguna herramienta que espere safetensors o GGUF. Migrar fuera de GInfer obliga a volver al modelo base en BF16.
- La cuantizacion INT groupwise introduce perdida de precision frente al BF16 original; no se publican evaluaciones que cuantifiquen esa degradacion.
- La documentacion del paquete no describe la arquitectura, el contexto maximo ni los idiomas del modelo base, lo que dificulta dimensionar despliegues de contexto largo.
- El soporte de vision parece limitado a TP1 segun la nota del autor; en TP4 el catalogo lista solo herramientas.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base.
- Fecha de creacion del repositorio (2026-10-20) y actualizacion (2026-12-18) segun los metadatos de Hugging Face; el paquete no tiene descargas ni likes registrados, por lo que no hay validacion comunitaria.
- La licencia Apache 2.0 del paquete deriva del modelo base; GInfer no modifica la licencia upstream, pero el uso del runtime GInfer puede estar sujeto a condiciones propias de Sectile Labs no detalladas aqui.
- Se recomienda verificar el SHA-256 de cada fichero descargado contra la tabla publicada antes de desplegarlo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/SectileLabs/muse_glimmer_30b_int
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Drafter: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2
