# TheDrainFlorist/Qwen3.6-35B-A3B-VQ-5.4bpw

## Resumen

Qwen3.6-35B-A3B-VQ-5.4bpw es una cuantizacion vectorial (vector quantization, VQ) del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario TheDrainFlorist para su ejecucion en Apple Silicon mediante MLX. El objetivo no es otro que comprimir un modelo MoE multimodal de gran tamano hasta 22,2 GiB manteniendo la mayor fidelidad posible respecto al teacher en bf16, algo que consigue situandose entre las cuantizaciones afines de 8 y 4 bits de mlx-community en la metrica de divergencia KL.

El checkpoint incluye el runtime VQ empaquetado como `model.py` dentro del propio repositorio, de modo que funciona con `mlx-lm` estandar sin parches, y anade un cabezal de decodificacion especulativa MTP (`mtp-head-q6.safetensors`, 0,70 GiB) extraido de la release bf16 del modelo base. La licencia es Apache 2.0, heredada del modelo original.

Es relevante ahora porque demuestra que la cuantizacion vectorial con codebooks puede superar a la cuantizacion afin escalar en la misma huella de memoria: en 22,2 GiB este build mide 28,1 millinats de KL frente a los 38,7 que predice la frontera afin interpolada a ese tamano, un factor de 1,4 por debajo de la linea. El dato de parametros en safetensors (8.431.654.256) corresponde a los pesos efectivamente almacenados en el repo, no al total del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen3_5_moe en MLX), con torre de vision en bf16 |
| Parametros totales | 35B (modelo base); 8.431.654.256 en safetensors del repo cuantizado |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) a 5,4 bits por peso, con codebooks; cabezal MTP a 6 bits, grupo 32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model.py` empaquetado y sidecar `mtp-head-q6.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales, ya que todas las builds de esta familia conservan la torre de vision en bf16. Esta release no reentrena el modelo: aplica cuantizacion vectorial sobre los pesos del release bf16, sustituyendo la cuantizacion afin escalar habitual por codebooks vectoriales, y empaqueta el kernel de inferencia correspondiente en `model.py`. Se distribuye ademas un cabezal de prediccion multi-token (MTP) de 0,70 GiB, correspondiente a la capa `mtp.*` del release bf16, cuantizado a 6 bits con grupo 32.

El trabajo de validacion es inusualmente detallado para una cuantizacion: se reportan dos ajustes independientes de la misma receta (28,141 y 27,927 millinats), con una dispersion de 0,214 millinats que el autor identifica como el suelo de ruido entre ajustes. La evaluacion se realiza sobre logits cacheados del teacher (top-64) en 12288 tokens y tres corpus (prosa, codigo publico y literario), con una pasada en streaming validada contra un forward completo del modelo. Las actualizaciones de runtime de septiembre de 2026 incluyen kernels de expertos MoE con cargas de codebook en uint32, un kernel de codebook en dispositivo para geometrias de codebook grande (hasta 1,46x en prefill), una relajacion de subvectores irregulares (hasta 1,34x) y una memoizacion de routing (aproximadamente 2%), con equivalencia bit a bit o a 1 ULP en la salida.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, con pipeline declarado `text-generation`.
- Capacidades multimodales heredadas del modelo base, con torre de vision en bf16 incluida en el checkpoint.
- Razonamiento multi-paso y decodificacion especulativa mediante el cabezal MTP incluido, que acelera la generacion al proponer varios tokens por paso.
- Ejecucion nativa en Apple Silicon a traves de MLX, con `mlx-lm` y `mlx_vlm`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente `en`; no se documentan otros idiomas.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada alta: el build ocupa 22,2 GiB, de modo que un Mac Studio o un MacBook Pro con 32 GB o mas puede cargarlo en MLX sin cuantizacion adicional, algo inviable con el release bf16 de 65,4 GiB.
- Sustitucion de cuantizaciones de 4 bits en produccion local: con 92,22% de acuerdo top-1 y 28,1 millinats de KL frente al 85,61% y 78,6 millinats de la build de 4 bits, es la opcion preferible cuando se necesita fidelidad cercana a 8 bits pero no se dispone de 35 GiB de memoria.
- Prototipado de asistentes conversacionales con entrada de imagenes: la torre de vision en bf16 permite describir capturas, diagramas o documentos escaneados sin cambiar de modelo.
- Generacion asistida de codigo en local: el corpus de codigo es el que muestra mayor KL absoluto en todos los escalones (345,1 millinats en este build), por lo que conviene usarlo con revision humana y tests automatizados antes de integrar salida en un repositorio.
- Aceleracion de generacion interactiva con MTP: en escenarios de un solo usuario, el cabezal MTP reduce el numero de pasos de decodificacion; el autor advierte que con MTP activo el servido es secuencial, por lo que no sirve para cargas concurrentes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica la escalera completa de builds VQ sobre el mismo instrumento de KL, lo que lo convierte en un banco de pruebas util para investigar cuantizacion vectorial frente a afin.
- Experimentacion docente o de investigacion en hardware de consumo Apple: al no requerir GPU NVIDIA ni parches de runtime, reduce la barrera de entrada para estudiar modelos MoE multimodales de 35B.

## Benchmarks y rendimiento

Divergencia KL respecto al teacher bf16 de la propia familia (top-64 cacheado, 12288 tokens, tres corpus; millinats por token, menor es mejor):

| Build | GiB | Prosa | Codigo | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-3.4bpw | 13,8 | 73,3 | 520,2 | 207,5 | 267,0 | 89,4% |
| VQ-3.8bpw | 15,7 | 44,5 | 423,6 | 101,4 | 189,8 | 91,4% |
| VQ-4.6bpw | 18,7 | 33,7 | 409,2 | 58,3 | 167,1 | 92,7% |
| VQ-5.4bpw (este) | 22,2 | 21,6 | 345,1 | 33,5 | 133,4 | 94,0% |

Comparativa con cuantizaciones afines (corpus de arbitraje, ventanas de 2048 tokens, `mlx-lm` sin modificar):

| Build | Tamano | KL a bf16 (mnats/tok) | Acuerdo top-1 |
|---|---|---|---|
| bf16 | 65,4 GiB | 0 | 100% |
| mlx-community 8-bit | 35,1 GiB | 7,4 | 96,18% |
| Este modelo (VQ-5.4bpw) | 22,2 GiB | 28,1 | 92,22% |
| mlx-community 4-bit | 19,0 GiB | 78,6 | 85,61% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte explicitamente de que la perplejidad no es monotona en calidad en esta familia y que la clasificacion debe hacerse por KL.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 22,2 GiB para los pesos, mas overhead de contexto y activaciones; en la practica se recomienda un minimo de 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1 Pro/Max/Ultra en adelante); el runtime es MLX y no se distribuyen pesos GGUF ni safetensors para CUDA.
- GPU NVIDIA: no soportado por esta build; para A100, H100 o RTX 4090 habria que recurrir al modelo base o a otras cuantizaciones.
- Cabe en GPU de consumo Apple: si, en configuraciones con 32 GB o mas de memoria unificada; en Mac de 16 GB no es viable.
- Opciones de despliegue: `mlx-lm` y `mlx_vlm` con el `model.py` empaquetado; servido mediante Knurlogic segun la model card; la ruta anterior con exo y `--mtp` queda explicitamente obsoleta en la revision de octubre de 2026.
- Latencia y throughput: no disponibles como cifras absolutas; se documentan mejoras relativas de prefill de hasta 1,46x y 1,34x en las geometrias afectadas por los nuevos kernels, sin que el autor reclame una aceleracion general del lineup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | KL / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-VQ-5.4bpw | 35B (3B activos) | no disponible | 22,2 GiB (MLX) | 28,1 mnats, 92,22% top-1 | Apache 2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B mlx-community 8-bit | 35B (3B activos) | no disponible | 35,1 GiB (MLX) | 7,4 mnats, 96,18% top-1 | Apache 2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B mlx-community 4-bit | 35B (3B activos) | no disponible | 19,0 GiB (MLX) | 78,6 mnats, 85,61% top-1 | Apache 2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B bf16 | 35B (3B activos) | no disponible | 65,4 GiB (MLX) | referencia, 100% top-1 | Apache 2.0 | Hugging Face, MLX |

Las tres alternativas comparten arquitectura y modelo base, por lo que la comparacion se reduce a la relacion entre huella de memoria y fidelidad. Frente a la build de 4 bits, este modelo ocupa 3,2 GiB mas y reduce el KL en un factor de 2,8; frente a la de 8 bits, ahorra 12,9 GiB a cambio de multiplicar el KL por 3,8.

## Limitaciones y advertencias

- Solo declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado y no deberia asumirse.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del modelo base antes de disenar flujos con ventanas largas.
- El corpus de codigo presenta la mayor divergencia en todos los escalones (345,1 millinats en este build), por lo que la generacion de codigo es el area mas degradada respecto a bf16.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade una degradacion medible de 5,8 puntos de acuerdo top-1 respecto a bf16, con el consiguiente aumento de salidas divergentes.
- El autor advierte de que la perplejidad no es una metrica fiable en esta familia y que modelos mas danados pueden puntuar mejor en muestras finitas; cualquier evaluacion propia deberia usar KL contra logits del teacher o tareas aguas abajo.
- Con decodificacion especulativa MTP activada, el servido es secuencial: no es apto para cargas concurrentes ni para multiples agentes en paralelo.
- Dependencia de un `model.py` empaquetado en el repositorio: actualizar `mlx-lm` por encima de la version validada puede romper la compatibilidad, y la revision concreta debe fijarse por hash de commit.
- Solo 55 descargas y 0 likes en el momento de la consulta: es un artefacto de un autor individual, sin el respaldo de un equipo de mantenimiento, lo que implica riesgo de abandono.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.6-35B-A3B, que conviene verificar por separado.
- El numero de parametros reportado en safetensors (8.431.654.256) no coincide con la nomenclatura 35B del modelo base; es un reflejo del almacenamiento cuantizado y no debe usarse para estimar requisitos de computo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.6-35B-A3B-VQ-5.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime de servido Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP (ruta obsoleta segun la model card): https://github.com/noahzelezny/exo
