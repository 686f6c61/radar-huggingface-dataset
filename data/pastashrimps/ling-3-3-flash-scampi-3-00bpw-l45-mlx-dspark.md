# pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark

## Resumen

Ling 3.3 Flash Scampi 3.00 BPW L45 MLX DSpark es una cuantizacion mixta de tercera generacion del modelo Ling 3.3 Flash, desarrollado por InclusionAI, publicada por el usuario pastashrimps para Apple Silicon. El paquete reune en un solo repositorio el modelo vision-lenguaje, la torre de vision y un borrador de decodificacion especulativa DSpark de tres capas, con un total de 199,30 GiB en disco (71 archivos, 4.366 entradas de tensor).

La arquitectura es `bailing_moe_v3_vl`, es decir, un modelo de mezcla de expertos con capacidad de vision y entrada image-text-to-text. Soporta ingles y chino, emplea cuantizacion de precision mixta con 2,999965 bits por parametro almacenado e incluye un borrador especulativo de 2 bits. Su interes practico es que permite ejecutar el modelo completo con vision y decodificacion especulativa en un Mac con memoria unificada de 256 GB, algo que requiere un lector personalizado (oMLX parcheado o el runner incluido) porque un cargador MLX afin generico no puede interpretar el formato compacto `scampi-guard-v2`.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio; los datos de arquitectura, parametros y contexto no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE con capacidad de vision) |
| Parametros totales | no disponible (tamano de pesos no verificado; el repo ocupa 329,6 GB y los pesos suman 213.999.648.248 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: 2,999965 bits por parametro almacenado (incluye escalas y metadatos); 2 bits en gate y up de 27 pares de proyecciones, 2,5 bits en gate, up y down de la capa 45, down recalibradas, routers en BF16, borrador DSpark de 2 bits |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | scampi-component-licenses (license: other) |
| Formato de pesos | safetensors en formato compacto `scampi-guard-v2` para MLX (biblioteca `mlx`), 71 archivos |

## Arquitectura y entrenamiento

El modelo es un transformer MoE (`bailing_moe_v3_vl`) con torre de vision y pipeline `image-text-to-text`. Scampi conserva los 512 expertos por capa enrutada y los routers en BF16, y reduce las proyecciones gate, up y down segun una asignacion de precision mixta decidida por capa. La capa 45 es la unica que mantiene la tripleta gate, up y down a 2,5 bits tras evaluar las 28 capas candidatas; las otras 27 usan 2 bits en gate y up y proyecciones down recalibradas. El borrador DSpark de tres capas (1 archivo, 100 entradas de tensor, 2,17 GiB) se almacena aparte a 2 bits.

La conversion se hizo directamente desde los pesos FP8 originales de InclusionAI, sin ajuste fino ni ediciones de rechazo. El formato compacto `scampi-guard-v2` elimina rellenos redundantes (ceros en 16 shards) y el cargador restaura el padding de filas antes de que Metal lea los pesos; la revision 3.00.0-l45 anade 320 MiB de pesos empaquetados respecto a la build anterior, con un incremento neto de 25 MiB en disco frente a la 3.00 previa y un ahorro de 9,19 GiB respecto a Scampi 3.14. No se detalla el corpus, el numero de tokens de entrenamiento ni si el modelo base uso RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagen: descripcion, analisis y respuesta sobre fotos (`--image photo.jpg --prompt "Describe this photo."`).
- Modo razonamiento opcional mediante `--think` (desactivado por defecto).
- Decodificacion especulativa con el borrador DSpark de 2 bits, activada por defecto y desactivable con `--no-dspark`.
- Conversacion interactiva con comandos `/reset` y `/quit` en el runner de terminal.
- Integracion con oMLX (interfaz MLX VLM, vision activada, Lightning MTP con profundidad adaptativa 3) y con el servidor web de oMLX.
- No se documentan tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo procesa entradas image-text-to-text y la torre de vision se mantiene activa, lo que permite generar captions en un Mac sin enviar imagenes a servicios externos.
- Asistente multimodal de escritorio con oMLX: cargando el checkpoint desde la biblioteca de oMLX con vision activada y Lightning MTP, se obtiene una interfaz web conversacional local con indicaciones de velocidad por decodificacion especulativa.
- Investigacion sobre inferencia MoE cuantizada en Apple Silicon: los 512 expertos por capa y los routers BF16 permiten medir el efecto de la precision mixta y del borrador de 2 bits sobre la calidad frente al control de 4 bits.
- Evaluacion de decodificacion especulativa: la opcion `--no-dspark` frente al modo por defecto permite comparar throughput con y sin borrador en un mismo entorno.
- Asistencia y respuesta en chino e ingles: el soporte bilingue cubre tareas conversacionales en ambos idiomas en un unico checkpoint.
- Entrega de un servidor de chat local aislado: el adaptador oMLX ejecuta el modelo con el interprete de la aplicacion oMLX en `127.0.0.1:8133`, util en entornos sin salida a Internet durante la inferencia.
- Verificacion de integridad de artefactos de 200 GiB: el runner incluye `--verify` y hay ficheros `SHA256SUMS` para validar las descargas.

## Benchmarks y rendimiento

No se han publicado resultados cuantitativos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona comprobaciones de calidad ("quality checks") que muestran donde esta build queda por debajo del control de 4 bits, pero no incluye tablas numericas comparativas.

La unica referencia de rendimiento disponible es la seccion "M5 Ultra performance", sin valores concretos reproducidos en la informacion provided.

## Requisitos de hardware

- Memoria unificada recomendada: 256 GB o mas; probado en un Mac con M5 Ultra de 256 GB.
- Almacenamiento: 230 GB libres como minimo; el repo ocupa 329,6 GB y los pesos 199,30 GiB.
- GPU: exclusivamente Apple Silicon (formato MLX / Metal). No hay soporte declarado para GPU NVIDIA ni CUDA.
- No cabe en GPU de consumo estandar (24 GB); el checkpoint completo con vision y borrador necesita un equipo de gama alta de memoria unificada.
- Opciones de despliegue: oMLX 0.8.9 build 4515 con el parche oMLX ZeroScampi Patcher v0.2.0, runner de terminal `runner/scampi.py` sobre Python 3.11 y MLX 0.32.5 (instala una revision de vMLX fijada por commit), adaptador web aislado de oMLX. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el borrador DSpark esta pensado para acelerar la decodificacion y se recomienda desactivar otras aplicaciones con modelos grandes antes de cargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling 3.3 Flash Scampi 3.00 BPW L45 (este) | no disponible; 2,999965 bits por parametro, 199,30 GiB con vision y borrador | no disponible | Cuantizacion MLX para Apple Silicon con DSpark de 2 bits | scampi-component-licenses | Hugging Face, revision `scampi-3.00.0-l45` |
| inclusionAI/Ling 3.3-flash | no disponible | no disponible | Modelo base, pesos originales FP8; no ejecutable en Mac a traves de este formato | no disponible | Hugging Face |
| inclusionAI/Ling 3.3-flash-dspark | no disponible | no disponible | Borrador especulativo original | no disponible | Hugging Face |
| Ling 3.3 Flash Scampi 3.14 (revision anterior) | no disponible | no disponible | Revision `3.14.0`; 9,19 GiB mas de pesos que esta build | scampi-component-licenses | Hugging Face, commit `32e723d4f81f3f5f4870e09120c6e0794264c9ae` |

No se dispone de datos de rendimiento ni de contexto para comparar contra otros cuantizadores o modelos de la misma categoria; no disponible.

## Limitaciones y advertencias

- Requiere un lector personalizado: un cargador MLX afin generico no lee el formato compacto `scampi-guard-v2`; hay que usar el runner incluido o la version parcheada de oMLX.
- Solo funciona en macOS con Apple Silicon y Metal; no es portable a CUDA ni a entornos Linux.
- La cuantizacion a aproximadamente 3 bits y el borrador de 2 bits implican degradacion de calidad respecto al control de 4 bits, segun las comprobaciones del propio autor.
- Solo dos idiomas declarados (ingles y chino); el rendimiento fuera de esos idiomas no esta documentado.
- La conversion se hizo sin ediciones de rechazo, por lo que no hay salvaguardas anadidas; los sesgos del modelo base no se documentan.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion.
- Licencia restrictiva y no estandar: `scampi-component-licenses` (license: other); hay que revisar `LICENSE` antes de cualquier uso comercial o redistribution.
- Uso de memoria muy alto: 199,30 GiB solo de pesos, sin contabilizar el pico de carga y las capas KV; el autor recomienda 256 GB de memoria unificada y 230 GB de disco libre.
- El parche de oMLX es especifico para esta build de oMLX (0.8.9 build 4515); el backport de arquitectura Ling del PR 7096 no incluye ni el lector compacto ni la ruta de borrador de 2 bits.
- Versionado sensible: hay que fijar la revision `scampi-3.00.0-l45` y su runner correspondiente; mezclar configuracion, indice, runner y pesos de revisiones distintas no esta soportado.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Repositorio del modelo: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark
- Revision anterior 3.14: https://huggingface.co/pastashrimps/Ling-3.3-Flash-Scampi-3.00bpw-L45-MLX-DSpark/tree/32e723d4f81f3f5f4870e09120c6e0794264c9ae
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Borrador DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Parche oMLX ZeroScampi v0.2.0: https://github.com/pastashrimps/oMLX-ZeroScampi-Patcher/releases/tag/v0.2.0
- Repositorio oMLX: https://github.com/jundot/omlx
- Backport de arquitectura Ling en oMLX (PR 7096): https://github.com/jundot/omlx/pull/7096
- Revision fijada de vMLX: https://github.com/jjang-ai/vmlx/tree/0291a23318619cbccda3336e5a74861caf65ce10
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Notas de conversion (`CONVERSION.md`) y sumas SHA (`SHA256SUMS`): incluidos en el repositorio del modelo
- Demo web local indicada en la model card: http://127.0.0.1:8133/admin
