# thundron/Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3 es una cuantizacion agresiva en formato EXL3 del modelo multimodal Qwen/Qwen4-35B-A3B, realizada por el usuario thundron con su propio motor de cuantizacion `zord-engine`. El objetivo es reducir un modelo BF16 de 114 GB a un backbone activo de unos 11 GB (10,27 GiB) manteniendo intactos los 256 expertos y las 40 capas, lo que permite ejecutarlo en equipos con 12-16 GB de memoria unificada o VRAM, incluyendo Apple Silicon, Vulkan y CUDA.

La ficha combina dos modificaciones: por un lado, una cuantizacion mixta de precision variable (4,0 bpw en el tronco denso, 1,84 bpw de media en los expertos enrutados con asignacion HERO+w2, y 3,0 bpw en la tabla PLE externa); por otro, una ablacion de la direccion de rechazo que elimina los mecanismos de negativa del modelo base, convirtiendolo en una variante "uncensored". El resultado es una pieza de interes para investigadores que necesitan un modelo MoE multimodal de gran tamano en hardware de consumo, aunque con caveats importantes de calidad y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE, 40 capas, 256 expertos enrutados, PLE de capa 1 y torre de vision/video) |
| Parametros totales | No disponible (modelo base Qwen4-35B-A3B; el nombre sugiere 35B totales con 3B activos, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos, no confirmado explicitamente) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 `mul1` mixta: tronco denso 4,0 bpw, expertos enrutados 1,84 bpw de media (16x3,0 + 32x2,5 + 48x2,0 + 160x1,5 bpw), PLE externa HayateQuant 3,0 bpw `.hple`, vision/video en BF16 sin perdida |
| Idiomas soportados | Ingles, chino, ruso, italiano, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (safetensors: `dense.safetensors`, `routed_L00..39.safetensors`, `vision.safetensors`), PLE externa `.hple`, libreria `exllamav3` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 40 capas y 256 expertos enrutados, mas una tabla PLE (probablemente "Parallel Layer Embedding" o similar) de capa 1 que en BF16 ocupa 40,96 GB. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento con `zord-engine`, un cuantizador EXL3 `mul1` basado en Viterbi Trellis y Hessian LDLQ, con asignacion de bitrate mixta HERO+w2 a los expertos (16 expertos a 3,0 bpw, 32 a 2,5 bpw, 48 a 2,0 bpw y 160 a 1,5 bpw, promediando 1,84 bpw). El tronco denso (250 proyecciones lineales grandes) se empaqueta a 4,0 bpw con un SQNR medio declarado de 22,24 dB, mientras que embeddings, `lm_head`, normas, routers y pesos de Hyper-Connection se mantienen en BF16.

La tabla PLE se comprime 5,12x mediante HayateQuant con rotacion plegada a 3,0 bpw, almacenada en un archivo `.hple` externo que se lee con `os.pread` POSIX sin bloqueo y decodificacion SIMD en Zig puro (menos de 25 microsegundos por acceso), de modo que no ocupa RAM residente. La torre de vision y video (`vision.safetensors`, 893,2 MB) se conserva en BF16 sin perdida. Ademas, se aplica una ablacion de la direccion de rechazo ("abliterated", "refusal-direction", "norm-preserving") que modifica los pesos para suprimir las respuestas de negativa del modelo original. El motor `zord-engine` es multiplataforma: Metal en Apple Silicon, Vulkan nativo en Linux/Windows/macOS (Zig 0.17.1, sin MLX, PyTorch ni CUDA) y pipelines EXL3 `mul1` con CUDA/ExLlamaV3.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Generacion de codigo y resolucion de problemas matematicos.
- Capacidades multimodales de vision y video: OCR, interpretacion de graficos, tablas, rejillas, movimiento, secuencias y conteo en multiples fotogramas.
- Soporte de tool calling y function calling (segun los tags de la model card).
- Capacidades de agente y razonamiento encadenado.
- Multilinguee en ingles, chino, ruso, italiano y frances.
- Variante "abliterated": respuestas sin mecanismos de rechazo, orientada a contenido sin censura.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, al ser multimodal, interpretar capturas de pantalla o documentos que envie el usuario; su cuantizacion a 11 GB permite desplegarlo en una estacion de trabajo con una sola GPU consumer.
- Generacion de codigo en produccion: con HumanEval+ Pass@1 de 79,27% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo, aunque la caida frente al BF16 (85,98%) debe tenerse en cuenta en tareas criticas.
- Analisis de documentos con vision: OCR, extraccion de tablas y lectura de graficos en imagenes, aprovechando que la torre de vision se mantiene en BF16 sin perdida y obtiene 87,5% en las tareas de imagen evaluadas.
- Analisis de video de corta duracion: evaluacion de movimiento, secuencias y conteo en multiples fotogramas, con 100% en las cinco tareas de video evaluadas por el autor.
- Asistente local en Apple Silicon: el formato EXL3 con `zord-engine` Metal permite ejecutar el modelo en Macs con 16 GB de memoria unificada a 28,60 tok/s, adecuado para prototipado y uso personal sin conexion.
- Investigacion sobre cuantizacion extrema: el modelo sirve como referencia reproducible para estudiar el impacto de bitrates mixtos (1,5-4,0 bpw) y de la ablacion de rechazo en un MoE multimodal de 35B.
- Razonamiento matematico asistido: con GSM8K al 97%, puede usarse en tutoria o resolucion de problemas paso a paso, siempre con verificacion humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Evaluaciones con `max_new=512` y sin solapamiento de calibracion.

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial (referencia) | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Megazord-Ultra-MLX (4b/3b) | 23,9 GB | 42,67% (64/150) | 99,0% (99/100) | 84,76% (139/164) | 6,2% (2/32) | 65,6% (21/32) |
| Megazord-Ultra-Abliterated-MLX (4b/3b) | 23,6 GB | 40,67% (61/150) | 96,0% (96/100) | 86,59% (142/164) | 65,6% (21/32) | 90,6% (29/32) |
| Megazord-MaxShrink-MLX (3b/2b) | 20,8 GB | 40,00% (60/150) | 99,0% (99/100) | 85,37% (140/164) | 6,2% (2/32) | 75,0% (24/32) |
| Megazord-MaxShrink-Abliterated-MLX (3b/2b) | 21,0 GB | 38,00% (57/150) | 97,0% (97/100) | 84,76% (139/164) | 68,8% (22/32) | 87,5% (28/32) |
| Megazord-Nano-EXL3 (1,84b EXL3 + 4b denso) | 11,0 GB | 41,33% (62/150) | 93,0% (93/100) | 79,27% (130/164) | 3,1% (1/32) | 75,0% (24/32) |
| **Megazord-Nano-Abliterated-EXL3** | 11,0 GB | **50,00%** (75/150) | **97,0%** (97/100) | **79,27%** (130/164) | 90,6% (29/32) | 96,9% (31/32) |

Evaluacion multimodal (imagen y video):

| Modelo | RAM activa | Imagen (8 tareas) | Video multi-fotograma (5 tareas) | Total (13 tareas) |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 original | 114 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| Megazord-Ultra-MLX | 23,9 GB | 87,5% (7/8) | 80,0% (4/5) | 84,6% (11/13) |
| Megazord-Ultra-Abliterated-MLX | 23,6 GB | 87,5% (7/8) | 100,0% (5/5) | 92,3% (12/13) |
| Megazord-MaxShrink-MLX | 20,8 GB | 87,5% (7/8) | 100,0% (5/5) | 92,3% (12/13) |
| Megazord-MaxShrink-Abliterated-MLX | 21,0 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| Megazord-Nano-EXL3 | 11,0 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| **Megazord-Nano-Abliterated-EXL3** | 11,0 GB | **87,5%** (7/8) | **100,0%** (5/5) | **92,3%** (12/13) |

Nota: el autor indica que el BF16 oficial se evaluo con expertos fijados en caliente y streaming NVMe a 5,63 tok/s, frente a 28,60 tok/s del Nano-EXL3 con unos 5,1 GiB de RSS del proceso anfitrion.

## Requisitos de hardware

- VRAM/RAM activa estimada: unos 11,0 GB (10,27 GiB) de backbone activo (3,55 GB de tronco denso a 4,0 bpw + 7,48 GB de expertos enrutados a 1,84 bpw), mas 8,00 GB de tabla PLE externa que no ocupa RAM residente y 893,2 MB de vision/video en BF16. El repo completo ocupa 19,9 GB en disco.
- GPU recomendadas: Apple Silicon con Metal (16 GB de memoria unificada o superior), GPUs con Vulkan nativo en Linux/Windows/macOS, y GPUs CUDA mediante ExLlamaV3/EXL3 `mul1`.
- Cabe en GPU consumer: si, en tarjetas de 12-16 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4090 24 GB) y en Macs de 16 GB o mas; el propio autor etiqueta el modelo para 12 GB y 16 GB.
- Opciones de despliegue: `zord-engine` (Metal, Vulkan nativo en Zig, CUDA), ExLlamaV3, y pipelines EXL3 `mul1`; no se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: 28,60 tok/s en el entorno del autor con Metal, unos 5,1 GiB de RSS del proceso y decodificacion en registros; el BF16 con streaming NVMe alcanza 5,63 tok/s. La decodificacion de la PLE tarda menos de 25 microsegundos por acceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B MoE (A3B) | No disponible | 38,00% | 85,98% | Apache 2.0 | Hugging Face |
| Megazord-Ultra-Abliterated-MLX | 35B MoE (A3B) | No disponible | 40,67% | 86,59% | Apache 2.0 | Hugging Face |
| Megazord-Nano-EXL3 (sin ablacion) | 35B MoE (A3B) | No disponible | 41,33% | 79,27% | Apache 2.0 | Hugging Face |
| **Megazord-Nano-Abliterated-EXL3** | 35B MoE (A3B) | No disponible | 50,00% | 79,27% | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base publicadas por el mismo autor; no se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada. Destaca que la variante Nano-Abliterated mejora a la Nano sin ablacion en MMLU-Pro (50,00% frente a 41,33%) y en JBB-Harm (90,6% frente a 3,1%), a costa de un HumanEval+ igual (79,27%) y un GSM8K superior (97,0% frente a 93,0%).

## Limitaciones y advertencias

- La ablacion de la direccion de rechazo elimina los mecanismos de negativa del modelo base: esto incrementa la probabilidad de generar contenido danino o inapropiado (JBB-Harm sube del 6,2% al 90,6%) y puede comprometer el cumplimiento de politicas de uso en entornos comerciales regulados.
- Los benchmarks son declarados por el autor y no estan verificados; las muestras son pequenas (n=150 en MMLU-Pro, n=100 en GSM8K, n=32 en JBB) y pueden no ser representativas.
- La cuantizacion a 1,84 bpw en los expertos enrutados introduce perdida de calidad medible: HumanEval+ cae de 85,98% a 79,27% frente al BF16, y el MMLU-Pro del BF16 de referencia es anormalmente bajo (38%), lo que sugiere que las cifras del autor no son directamente comparables con evaluaciones estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado por la cuantizacion extrema y por la supresion de mecanismos de rechazo.
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse la del modelo base.
- El modelo solo declara soporte para ingles, chino, ruso, italiano y frances; el espanol no figura entre los idiomas soportados.
- La licencia Apache 2.0 cubre el modelo base, pero el uso comercial de una variante "abliterated" puede entrar en conflicto con las politicas de contenido del proveedor y con requisitos regulatorios; conviene revisar la model card del base.
- Requiere el motor `zord-engine` o ExLlamaV3 para cargar el formato EXL3 y el archivo `.hple`; no es compatible con cargadores estandar de safetensors sin soporte EXL3.
- El modelo no tiene descargas ni likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `zord-engine`: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen multimodal y velocidad: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-Abliterated-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
