# TheDrainFlorist/gemma-4-26b-a4b-it-VQ-6.2bpw

## Resumen

gemma-4-26b-a4b-it-VQ-6.2bpw es una compilacion cuantizada mediante vector quantization (VQ) del modelo multimodal google/gemma-4-26b-a4b-it, desarrollada por el usuario TheDrainFlorist. El objetivo es ofrecer una calidad equiparable a bf16 en un tamano de 18.7 GiB (39% del tamano de bf16, que ocupa 48 GiB), manteniendo la capacidad de vision y ejecutandose sobre Apple Silicon con MLX sin necesidad de parchear la libreria.

El modelo base es un transformer con arquitectura Mixture of Experts de 128 expertos y enrutamiento top-8, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. La build incluye el runtime VQ dentro del propio checkpoint como `model.py`, de modo que funciona con `mlx-lm` estandar y con `mlx_vlm` para la parte multimodal.

La relevancia de esta ficha radica en su enfoque de evaluacion: el autor descarta explicitamente la perplejidad como metrica valida para la familia gemma-4-it y utiliza juicio ciego por pares contra bf16 y divergencia KL, documentando que la build es estadisticamente indistinguible de bf16 en generacion literaria (p=0.058, 43% de empates).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (128 expertos, top-8) |
| Parametros totales | 26B (7.250.441.806 parametros en safetensors del repo) |
| Parametros activos | ~4B (segun nomenclatura a4b del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) a 6.2 bits por peso; build de 2 bits etiquetada |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors (MLX), runtime VQ incluido como `model.py` |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 128 expertos y enrutamiento top-8, lo que implica que pequenas perturbaciones en los pesos pueden cambiar que expertos se activan. Esta caracteristica explica el limite practico de fidelidad de la cuantizacion: incluso una cuantizacion de 8 bits casi sin perdida solo reproduce el argmax de bf16 en torno al 80% de las veces, y el autor indica que ese 80% es el techo practico, no el 100%.

La build aplica vector quantization a 6.2 bits por peso sobre los pesos del modelo original, con kernels de expertos actualizados y una cache de buffer con limite por defecto para que las asignaciones transitorias de prefill se devuelvan al sistema operativo. El runtime incluido soporta carga dual (`mlx-lm` y `mlx_vlm`) y decodificacion especulativa mediante un sidecar MTP (`mtp-head-q6.safetensors`) que funciona con un fork de exo en la rama `mtp-stage1`. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con calidad equiparable a bf16 segun juicio ciego por pares.
- Generacion de texto largo sostenido (el autor indica escenarios de 2.500+ palabras).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con vision incluida en la build cuantizada.
- Razonamiento multi-turno en formato conversacional (sufijo `-it` del modelo base).
- Decodificacion especulativa opcional mediante cabecera MTP para acelerar la generacion.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de `mlx-lm` y `mlx_vlm`.
- No se dispone de informacion sobre tool calling, function calling ni capacidades de agente en la informacion proporcionada.

## Casos de uso

- Generacion literaria y creativa de formato largo: la build mantiene calidad indistinguible de bf16 en continuaciones literarias ciegas, lo que la hace adecuada para escritura sostenida de mas de 2.500 palabras en un Mac de 32 GB.
- Asistente conversacional local en Apple Silicon: con 17.7 GiB de memoria pico y unos 48 tok/s de decodificacion en un M4 Max, permite conversaciones interactivas multi-turno sin conexion a servicios externos.
- Analisis de imagenes con descripcion textual: al conservar la torre de vision del modelo base, puede emplearse para generar descripciones, resumenes o respuestas sobre imagenes en flujos image-text-to-text.
- Prototipado e investigacion en cuantizacion: el checkpoint incluye el runtime VQ y documenta metricas KL y de juicio ciego, lo que lo convierte en una referencia reproducible para estudiar el efecto de la vector quantization en modelos MoE.
- Despliegue en estaciones de trabajo con memoria limitada: con 18.7 GiB en disco y pico de memoria aproximadamente igual al tamano residente, encaja en equipos de 32 GB donde bf16 (48 GiB) no cabria.
- Evaluacion comparativa de builds: el autor proporciona una escalera de builds (8 bits de 25 GiB, esta de 18.7 GiB, d4 de 12.5 GiB y 9.4 GiB) con KL y resultados de juicio, util para seleccionar el tamano adecuado segun el presupuesto de memoria.
- Inferencia acelerada con decodificacion especulativa: en cargas de un solo usuario, el sidecar MTP con el fork de exo permite reducir latencia, aunque el autor advierte que con MTP activo las peticiones se sirven secuencialmente.

## Benchmarks y rendimiento

El autor no reporta perplejidad de forma deliberada, argumentando que la distribucion afilada por RL de la familia gemma-4-it invalida la loglikelihood bruta (perplejidad en wikitext de 100-700 con generacion fluida, verificado contra transformers en bf16).

| Metrica | bf16 (48 GiB) | Esta build (18.7 GiB) | d4 (12.5 GiB) | 9.4 GiB |
|---|---|---|---|---|
| Preferencia en juicio ciego (60 continuaciones) | 11 | 23 (26 empates, p=0.058) | pierde 36-20 (p=0.044) | pierde 34-12 (p=0.0016) |
| KL medio vs bf16 (millinats/token) | 0 | 537 | 1856 | no disponible |
| Acuerdo top-1 con bf16 | 100% | 77.89% | 56.56% | no disponible |
| Referencia 8 bits (25 GiB) | — | KL 441, top-1 79.95% | — | — |

| Rendimiento en M4 Max (128 GB), mlx-lm, generacion greedy de 120 tokens | Valor |
|---|---|
| Memoria pico | 17.7 GiB |
| Decodificacion | ~48 tok/s |
| Memoria pico medida externamente (carga + prefill 2048 + decode 128) | 18.8 GiB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18.7 GiB en disco y aproximadamente 18.8 GiB de pico residente medido externamente.
- Hardware objetivo: Apple Silicon con macOS y MLX; probado en un M4 Max de 128 GB.
- Cabe en maquinas de 32 GB de memoria unificada con margen para contexto.
- No esta pensado para GPU NVIDIA ni CUDA: el formato y el runtime son especificos de MLX.
- Opciones de despliegue: `mlx-lm` estandar, `mlx_vlm` para vision, la herramienta Knurlogic para calcular ajustes y verificar que el modelo cabe antes de cargarlo, y el fork de exo con rama `mtp-stage1` para decodificacion especulativa.
- Throughput medido: aproximadamente 48 tok/s de decodificacion en M4 Max con GPU en reposo.
- Aceleraciones de prefill documentadas por geometria: hasta 1.46x con el kernel de codebook de dispositivo para codebooks grandes, hasta 1.34x con la relajacion de subvectores irregulares, y aproximadamente 2% con la memo de enrutamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Calidad vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (VQ 6.2bpw) | 26B totales / ~4B activos | 18.7 GiB | no disponible | Indistinguible (p=0.058) | gemma | Hugging Face, MLX |
| Build 8 bits del mismo base | 26B totales / ~4B activos | 25 GiB | no disponible | KL 441, top-1 79.95% | gemma | Hugging Face, MLX |
| Build d4 del mismo base | 26B totales / ~4B activos | 12.5 GiB | no disponible | Peor de forma significativa (p=0.044) | gemma | Hugging Face, MLX |
| mlx-community/gemma-4-e4b-it-8bit | no disponible | ~8 GiB | no disponible | Referencia del bracket de 8 GiB segun el autor | gemma | Hugging Face, MLX |
| VQ-PLE del e4b | no disponible | 7.39 GiB | no disponible | Mas cercano a bf16 que el 8-bit, ~8% mas lento en decode | gemma | Hugging Face, MLX |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran otros idiomas.
- La licencia gemma impone condiciones de uso comercial que deben revisarse en los terminos oficiales de Google; no se detallan en la informacion disponible.
- El techo de fidelidad frente a bf16 es aproximadamente 80% de acuerdo top-1 debido al enrutamiento top-8 sobre 128 expertos; no debe esperarse una reproduccion exacta del modelo original.
- La perplejidad no es una metrica valida para esta familia segun el autor; cualquier cifra de perplejidad citada debe tratarse con cautela.
- El juicio ciego muestra un sesgo posicional del juez y bf16 ocupaba la posicion desfavorecida, por lo que no puede afirmarse que la build sea mejor que bf16, solo indistinguible.
- Con decodificacion especulativa MTP activada, exo sirve las peticiones de forma secuencial, lo que la desaconseja para cargas concurrentes o multi-agente.
- Requiere macOS y Apple Silicon; no hay soporte CUDA ni pesos en formatos GGUF en la informacion disponible.
- El modelo es una cuantizacion de terceros, no una publicacion oficial de Google, con 32 descargas y 0 likes en el momento de la consulta.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limites de contexto especificos en la documentacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/gemma-4-26b-a4b-it-VQ-6.2bpw
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Herramienta Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
- Build de referencia del bracket de 8 GiB: https://huggingface.co/mlx-community/gemma-4-e4b-it-8bit
