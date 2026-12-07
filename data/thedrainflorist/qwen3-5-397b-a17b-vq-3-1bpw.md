# TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3.1bpw

## Resumen

Qwen3.5-397B-A17B-VQ-3.1bpw es una cuantización vectorial (VQ) del modelo Qwen3.5-397B-A17B de Alibaba Qwen, publicada por el usuario independiente TheDrainFlorist. No se trata de un modelo entrenado desde cero, sino de una reconstrucción comprimida del teacher en bf16 que reduce los pesos de texto a 125,3 GiB mediante cuantización vectorial a aproximadamente 3,1 bits por peso, manteniendo el tokenizador, la configuración y el comportamiento del modelo original. El objetivo es hacer viable en hardware Apple Silicon (y en pipelines multi-nodo con exo) un modelo de escala 397B que en bf16 requeriría del orden de 800 GB.

La build emplea el runtime `mlx-lm` sin parches, incluye la torre de visión en bf16 (+0,85 GiB) y un cabezal MTP opcional para decodificación especulativa (+5,4 GiB), con una descarga completa de 131,6 GiB. La revisión vq-skipzero de octubre de 2026 elimina las filas muertas (12,43% de los grupos de 64 elementos con pesos en torno a 1e-29), recortando 16,40 GiB de pesos de texto sin alterar las filas vivas.

Es relevante ahora porque demuestra que la cuantización vectorial con geometría uniforme por capa puede acercarse al teacher bf16 con una KL media de 46,7 millinats por token y un top-1 del 91,7%, superando claramente a las cuantizaciones afines de 2,6 bits en el mismo instrumento de medida. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), cuantizacion vectorial sobre pesos del teacher bf16 |
| Parametros totales | 64.470.041.104 (64,47B, segun safetensors del repo) |
| Parametros activos | no disponible (la nomenclatura del modelo base indica A17B, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ a ~3,1 bits por peso (geometria uniforme, grupos de 64 elementos); pesos de texto 125,3 GiB; torre de vision bf16; cabezal MTP en q6 |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (runtime mlx / mlx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-397B-A17B es un transformer con mezcla de expertos (MoE), segun la etiqueta `qwen3_5_moe` del repositorio. Esta build no reentrena nada: parte del teacher en bf16 y ajusta codebooks de cuantizacion vectorial por modulo, con geometria uniforme en las 60 capas tras la correccion de septiembre de 2026, que refiteo los modulos de expertos de las capas 57, 58 y 59 (9 de 180 modulos) que habian caido por error a affine 3-bit grupo 64. El resultado es una build ligeramente mas pequena y ligeramente peor que la publicada originalmente, segun reconoce el autor.

La innovacion tecnica principal es el formato vq-skipzero: se detectan filas de salida cuyos pesos son practicamente cero (1e-29) y se eliminan sus codigos y escalas tanto en disco como en memoria, con salida exacta de ceros y filas vivas byte-identicas a la revision anterior. El runtime incluido incorpora kernels de expertos VQ actualizados, un kernel de codebook en dispositivo para geometrias de codebook grande (hasta 1,46x en prefill en las geometrias afectadas), una relajacion de subvector ragged (hasta 1,34x), un brazo fusionado d8 y una memoizacion de routing (aproximadamente 2%). Tambien se incluye un limite por defecto de cache de buffers (`VQLAB_CACHE_LIMIT_GB`) para devolver al sistema las asignaciones transitorias de prefill. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo, heredadas del modelo base.
- Razonamiento y generacion de codigo: el autor reporta KL especificamente sobre corpus de codigo publico, lo que indica que el comportamiento en codigo se conserva razonablemente frente al teacher.
- Vision: incluye torre de vision en bf16 (+0,85 GiB), con generacion de imagen verificada en un pipeline exo de 2 nodos tras la reconstruccion.
- Decodificacion especulativa mediante cabezal MTP opcional (+5,4 GiB), compatible con el fork `mtp-stage1` de exo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; se advierte que con MTP activo exo sirve peticiones de forma secuencial, por lo que no es adecuado para cargas concurrentes o multi-agente.
- Capacidades multilingues: los metadatos solo declaran `en`; el multilingueismo del modelo base no se confirma en la informacion disponible.
- Despliegue multi-nodo: verificado sobre pipeline exo de 2 nodos.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: el formato esta pensado para `mlx-lm` en Macs con memoria unificada amplia (a partir de ~128 GiB para pesos de texto), permitiendo ejecutar un modelo de escala 397B sin GPU de datacenter.
- Despliegue multi-nodo con exo: el autor verifica generacion de texto e imagen en un pipeline de 2 nodos, lo que habilita servir el modelo repartiendo capas entre varias maquinas Apple.
- Generacion de codigo asistida: la KL sobre corpus de codigo publico (32,3 millinats, la mas baja de la escalera VQ) sugiere que la build conserva bien el comportamiento del teacher en tareas de programacion, util para autocompletado y refactorizacion en local.
- Procesamiento de documentos con vision: la torre de vision en bf16 permite tareas de imagen a texto (descripcion, extraccion de contenido) sin degradacion por cuantizacion en ese componente.
- Investigacion sobre cuantizacion: la model card publica una escalera completa de builds VQ (2,2 a 3,1 bpw) medida con el mismo instrumento KL, lo que la convierte en material de referencia para estudiar el compromiso tamano-calidad en MoE de gran escala.
- Experimentacion con decodificacion especulativa: el cabezal MTP opcional permite medir aceleracion por drafting en un modelo de este tamano, util para evaluar latencia en entornos de un solo usuario.
- Prototipado de asistentes conversacionales de un solo hilo: dado que con MTP activo exo serializa peticiones, encaja en escenarios de demo o uso personal mas que en servicios concurrentes.

## Benchmarks y rendimiento

La model card publica una tabla de divergencia KL frente al teacher bf16 de la propia familia (top-64 cacheado, 12288 tokens, tres corpus: prosa, codigo publico y literario), en millinats por token. Menor es mejor.

| Build | GiB (texto) | Prosa | Codigo | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-2.2bpw (v2, mixta) | 88,7 | 276,4 | 98,6 | 183,1 | 186,0 | 84,8% |
| VQ-2.4bpw | 95,7 | 230,4 | 87,7 | 134,1 | 150,7 | 86,2% |
| VQ-2.6bpw | 105,5 | 164,1 | 58,1 | 60,5 | 94,2 | 88,5% |
| spicyneuron 2.6bit (affine) | 120,6 | 332,1 | 98,4 | 241,0 | 223,8 | 83,5% |
| VQ-3.1bpw (esta build) | 125,3 | 91,4 | 32,3 | 16,3 | 46,7 | 91,7% |

El autor advierte que estas filas son solo de la escalera VQ y no son comparables con la tabla de comparadores afines mas abajo en la model card, medida solo en prosa a 2048 tokens con un instrumento anterior. Tambien senala que en esta familia la perplejidad no es monotona en calidad y que debe priorizarse la KL sobre logits cacheados del teacher. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 125,3 GiB para pesos de texto; 131,6 GiB de descarga completa incluyendo torre de vision (+0,85 GiB) y cabezal MTP opcional (+5,4 GiB). La memoria residente baja en aproximadamente 16,40 GiB respecto a la revision anterior gracias a vq-skipzero.
- GPU recomendadas: el formato es especifico para Apple Silicon via `mlx-lm`; no se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Consumer GPU: no cabe en ninguna GPU de consumo convencional por el volumen de pesos; el objetivo declarado son maquinas Apple con memoria unificada amplia y configuraciones multi-nodo.
- Opciones de despliegue: `mlx-lm` sin parches (runtime incluido en el repo); pipelines multi-nodo con el fork de exo `mtp-stage1` para decodificacion especulativa; Knurlogic para instrucciones de ejecucion, multi-Mac, drafting y vision. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo mejoras relativas de prefill en geometrias afectadas (hasta 1,46x con kernel de codebook en dispositivo, hasta 1,34x con subvector ragged, ~2% por memoizacion de routing). Con MTP activo, exo sirve peticiones de forma secuencial.
- Gestion de memoria: limite por defecto de cache de buffers configurable con `VQLAB_CACHE_LIMIT_GB` (`0` lo desactiva) para que el pico de prefill con prompts largos se mantenga cerca de la memoria residente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-VQ-3.1bpw (esta build) | 64,47B (safetensors) | no disponible | VQ ~3,1 bpw, safetensors mlx | apache-2.0 | Hugging Face, 56 descargas |
| Qwen3.5-397B-A17B (teacher) | no disponible | no disponible | bf16 | apache-2.0 | Hugging Face (modelo base) |
| VQ-2.6bpw (misma familia de builds) | mismo base | no disponible | VQ ~2,6 bpw, 105,5 GiB texto | apache-2.0 | Hugging Face |
| spicyneuron 2.6bit (affine) | mismo base | no disponible | affine 2,6 bits, 120,6 GiB texto | no disponible | Hugging Face |

La comparativa relevante es interna a la escalera de cuantizaciones del mismo teacher: esta build sacrifica 19,8 GiB frente a VQ-2.6bpw a cambio de reducir la KL media de 94,2 a 46,7 millinats y subir el top-1 de 88,5% a 91,7%. Frente a la alternativa affine de 2,6 bits, ofrece mejor KL (46,7 frente a 223,8) con solo 4,7 GiB mas de pesos de texto. No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y riesgos de alucinacion del teacher Qwen3.5-397B-A17B, que no se documentan en la informacion disponible.
- La correccion de septiembre de 2026 implica que las cifras publicadas con anterioridad eran ligeramente optimistas; la build actual es algo mas pequena y algo peor que la anunciada originalmente.
- La revision vq-skipzero no ha sido puntuada en KL; solo se verifico que las filas vivas son byte-identicas y que la generacion funciona.
- El autor advierte explicitamente de que la perplejidad no es una metrica fiable de calidad en esta familia; usar KL sobre logits del teacher.
- Idiomas: los metadatos solo declaran ingles; el soporte multilingue del base no esta confirmado.
- Longitud de contexto no documentada en la informacion disponible.
- Con MTP activo, exo serializa las peticiones, por lo que no sirve para cargas concurrentes o multi-agente.
- Dependencia de un runtime y un ecosistema muy especificos (mlx-lm, fork de exo, Knurlogic); no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Requiere hardware Apple Silicon con memoria unificada muy amplia o configuraciones multi-nodo; no es desplegable en GPU de consumo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia y los terminos del modelo base antes de produccion.
- Modelo con muy poca traccion (56 descargas, 0 likes) y mantenido por un autor individual; no hay garantia de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
