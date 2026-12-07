# TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3bpw

## Resumen

Qwen3.5-397B-A17B-VQ-3bpw es una cuantizacion vectorial (VQ) del modelo Qwen3.5-397B-A17B, un transformer MoE de gran escala desarrollado por Alibaba Qwen. El build lo publica el usuario independiente TheDrainFlorist y esta pensado especificamente para Apple Silicon mediante la libreria `mlx-lm`, sin parches ni kernels personalizados. El objetivo es ofrecer la mayor calidad posible de este modelo en un tamano que quepa en maquinas con memoria unificada abundante: 125,3 GiB de pesos de texto (131,6 GiB de descarga completa con la torre de vision en bf16 y la cabeza MTP opcional).

La relevancia de esta ficha esta en que no es un modelo nuevo, sino una compresion agresiva a aproximadamente 3,1 bits por peso con un instrumento de evaluacion poco habitual: divergencia KL contra el profesor bf16 sobre logits cacheados, en lugar de perplejidad. El autor documenta que en esta familia la perplejidad no es monotona respecto a la calidad, de modo que la KL se convierte en la metrica de referencia. El resultado declarado es una KL media de 46,7 millinats por token y un top-1 del 91,7%, el mejor rung de la escalera VQ publicada.

Conviene subrayar que la model card contiene correcciones sustanciales de revisiones anteriores (capas 57-59 mal cuantizadas en affine 3-bit, corregidas en septiembre de 2026) y una optimizacion posterior (`vq-skipzero`) que elimina filas muertas y reduce 16,40 GiB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.5), con torre de vision y cabeza MTP de decodificacion especulativa |
| Parametros totales | 64.470.041.104 (~64,5 mil millones segun safetensors del repo cuantizado); el modelo base se denomina 397B-A17B |
| Parametros activos | no disponible en la informacion proporcionada (el nombre del base sugiere ~17B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion vectorial (VQ) a ~3,1 bits por peso, grupos de 64 elementos, formato `vq-skipzero`; torre de vision en bf16; cabeza MTP en q6 |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.5, con 60 capas segun se deduce de la changelog (el autor menciona "layers 0-56 de un modelo de 60 capas" y las capas 57-59). Incluye una torre de vision en bf16 (+0,85 GiB) y una cabeza MTP opcional (+5,4 GiB) para decodificacion especulativa. Esta publicacion no entrena el modelo: cuantiza el profesor bf16 mediante ajuste de codebooks vectoriales por modulo, con geometria uniforme en las 60 capas tras la correccion del 20 de septiembre de 2026.

La innovacion tecnica principal es el formato `vq-skipzero`: el 12,43% de los grupos de 64 elementos del profesor Qwen3.5-397B corresponden a filas de salida con pesos del orden de 1e-29; esas filas se eliminan en disco y en memoria y emiten ceros exactos, mientras las filas vivas permanecen identicas byte a byte (verificado con `vqlab sz-check` en todos los modulos). El autor advierte que la evaluacion se hace por KL sobre logits cacheados (top-64, 12.288 tokens, tres corpus: prosa, codigo publico y literario), no por perplejidad. No se documentan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, con pipeline `text-generation`.
- Generacion de imagenes descrita en la model card: se menciona verificacion de "text and image generation" sobre un pipeline exo de 2 nodos, lo que implica entrada/salida multimodal a traves de la torre de vision.
- Razonamiento multi-paso y agentes: la card menciona cargas de trabajo "concurrent / multi-agent" y advierte que MTP debe desactivarse en esos casos.
- Decodificacion especulativa mediante cabeza MTP opcional, con el fork `mtp-stage1` de exo.
- Ejecucion distribuida multi-Mac mediante exo (pipeline de 2 nodos verificado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`); no se documentan otras lenguas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: el build esta disenado para `mlx-lm` sin parches, de modo que un equipo con memoria unificada suficiente (del orden de 130 GiB para la descarga completa) puede ejecutar un MoE de la familia Qwen3.5 sin GPU de datacenter.
- Despliegue distribuido en cluster de Macs: con exo se puede repartir el modelo en varios nodos; la card cita una verificacion en pipeline de 2 nodos, util para laboratorios con varios Mac Studio.
- Generacion de texto de alta calidad con restricciones de memoria: la KL media de 46,7 millinats frente al profesor bf16 hace que este rung sea el adecuado cuando se prioriza fidelidad al modelo original sobre velocidad o tamano.
- Analisis de codigo y prosa tecnica: el corpus de evaluacion incluye codigo publico, con KL de 32,3 millinats, el mejor resultado de la escalera VQ en ese dominio; adecuado para asistentes de programacion que toleren latencia alta.
- Experimentacion en investigacion de cuantizacion: el repo publica la escalera completa (2,2 / 2,4 / 2,6 / 3,1 bpw) medida con el mismo instrumento, lo que permite reproducir estudios de compromiso bits-calidad con `vqlab`.
- Procesamiento multimodal por lotes: la torre de vision en bf16 permite tareas de imagen a texto en entornos donde no se requiere baja latencia.
- Decodificacion especulativa en modo single-request: con la cabeza MTP y exo `--mtp`, util para generacion interactiva de un unico usuario donde el throughput por peticion importa mas que la concurrencia.

## Benchmarks y rendimiento

Los datos publicados son de divergencia KL (millinats por token, menor es mejor) contra el profesor bf16, con top-64 cacheado, 12.288 tokens y tres corpus. La columna top-1 es el porcentaje de acierto del token mas probable.

| Build | GiB (texto) | Prosa | Codigo | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-2.2bpw (v2, mixto) | 88,7 | 276,4 | 98,6 | 183,1 | 186,0 | 84,8% |
| VQ-2.4bpw | 95,7 | 230,4 | 87,7 | 134,1 | 150,7 | 86,2% |
| VQ-2.6bpw | 105,5 | 164,1 | 58,1 | 60,5 | 94,2 | 88,5% |
| spicyneuron 2.6bit (affine) | 120,6 | 332,1 | 98,4 | 241,0 | 223,8 | 83,5% |
| **VQ-3.1bpw (este)** | **125,3** | **91,4** | **32,3** | **16,3** | **46,7** | **91,7%** |

El autor advierte que estas filas no son comparables con la tabla de comparadores affine que aparece mas abajo en la model card, medida solo en prosa, con 2.048 tokens y un instrumento anterior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La revision `vq-skipzero` no ha sido puntuada por KL, aunque las filas vivas son identicas byte a byte a la revision anterior.

## Requisitos de hardware

- Memoria para pesos de texto: 125,3 GiB; descarga completa 131,6 GiB (incluye torre de vision de 0,85 GiB y cabeza MTP de 5,4 GiB).
- Memoria residente: la card indica que la memoria residente baja en aproximadamente la misma cantidad que el recorte de pesos (16,40 GiB menos que la revision previa de 141,71 GiB).
- GPU recomendadas: el build es exclusivamente `mlx`, por lo que el hardware objetivo es Apple Silicon (Mac Studio, MacBook Pro con memoria unificada alta). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; requiere memoria unificada del orden de 128 GiB o superior, lo que excluye practicamente todas las GPU consumer convencionales.
- Despliegue: `mlx-lm` en stock, sin parches; exo (fork `mtp-stage1`) para multi-nodo y para MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la card cita mejoras de prefill de hasta 1,46x en geometrias de codebook grande y hasta 1,34x en relajacion de subvectores irregulares, mas una memoizacion de routing de ~2%; no se publican valores absolutos de tokens por segundo. Con MTP activo, exo sirve peticiones de forma secuencial, lo que limita la concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B (base) | 397B totales, ~17B activos (segun denominacion) | no disponible | bf16 | Apache 2.0 | Hugging Face |
| VQ-3.1bpw (este build) | 64,5B en safetensors cuantizados | no disponible | VQ ~3,1 bpw | Apache 2.0 | Hugging Face, 56 descargas |
| VQ-2.6bpw | no disponible | no disponible | VQ 2,6 bpw, 105,5 GiB | Apache 2.0 | Misma familia de builds |
| spicyneuron 2.6bit (affine) | no disponible | no disponible | affine 2,6 bit, 120,6 GiB | no disponible | Referencia en la card |

La comparacion relevante es interna a la escalera VQ: este build ocupa el extremo de maxima calidad con 125,3 GiB, frente a los 88,7 GiB del rung 2,2bpw, a costa de una KL media de 46,7 frente a 186,0. El comparador affine de 2,6 bits, con 120,6 GiB, obtiene una KL media de 223,8 en la medicion antigua solo de prosa, claramente peor que este build. No se dispone de datos de benchmarks estandar que permitan comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card documenta un error de cuantizacion corregido: las capas 57-59 estaban en affine 3-bit en lugar de VQ, lo que hacia los numeros publicados "mildly optimistic"; las cifras actuales corresponden a los pesos corregidos, ligeramente peores y mas pequenos.
- La revision `vq-skipzero` no ha sido puntuada por KL; solo se verifico la identidad byte a byte de las filas vivas y la generacion.
- El autor advierte que la perplejidad no es monotona en calidad en esta familia; usar KL, no perplejidad, para comparar rungs.
- Idiomas: solo se declara ingles en los metadatos; no hay evidencia de calidad en castellano ni en otras lenguas.
- Contexto maximo: no disponible, lo que impide planificar cargas de contexto largo con garantias.
- Concurrencia: con MTP activo, exo sirve peticiones de forma secuencial; inadecuado para cargas multi-agente o de alto paralelismo.
- Dependencia de ecosistema: solo `mlx` y Apple Silicon; no hay pesos GGUF ni soporte para vLLM, TGI o llama.cpp.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser una cuantizacion agresiva a ~3,1 bits, cabe esperar degradacion adicional respecto al profesor bf16, cuantificada en la tabla de KL.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del build cuantizado en produccion.
- Repo de 457,9 GB de tamano total, lo que implica requisitos de almacenamiento considerables durante la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Runtime y herramientas Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
