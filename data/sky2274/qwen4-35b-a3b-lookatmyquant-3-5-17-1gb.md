# sky2274/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB es una cuantizacion extrema del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) realizada por el usuario sky2274 mediante la herramienta LookAtMyQuant en su version 3, con un esquema de empaquetado denominado "disk-streaming split" que permite ejecutar el modelo con un pico de RAM de 3,5 GB y 17,1 GB de almacenamiento flash. El checkpoint deriva de los pesos verificados de LookAtMyQuant v3 de 11,8 GB y esta disenado para caber en un presupuesto de memoria de 8 GB, tipico de un smartphone o un portatil de gama media.

La innovacion principal es la division del modelo en pesos residentes en memoria (capas densas, cabeza de salida, routers y 644 expertos enrutados "calientes") y pesos transmitidos desde disco mediante `os.pread` (embedding de tokens de 1,02 GB y tabla n-gram de 6,88 GB), junto con 9.596 expertos "frios" almacenados en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes. El modelo ofrece tres modos de router (`stock`, `balanced`, `fast`) que intercambian precision de razonamiento por velocidad de lectura de disco.

Es relevante porque demuestra que un MoE de 35B parametros totales puede ejecutarse en hardware de consumo muy limitado mediante tecnicas agresivas de cuantizacion y streaming, a costa de latencia elevada en decodificacion (9,8 tok/s en Apple M5 Max en modo `stock`, 2,4 tok/s en H100). El repositorio tiene 0 descargas y 0 likes, y la licencia no esta especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B |
| Parametros totales | 35B (heredado del modelo base) |
| Parametros activos | A3B (3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 128K (cap de evaluacion indicado en la model card) |
| Tipos de cuantizacion | LookAtMyQuant v3 con tabla comprimida de 6,88 GB; tier de vision 2.5bpw por defecto; MTP en 3 bits |
| Idiomas soportados | en (segun tags de Hugging Face) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint empaquetado `qwen4-packed-1-split`), ficheros `layer_XX_cold.bin` |
| Tamano del repo | 19,9 GB |
| Pico de RAM | 3,50 GB (2,79 GB pesos calientes + 256 MB cache LRU + ~0,45 GB KV cache y overhead) |
| Almacenamiento flash | 17,1 GB (9,20 GB expertos frios + tabla n-gram + embedding) |
| Runtime | lookatmyquant >= 0.6.2 (MLX y CUDA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos originales se han comprimido y reorganizado mediante LookAtMyQuant v3. La model card no detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esos datos corresponden a la documentacion oficial de Qwen, no incluida en la informacion proporcionada.

La innovacion tecnica del checkpoint es el esquema de streaming desde disco: los expertos enrutados se dividen en "calientes" (644, residentes en memoria) y "frios" (9.596, en disco), con una cache LRU de 256 MB para los frios. Los routers son intercambiables en caliente mediante `steering.safetensors`, con tres modos que alteran la tasa de acierto RAM+LRU y la precision. Ademas, el modelo soporta decodificacion especulativa nativa (Multi-Token Prediction, MTP) con un companero de 373,6 MB en 3 bits y 3,054 tokens por paso de verificacion, desactivado por defecto para respetar el techo de RAM. Tambien soporta vision multimodal mediante un repositorio companero con tier 2.5bpw por defecto (139,6 MB).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento extendido ("thinking") evaluado en benchmarks `xhigh`.
- Razonamiento matematico de competicion (AIME 2025: 95,33% en modo `stock`).
- Razonamiento cientifico de posgrado (GPQA Diamond: 86,03% en modo `stock`).
- Generacion de codigo (LiveCodeBench v6: 69,14% en modo `stock`).
- Vision multimodal mediante `--image <path-or-url>` con tier 2.5bpw por defecto y modos de colocacion `auto|offload|stream|resident|cpu`.
- Decodificacion especulativa nativa (MTP) opcional con `--mtp`, con muestreo greedy y por temperatura sin perdida.
- Soporte de multiples modos de router (`stock`, `balanced`, `fast`) para ajustar el equilibrio precision/velocidad.
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA.
- Idiomas: solo ingles declarado en los tags.

## Casos de uso

- Inferencia en smartphones de 8 GB: el checkpoint esta dimensionado para caber en un presupuesto de 8 GB de memoria, permitiendo ejecutar un MoE de 35B en un telefono de gama alta con streaming desde flash.
- Portatiles de gama media sin GPU dedicada: con 3,5 GB de pico de RAM, el modelo puede correr en un portatil de 8 GB junto al sistema operativo, usando MLX en Apple Silicon o CUDA en NVIDIA.
- Razonamiento matematico offline en dispositivos moviles: el modo `stock` alcanza 95,33% en AIME 2025, adecuado para asistentes de resolucion de problemas sin conexion.
- Analisis de graficos e imagenes en el dispositivo: con `--image` y el tier de vision 2.5bpw (139,6 MB), se pueden procesar capturas y graficos sin enviar datos a la nube.
- Prototipado de agentes con razonamiento multi-paso en entornos con memoria muy limitada, usando el modo `fast` para priorizar velocidad (13,2 tok/s en M5 Max) sobre precision.
- Educacion y demostraciones de tecnicas de cuantizacion y streaming de MoE: el checkpoint sirve como referencia reproducible de LookAtMyQuant v3 con benchmarks publicados.
- Evaluacion comparativa de modos de router: permite medir en el mismo dispositivo el intercambio entre tasa de acierto de cache, lectura de disco y precision en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `GSQ-RCO-eval` `xhigh` (1.419 completaciones, cap 128K):

| Modo de router | Acierto RAM+LRU (%) | Lectura fria por token (MB) | KL thinking (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 38,9 | 195,4 | 0,0176 | 95,33 | 86,03 | 69,14 | **83,50** |
| `balanced` | 60,5 | 128,0 | 0,0400 | — | — | — | — |
| `fast` | 76,4 | 78,1 | 0,0470 | 85,00 | 70,20 | 60,76 | **71,99** |

Memoria y velocidad medidas:

| Hardware | Modo | Memoria activa (GB) | Pico (GB) | Carga en caliente (s) | Decodificacion (tok/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 2,39 | 3,08 Metal (3,25 RSS) | 1,48 | 9,8 |
| Apple M5 Max (MLX) | `balanced` | 2,39 | 3,13 Metal (3,34 RSS) | 1,09 | 11,1 |
| Apple M5 Max (MLX) | `fast` | 2,39 | 3,10 Metal (3,34 RSS) | 1,00 | 13,2 |
| NVIDIA H100 (CUDA) | `stock` | — | 3,28 VRAM | 3,31 | 2,4 |
| NVIDIA H100 (CUDA) | `balanced` | — | 3,28 VRAM | — | 2,8 |
| NVIDIA H100 (CUDA) | `fast` | — | 3,28 VRAM | — | 3,4 |

La model card afirma que el modo `stock` supera a ISTA-DASLab IQ2_S (11,88 GB) y a Unsloth UD-Q2_K_XL (16,16 GB) en 3,5 GB de RAM, aunque no se aportan las cifras concretas de esos competidores.

## Requisitos de hardware

- Pico de RAM: 3,50 GB (2,79 GB pesos calientes + 256 MB cache LRU + ~0,45 GB KV cache y overhead).
- Almacenamiento flash: 17,1 GB para el checkpoint completo (9,20 GB expertos frios + 6,88 GB tabla n-gram + 1,02 GB embedding).
- GPU recomendadas: Apple M5 Max (medido, 9,8-13,2 tok/s) y NVIDIA H100 (medido, 2,4-3,4 tok/s). No hay datos medidos para otras GPU.
- Cabe en GPU de consumo: disenado para telefonos y portatiles de 8 GB; no se especifican modelos concretos de GPU de consumo (RTX 4090, etc.) con mediciones.
- Opciones de despliegue: `lookatmyquant >= 0.6.2` (MLX en Apple Silicon, CUDA en NVIDIA); MTP requiere `>= 0.7.0`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: carga en caliente de 1,00-1,48 s en M5 Max y 3,31 s en H100.
- Throughput: 9,8-13,2 tok/s en M5 Max segun modo; 2,4-3,4 tok/s en H100 (limitado por el streaming desde disco).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB (este) | 35B (3B activos) | 128K | 3,50 GB | no disponible | Hugging Face, 0 descargas |
| ISTA-DASLab IQ2_S (citado en la model card) | no disponible | no disponible | 11,88 GB | no disponible | no disponible |
| Unsloth UD-Q2_K_XL (citado en la model card) | no disponible | no disponible | 16,16 GB | no disponible | no disponible |
| Qwen4-35B-A3B (modelo base) | 35B (3B activos) | 128K | no disponible | no disponible | Hugging Face (Qwen) |

La model card solo aporta comparaciones cualitativas con las cuantizaciones IQ2_S y UD-Q2_K_XL, sin cifras de rendimiento de esos modelos. No se dispone de datos de benchmarks cruzados con otras alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Solo ingles declarado en los tags; el rendimiento en castellano no esta documentado.
- Throughput muy bajo en H100 (2,4-3,4 tok/s) por el cuello de botella del streaming desde disco; no apto para produccion de alta concurrencia.
- El modo `fast` reduce la precision de razonamiento de forma notable (71,99% frente a 83,50% de media en 3 tareas).
- Riesgo de alucinacion inherente al modelo base; no se aportan datos especificos de calibracion.
- Dependencia de la herramienta `lookatmyquant` (version >= 0.6.2, >= 0.7.0 para MTP); no hay soporte documentado para otros runtimes.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- El checkpoint esta empaquetado en un formato propio (`qwen4-packed-1-split`) con ficheros `layer_XX_cold.bin`; no es un safetensors estandar cargable por otras herramientas.
- La vision y el MTP dependen de repositorios companeros separados que deben descargarse aparte.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sky2274/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos LookAtMyQuant v3 11,8 GB (origen): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Variante con tabla completa 16-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Companero MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Companero de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la herramienta: https://github.com/ShinMegamiBoson/lookatmyquant
