# precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-3.66bpw es una cuantizacion mixta de precision en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit. Se trata de una build orientada a Apple Silicon que combina una asignacion de bits guiada por sensibilidad (metodo SegKGB) con la torre de vision intacta en BF16, pesos de la cabeza MTP y una tabla de embeddings n-gram PLE de 20,5B parametros cuantizada de forma uniforme a 2 bits con streaming opcional desde SSD NVMe.

El checkpoint completo contiene 56.823.261.843 parametros (el nombre "35B" es heredado del modelo upstream), con un peso efectivo de 3,663 bits por parametro y un payload de 26.015.453.016 bytes (24,23 GiB) repartidos en 5 shards. El modelo base es un MoE multimodal con arquitectura Qwen4 (etiqueta `qwen4_moe`), capaz de procesar imagen y texto, y esta pensado para ejecutarse en Macs de 32 GB de RAM unificada.

Su relevancia radica en que demuestra que una cuantizacion mixta bien disenada reduce la divergencia KL respecto al modelo en BF16 a la mitad que una cuantizacion uniforme de 4 bits, manteniendo un tamano de disco 6,2 GiB menor y sin degradar la torre de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (tag `qwen4_moe`), con attention lineal DeltaNet, atencion dispersa con indexador, bloques hyper_connection y torre de vision |
| Parametros totales | 56.823.261.843 (checkpoint completo, incluyendo tabla n-gram de 20,48B y torre de vision de 0,45B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Mixta afina con asignacion por sensibilidad SegKGB: `2@128` (1 unidad), `2@32` (128), `3@128` (38), `3@64` (10), `4@128` (35), `4@64` (17), `5@64` (102), `6@64` (178), `8@32` (54), `8@64` (61); tabla PLE n-gram uniforme `2@32`; torre de vision en BF16 sin cuantizar |
| Idiomas soportados | No disponible (el modelo card menciona evaluacion en ingles y sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (5 shards, 26.015.453.016 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con innovaciones arquitectonicas especificas: atencion lineal DeltaNet (`linear_attn`), atencion dispersa con indexador dedicado, bloques `hyper_connection` de 4 flujos, expertos compartidos (`shared_expert`) y una cabeza MTP (multi-token prediction). El checkpoint incluye ademas una tabla de embeddings n-gram PLE de 20,48B parametros repartida en 128 shards, y una torre de vision de 446,6M parametros en 333 tensores.

La cuantizacion de esta build se realizo mediante SegKGB, un metodo de asignacion de bits en precision mixta guiado por sensibilidad KL-Fisher de segundo orden medida en BF16 completo sobre los 624 tensores cuantizables del modelo de lenguaje. El analisis revelo un rango de sensibilidad de ~1.000x por byte: el 4,1% de la columna vertebral computacional siempre activa (hyper_connection, self_attn, shared_expert, lm_head, linear_attn) concentra entre el 79% y el 85% del error de cuantizacion uniforme a 4 bits, mientras que la tabla n-gram de 20,48B parametros (36,9% de los pesos) es ~1.000x menos sensible por byte. La asignacion resultante protege la columna vertebral con 5-8 bits y reduce la tabla n-gram a 2 bits. Se mantienen sin cuantizar los routers MoE, las puertas de expertos compartidos, los pesos de inyeccion de bloques hyper_connection, `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atencion dispersa, las normas, las conv1d y los buffers hash n-gram en I64.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con torre de vision intacta en BF16 y procesador de imagen/video incluido.
- Generacion de codigo, con rendimiento medido de 90,85% en HumanEval+ (n=164, p=0,049).
- Razonamiento matematico, con evaluacion en GSM8K (n=200) mencionada en el model card.
- Modo de razonamiento configurable mediante las plantillas Jinja de Qwen, con soporte de `enable_thinking` y `reasoning_effort`.
- Cabeza MTP (multi-token prediction) incluida en los pesos, aunque `mlx-vlm` la descarta al cargar.
- Streaming bit-exacto de la tabla n-gram PLE desde SSD NVMe mediante `ple-store.json`.

## Casos de uso

- Inferencia local en Mac de 32 GB: el modelo se carga residente con ~23,78 GiB de RAM y deja ~8 GiB de margen, lo que permite ejecutar un modelo MoE multimodal de 56,8B parametros en hardware de consumo Apple Silicon sin GPU dedicada.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 sin cuantizar y el pipeline image-text-to-text permiten describir, extraer informacion o responder preguntas sobre capturas, diagramas y fotografias desde linea de comandos con `mlx_vlm.generate`.
- Contexto ultralargo en memoria limitada: el toggle de streaming SSD-PLE reduce la RAM de carga de 23,78 GiB a 16,64 GiB (18,24 GiB a 1,6k de contexto), habilitando conversaciones o analisis de documentos extensos en Macs de 32 GB.
- Generacion de codigo asistida: con 90,85% en HumanEval+ y perplejidad de codigo de 3,062 (frente a 3,836 en 4 bits uniforme), es adecuado para autocompletado y generacion de funciones en entornos de desarrollo locales.
- Razonamiento matematico y analisis paso a paso: el soporte de `reasoning_effort` permite ajustar el presupuesto de razonamiento segun la tarea, desde respuestas rapidas hasta cadenas de razonamiento extendidas.
- Evaluacion comparativa de cuantizaciones: al estar verificada la equivalencia byte a byte de los 2.415 tensores del modelo de lenguaje con la build solo-texto, sirve como referencia reproducible para medir el impacto de distintas estrategias de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Full-BF16 (105 GiB) | 4-bit uniforme (`4@64`, 29,6 GiB) | Este modelo | Delta vs 4-bit uniforme |
|---|---:|---:|---:|---:|
| KL verdadera `KL(p_BF16 \|\| q)` (32.768 tokens held-out) | 0,00000 | 0,39077 | 0,18562 | -52,5% (2,11x menor, p=0,0001, 60/64 victorias) |
| Concordancia top-1 con BF16 | 100,00% | 77,96% | 84,40% | +6,44 pp |
| Perplejidad chat held-out (169 docs, 217k tokens, EN+SV) | — | 10,6896 (8,25 EN / 12,05 SV) | 9,7420 (7,57 EN / 10,95 SV) | -0,9476 |
| Perplejidad codigo held-out (8,2k tokens) | 2,968 | 3,836 | 3,062 | -0,774 |
| GSM8K (n=200) | — | — | dato truncado en la informacion disponible | — |
| HumanEval+ (n=164) | — | — | 90,85% (p=0,049) | — |

Mediciones realizadas en Mac mini M5 Pro (64 GB, macOS 27, limite cableado 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificacion greedy con `reasoning_effort=low` y `max_tokens=2048`.

## Requisitos de hardware

- RAM unificada: ~23,78 GiB en modo residente (por defecto); ~16,64 GiB de carga y ~18,24 GiB a 1,6k de contexto con streaming SSD-PLE activado.
- Disco: 26.015.453.016 bytes (24,23 GiB) en 5 shards safetensors.
- Hardware objetivo: Apple Silicon; probado en Mac mini M5 Pro de 64 GB con limite cableado de 56 GB.
- Cabe en Macs de 32 GB de RAM unificada con ~8 GiB de margen en modo residente.
- Despliegue: libreria `mlx` y `mlx-vlm` con soporte `qwen4_moe` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`, `mlx 0.32.5`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- En macOS, el modo SSD-PLE con 128 shards requiere `ulimit -n 4096` (384 handles mmap superan el limite por defecto de 256).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-3.66bpw (este) | 56,8B totales / 3B activos | No disponible | KL 0,18562 vs BF16; 90,85% HumanEval+ | Apache 2.0 | MLX safetensors, 24,23 GiB |
| Qwen4-35B-A3B (base, BF16) | 56,8B totales / 3B activos | No disponible | Referencia BF16 (KL 0,00000) | Apache 2.0 | BF16, ~105 GiB |
| Cuantizacion uniforme 4-bit (`4@64`) del mismo base | 56,8B totales / 3B activos | No disponible | KL 0,39077 vs BF16; PPL chat 10,6896 | Apache 2.0 | 29,6 GiB texto |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,663 bits por parametro introduce perdida de calidad medible: la concordancia top-1 con BF16 es del 84,40%, no del 100%.
- La tabla n-gram PLE esta cuantizada uniformemente a 2 bits; aunque el streaming SSD-PLE es bit-exacto respecto a la carga residente, la tabla en si ya esta cuantizada.
- El model card no documenta sesgos conocidos ni tasas de alucinacion; el riesgo de alucinacion es el inherente al modelo base Qwen4-35B-A3B.
- Los idiomas soportados no estan documentados; las evaluaciones de perplejidad solo cubren ingles y sueco.
- La longitud de contexto no se especifica en la informacion disponible.
- Requiere `mlx-vlm` en un commit concreto con soporte `qwen4_moe`; versiones anteriores no cargaran el modelo.
- La cabeza MTP incluida en los pesos es descartada por `mlx-vlm` al cargar, por lo que no aporta aceleracion en ese runtime.
- El modo SSD-PLE depende de mmap sobre 128 shards y de un limite de descriptores elevado en macOS; sin `ulimit -n 4096` la carga puede fallar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben verificarse contra los terminos del repositorio upstream Qwen/Qwen4-35B-A3B.
- El recuento de parametros del repositorio figura como no verificado por Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Visualizacion de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
