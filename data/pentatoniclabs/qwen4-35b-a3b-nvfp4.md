# PentatonicLabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por PentatonicLabs. El objetivo es servir el modelo completo —incluida la torre de vision— en una unica NVIDIA DGX Spark (GB10), reduciendo el peso de unos 114 GB en BF16 a unos 33 GB. Es una cuantizacion solo de pesos, sin datos de calibracion, generada con nvidia-modelopt 0.48 sobre la revision `849378c8` del checkpoint original.

El modelo base es un MoE con 35B parametros totales y 3B activos, con capacidades de imagen-texto a texto (pipeline `image-text-to-text`), atencion Gated DeltaNet y cabezas de draft MTP. La cuantizacion emplea el layout `MIXED_PRECISION` FP4-Local de NVIDIA: expertos enrutados en NVFP4 (bloques de 16), lineales de atencion, Gated DeltaNet y expertos compartidos en MXFP8 (bloques de 32), y router, normas, embeddings, cabecera de salida y torre de vision intactos en BF16.

Su relevancia practica radica en que demuestra que un MoE multimodal de 35B puede ejecutarse con decodificacion especulativa y contextos de 131.072 tokens en hardware de escritorio de gama alta, con un pico de 30,6 GiB de memoria de GPU y un rendimiento agregado de hasta 510 tokens/s con 16 conversaciones simultaneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion Gated DeltaNet y cabezas de draft MTP (base: Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo base; no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | 131.072 tokens por defecto en la receta; probado hasta 340.000 con advertencias |
| Tipos de cuantizacion | NVFP4 (bloques de 16), MXFP8 (bloques de 32), BF16 sin cambios en vision, router, normas, embeddings y output head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout NVIDIA Model Optimizer MIXED_PRECISION FP4-Local) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas MoE con expertos enrutados y expertos compartidos, atencion Gated DeltaNet y una torre de vision para entrada image-text-to-text. Incluye cabezas de draft MTP (multi-token prediction) que habilitan decodificacion especulativa. La cuantizacion se aplico con nvidia-modelopt 0.48 en modo weight-only con escalado por maximo de bloque, sin datos de calibracion, lo que permite reconstruir los pesos publicados a partir del checkpoint BF16 publico con el script de exportacion incluido.

La asignacion de precision es selectiva: los expertos enrutados y la n-gram embedding usan NVFP4 con bloques de 16; las lineales de atencion, Gated DeltaNet y expertos compartidos usan MXFP8 con bloques de 32; la torre de vision (333 tensores), el router, las normas, los token embeddings y la output head permanecen en BF16 byte a byte como los publico Qwen. Los expertos de la cabeza de draft (MTP) tambien van en NVFP4. El repo incluye `SHA256SUMS` con el hash de cada fichero.

## Capacidades

- Generacion de texto, conversacion multi-turno y razonamiento en modo chat.
- Lectura de imagenes y documentos (pipeline image-text-to-text, torre de vision BF16 intacta).
- Tool calling y function calling, segun las capacidades del modelo base.
- Salida estructurada (structured output).
- Razonamiento multi-paso y uso como agente, heredado del modelo base.
- Decodificacion especulativa con cabezas MTP, que acelera la generacion sin alterar la salida (identica a la no-drafting en 64 de 64 muestras con semilla, y en 29 de 29 imagenes en el conjunto amplio).
- Capacidades multilingues: no disponible (los idiomas del modelo base no se detallan en la informacion proporcionada).

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de ventana y hasta 22 conversaciones simultaneas en una sola DGX Spark, el modelo puede mantener hilos largos con historial extenso y documentos adjuntos sin degradar el rendimiento por debajo de unos 34 tokens/s por conversacion en contextos de 29.000 tokens.
- Lectura de documentos e imagenes en local: la torre de vision en BF16 permite extraer informacion de paginas escaneadas, facturas o capturas de pantalla en hardware propio, sin enviar datos a una API externa.
- Generacion de codigo en produccion: con tool calling y salida estructurada, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o resumen de cambios; la decodificacion especulativa da 94 tokens/s con un solo prompt de codigo y 510 tokens/s agregados con 16 conversaciones.
- Agentes multi-paso con herramientas: el modo de razonamiento y el soporte de function calling permiten orquestar agentes que consultan APIs y leen imagenes dentro del mismo flujo, con la ventana de 131.072 tokens para acumular contexto de varias herramientas.
- Procesamiento por lotes de tareas de oficina: los resultados de SeesaBench (65,0/100 con esfuerzo bajo, 10.º puesto del tablero) indican un nivel cercano al endpoint en la nube del modelo base (65,5), lo que lo hace viable para automatizar tareas administrativas con imagenes de pagina.
- Despliegue en entornos con requisitos de soberania de datos: al servirse en una unica DGX Spark con licencia Apache-2.0, es adecuado para organizaciones que no pueden enviar datos a servicios en la nube.
- Evaluacion e investigacion de cuantizacion: el script de exportacion y `SHA256SUMS` permiten reproducir y auditar la cuantizacion desde el BF16 publico, util para estudiar el impacto de NVFP4/MXFP8 en un MoE multimodal.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA DGX Spark (GB10), KV en bf16, drafting activado, vision activada, greedy, 256 tokens por peticion, mediana de 3 rondas con ventana de 65.536 tokens:

| Conversaciones simultaneas | 1 | 4 | 8 | 16 |
|---|---|---|---|---|
| Prompts de codigo (tokens/s agregados) | 94 | 195 | 331 | 510 |
| Prompts de prosa (tokens/s agregados) | 79 | 167 | 285 | 438 |

Lectura de prompt (una peticion a la vez): 4.250 tokens/s a 2k, 4.210 a 8k, 4.090 a 32k. Primer token en prompt corto de chat: 0,04 s. Memoria del proceso GPU: 26,0 GiB en reposo, 30,6 GiB de pico durante la prueba de velocidad.

Capacidad: 22 conversaciones a 131.072 tokens cada una (3,44 GiB por conversacion) o 11 a 262.144 tokens (6,62 GiB).

Calidad en SeesaBench (suite `1ae90b84dbb8`, 64 tareas x 3 repeticiones, temperatura 0, ventana de 340.000 tokens y 8 conversaciones):

| Configuracion | Puntuacion /100 | Puesto en el tablero | Con limite de 600 s |
|---|---|---|---|
| Esta receta, esfuerzo de razonamiento bajo | 65,0 | 10.º | 61,5, 13.º |
| Esta receta, esfuerzo por defecto | 61,0 | 14.º | 57,3, 15.º |
| Qwen4-35B-A3B, API en la nube (entrada del tablero) | 65,5 | 9.º | no disponible |

La diferencia con la entrada en la nube tiene un rango pareado del 95% de -12,2 a +10,6 puntos con esfuerzo bajo y de -13,9 a +4,5 con esfuerzo por defecto; las estimaciones puntuales quedan por debajo pero no difieren claramente.

Observaciones de rendimiento del autor: la decodificacion no esta limitada por los expertos enrutados (reducir de 8 a 6 expertos por token solo dio un 7% a 8 conversaciones y un 6% a 1; con 4 no mejoro respecto a 6); la longitud de contexto cuesta aproximadamente un tercio de la velocidad (a 8 conversaciones, la decodificacion por conversacion cae de 49 tokens/s con prompt de 59 tokens a 34 con uno de 29.000); un KV cache de 8 bits da mas capacidad (35 conversaciones a 131.072 y 19 a 262.144) pero decodifica un 9% mas lento a 29.000 tokens de contexto.

## Requisitos de hardware

- VRAM estimada: unos 33 GB de pesos en disco; en ejecucion, 26,0 GiB en reposo y 30,6 GiB de pico en la DGX Spark (GB10) con la receta.
- GPU recomendada: NVIDIA DGX Spark (GB10), unico hardware probado. No se ha probado en otras GPU.
- Cabe en consumer GPU: no disponible; el formato NVFP4 requiere soporte de hardware FP4, por lo que no se espera compatible con RTX 4090 ni GPUs sin aceleracion FP4 (no confirmado en la informacion proporcionada).
- Opciones de despliegue: motor TensorFold con la receta de Pentatonic Labs (un script de setup y uno de serve). Carga en Transformers, vLLM o SGLang no probada. Los escalados de bloque NVFP4 se almacenan sin comprimir (no en formato CSF).
- Latencia y throughput: primer token 0,04 s en prompt corto; lectura de prompt 4.090-4.250 tokens/s; decodificacion de 79-94 tokens/s con 1 conversacion hasta 438-510 tokens/s agregados con 16.
- Capacidad de contexto: 22 conversaciones a 131.072 tokens o 11 a 262.144 en una sola maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 35B totales / 3B activos | 131.072 (hasta 340.000 con advertencias) | SeesaBench 65,0 (esfuerzo bajo), 10.º del tablero | Apache-2.0 | Hugging Face, motor TensorFold |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | SeesaBench 65,5 via API en la nube, 9.º del tablero | Apache-2.0 | Hugging Face, ~114 GB |
| Qwen3.8-Flash-Next-FP4-Local (NVIDIA) | no disponible | no disponible | no disponible | no disponible | Referencia de layout FP4-Local citada por el autor |

No se dispone de mas datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos de 4 bits no son el modelo BF16: las salidas difieren y los errores pueden diferir.
- Aplican las limitaciones del modelo base, incluida la generacion de afirmaciones erroneas o inventadas.
- Solo probado con TensorFold en GB10; la carga en Transformers, vLLM o SGLang no ha sido testeada.
- Los escalados de bloque NVFP4 se almacenan en plano, no en la forma comprimida CSF.
- Con el servidor de la receta, todas las imagenes de una peticion comparten 4.096 tokens de imagen; el video no esta soportado.
- La ventana por defecto es de 131.072 tokens. A 340.000 tokens con 8 conversaciones y drafting activado, un prompt de unos 300.000 tokens que llega mientras otras conversaciones generan provoco un fallo del servidor en 3 de 5 ejecuciones; se recomienda bajar `PARALLEL` o usar `DRAFTS=0` si se sube la ventana.
- La puntuacion en SeesaBench se midio con ventana de 340.000 tokens, distinta de la ventana por defecto de la receta (131.072).
- El tablero de SeesaBench no registra el proveedor ni la precision de la entrada en la nube, por lo que la comparacion con ella es incierta.
- Idiomas soportados no disponibles en la informacion proporcionada; conviene consultar la model card del modelo base.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PentatonicLabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de despliegue (Pentatonic Labs): https://github.com/Pentatonic-Labs/qwen4-35b-a3b-recipe
- Resultados completos: https://github.com/Pentatonic-Labs/qwen4-35b-a3b-recipe/blob/main/RESULTS.md
- SeesaBench: https://bench.seesa.ai
