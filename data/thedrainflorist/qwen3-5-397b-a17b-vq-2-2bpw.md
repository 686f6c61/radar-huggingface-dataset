# TheDrainFlorist/Qwen3.5-397B-A17B-VQ-2.2bpw

## Resumen

Qwen3.5-397B-A17B-VQ-2.2bpw es una cuantizacion vectorial (VQ) del modelo Qwen3.5-397B-A17B de Alibaba Qwen, publicada por el usuario independiente TheDrainFlorist. No es un modelo entrenado desde cero, sino un artefacto de compresion agresiva: reduce un modelo MoE de 397.000 millones de parametros a unos 88,7 GiB de pesos de texto (95,0 GiB de descarga completa, incluyendo la torre de vision en bf16 y una cabeza MTP opcional), con el objetivo declarado de que quepa y funcione en una unica maquina Apple Silicon de 128 GB de memoria unificada mediante `mlx-lm` estandar.

La relevancia del artefacto es precisamente esa: permite ejecutar un modelo de escala frontier en hardware de consumo de gama alta (Mac Studio o MacBook Pro con M3/M4 Max o Ultra de 128 GB), sin cluster y sin parches. El precio es una fidelidad reducida frente al profesor bf16, cuantificada en la propia model card mediante divergencia KL sobre logits cacheados del profesor.

Conviene subrayar que el dato de parametros reportado en los safetensors (62.568.262.992) no coincide con los 397B del nombre ni con el A17B de parametros activos: es el recuento de tensores efectivamente almacenados tras la compresion, no el tamano del modelo original. La ficha siguiente describe el artefacto cuantizado, no el modelo base, del que no se proporcionan especificaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), 60 capas; cuantizacion vectorial post-entrenamiento con geometria mixta (codebooks d8 y d4) |
| Parametros totales | 397B en el modelo base; 62.568.262.992 tensores almacenados en este artefacto |
| Parametros activos | 17B (A17B, segun la denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ a 2,2 bits por peso; codebooks de dimension 8 (d8) y 4 (d4); filas muertas eliminadas (formato vq-skipzero) |
| Idiomas soportados | en (ingles declarado; el resto, no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`) |
| Tamano de pesos de texto | 88,72 GiB |
| Descarga completa | 95,0 GiB (incluye torre de vision bf16 de +0,85 GiB y cabeza MTP opcional de +5,4 GiB) |
| Cuantizacion de la cabeza MTP | q6 (`mtp-head-q6.safetensors`) |
| Version servida | v2 (geometria mixta), revision con skip-zero del 2026-10-01 |
| Descargas / likes | 67 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 60 capas, con 397B de parametros totales y 17B activos por token. Sobre ese modelo, el autor aplica cuantizacion vectorial: en lugar de escalar y cero por bloque (cuantizacion afin clasica), cada grupo de pesos se aproxima por un vector de un codebook aprendido, lo que permite bajar a 2,2 bits por peso manteniendo una fidelidad mejor que la cuantizacion afin a bits comparables. La build v2 usa geometria mixta: los codebooks de expertos son mayoritariamente d8 (dimension 8, 16384 entradas), con modulos d4 adicionales.

No hubo entrenamiento ni ajuste fino por parte del autor: es una compresion post-entrenamiento evaluada contra el profesor bf16. La metrica empleada es divergencia KL sobre los top-64 logits cacheados del profesor, con 12288 tokens, sobre tres corpus propios (prosa, codigo publico y literario). El autor advierte explicitamente de que la perplejidad no es monotona en calidad en esta familia y que debe ordenarse por KL, no por perplejidad.

La revision del 2026-10-01 introduce el formato vq-skipzero: se eliminan los codigos y escalas de filas de salida cuyo peso profesor es aproximadamente 1e-29 (salidas exactamente cero), lo que reduce los pesos de texto de 100,01 a 88,72 GiB (-11,29 GiB, 10,62%) en 138 modulos skip-zero, manteniendo las filas vivas byte a byte identicas a la revision anterior. El runtime incluye kernels d8 skip-zero y soporte de particionado tensor-parallel de Knurlogic. Se incluye tambien un runtime `model.py` propio que debe usarse en lugar del generico.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5, atenuados por la compresion a 2,2 bits.
- Vision: se distribuye la torre de vision en bf16 (+0,85 GiB), por lo que el artefacto conserva capacidad multimodal de imagen.
- Decodificacion especulativa mediante cabeza MTP opcional (`mtp-head-q6.safetensors`), que acelera la decodificacion en el fork `mtp-stage1` de exo.
- Ejecucion multi-Mac mediante particionado tensor-parallel de Knurlogic.
- Tool calling y razonamiento multi-paso: no disponible en la informacion proporcionada (no se documenta en la model card).
- Capacidades multilingues: solo se declara ingles; el resto, no disponible.

## Casos de uso

- Inferencia local de gran escala en una sola maquina: ejecutar un MoE de 397B en un Mac con 128 GB de memoria unificada mediante `mlx-lm` estandar, sin cluster ni parches, para experimentacion e investigacion con modelos de escala frontier en escritorio.
- Reproduccion de investigacion sobre cuantizacion: el artefacto incluye la escalera completa de builds VQ (2.2, 2.4, 2.6, 3.1 bpw) medidas con el mismo instrumento KL, lo que permite estudiar la relacion entre bits por peso, fidelidad al profesor y calidad percibida.
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia VQ frente a alternativas afines como spicyneuron 2.6bit, con numeros de KL publicados sobre los mismos corpus y posiciones.
- Procesamiento de documentos con componente visual: al conservar la torre de vision en bf16, puede emplearse en tareas de comprension de imagen y texto en local, aunque la fidelidad en 2,2 bpw debe validarse por tarea.
- Despliegue distribuido en dos equipos Apple: mediante el particionado tensor-parallel de Knurlogic se verifico generacion a 37,4 tok/s de decodificacion en un prompt corto entre un M3 Ultra de 96 GB y un M4 Max de 128 GB.
- Generacion asistida con decodificacion especulativa: activando la cabeza MTP con `exo --mtp` en el fork correspondiente para reducir latencia en cargas de un solo request, evitando MTP en escenarios concurrentes o multiagente porque el motor de batching no tiene ruta MTP.
- Laboratorio de alineacion y evaluacion de riesgos: util para medir como degrada una compresion extrema el comportamiento en codigo, prosa y texto literario, usando los tres corpus de la model card como referencia.

## Benchmarks y rendimiento

La model card publica divergencia KL (millinats por token, menor es mejor) frente al profesor bf16 de la propia familia, con logits top-64 cacheados, 12288 tokens y tres corpus. La tabla siguiente reproduce los datos del autor:

| Build | GiB (texto) | Prosa | Codigo | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-2.2bpw (este, v2 mixta) | 88,7 | 276,4 | 98,6 | 183,1 | 186,0 | 84,8% |
| VQ-2.4bpw | 95,7 | 230,4 | 87,7 | 134,1 | 150,7 | 86,2% |
| VQ-2.6bpw | 105,5 | 164,1 | 58,1 | 60,5 | 94,2 | 88,5% |
| spicyneuron 2.6bit (afin) | 120,6 | 332,1 | 98,4 | 241,0 | 223,8 | 83,5% |
| VQ-3.1bpw | 125,3 | 91,4 | 32,3 | 16,3 | 46,7 | 91,7% |

Advertencias del propio autor: las filas VQ se midieron sobre sus revisiones de fila completa, antes de las reconstrucciones skip-zero del 2026-10-01 (que mantienen las filas vivas byte-identicas); no son comparables con la tabla de comparadores afines, medida solo en prosa a 2048 tokens con un instrumento anterior. El rendimiento de decodificacion verificado es de 37,4 tok/s en un prompt corto con particionado Knurlogic entre dos Macs, no un benchmark pareado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 88,72 GiB de pesos de texto; 95,0 GiB de descarga completa con vision y cabeza MTP. El autor lo posiciona como el ajuste mas holgado en un Mac de 128 GB, con aproximadamente 7 GiB mas de margen que la build VQ-2.4bpw.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (M3 Ultra, M4 Max). No se documenta soporte CUDA ni ROCm; la libreria es `mlx`.
- Cabe en GPU de consumo: si, en el sentido de Apple Silicon de gama alta con 128 GB; no en GPUs discretas de consumo tipo RTX 4090 (24 GB).
- Despliegue: `mlx-lm` estandar con el `model.py` incluido en el repo; Knurlogic para ejecucion multi-Mac y particionado tensor-parallel; fork `mtp-stage1` de exo para decodificacion especulativa con MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,4 tok/s de decodificacion en prompt corto con Knurlogic entre M3 Ultra 96 GB y M4 Max 128 GB (no pareado). Se reportan mejoras de prefill por geometria de hasta 1,46x (kernel de codebook en dispositivo), 1,34x (relajacion de subvectores irregulares) y aproximadamente 2% por memo de routing, aplicables solo donde la geometria activa esas rutas; no se reclama una aceleracion global.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-VQ-2.2bpw (este) | 397B totales, 17B activos; 88,7 GiB texto | no disponible | KL medio 186,0; top-1 84,8% | apache-2.0 | Hugging Face, `mlx` |
| VQ-2.4bpw (misma familia) | 397B / 17B; 95,7 GiB texto | no disponible | KL medio 150,7; top-1 86,2% | apache-2.0 | Hugging Face, `mlx` |
| VQ-3.1bpw (misma familia) | 397B / 17B; 125,3 GiB texto | no disponible | KL medio 46,7; top-1 91,7% | apache-2.0 | Hugging Face, `mlx` |
| spicyneuron 2.6bit (afin) | 397B / 17B; 120,6 GiB texto | no disponible | KL medio 223,8; top-1 83,5% | no disponible | Hugging Face |

Dentro de la escalera VQ, este rung es el de menor huella y peor fidelidad al profesor; el 3.1bpw es aproximadamente 4 veces mejor en KL medio a costa de 36,6 GiB adicionales. Frente al comparador afin de 2,6 bits, este build ocupa 31,9 GiB menos y obtiene mejor KL medio (186,0 frente a 223,8), aunque con top-1 inferior (84,8% frente a 83,5% es superior en realidad; la comparacion de top-1 favorece ligeramente a este build). No se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Perdida de fidelidad sustancial: el KL medio de 186,0 millinats por token y un top-1 del 84,8% implican divergencia apreciable respecto al profesor bf16; no es equivalente al modelo original.
- La perplejidad no es una metrica fiable en esta familia segun el autor; un modelo danado puede puntuar mejor que bf16 en una muestra finita. Debe ordenarse por KL.
- La build v2 cambio la geometria de codebooks respecto a v1; los bytes de v1 siguen descargables fijando la revision `4554635165011f67e8166fd94d4bcc8cbf91401c`, pero los numeros publicados corresponden a versiones concretas y no son intercambiables.
- Las filas VQ de la tabla KL no estan puntuadas sobre la revision skip-zero final; la equivalencia se argumenta por identidad byte a byte de las filas vivas y pruebas sinteticas, no por una evaluacion KL completa de esta revision.
- Solo se declara idioma ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente degradado por la compresion.
- Longitud de contexto no disponible: no se puede planificar uso con ventanas largas sin verificacion empirica.
- Dependencia de un runtime propio (`model.py`) y de herramientas de terceros (Knurlogic, fork de exo); no es compatible con el ecosistema estandar de servidores de inferencia.
- MTP desactiva el batching: con MTP habilitado, exo sirve peticiones secuencialmente, inadecuado para cargas concurrentes o multiagente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable dado el nivel de compresion; requiere evaluacion propia antes de produccion.
- Sesgos: no documentados en la model card; heredados del modelo base y potencialmente amplificados por la cuantizacion.
- Licencia apache-2.0 permite uso comercial, pero el artefacto deriva de Qwen3.5-397B-A17B y conviene verificar las condiciones del modelo base y de los pesos redistribuidos.
- El recuento de parametros de los safetensors (62.568.262.992) no refleja el tamano nominal del modelo; no debe usarse para estimar requisitos de memoria del modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Knurlogic (ejecucion multi-Mac y particionado tensor-parallel): https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP (rama `mtp-stage1`): https://github.com/noahzelezny/exo
- Revision v1 fijable: `4554635165011f67e8166fd94d4bcc8cbf91401c`
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
