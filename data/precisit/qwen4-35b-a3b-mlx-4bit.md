# precisit/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por Precisit para su ejecucion en Apple Silicon. El modelo base lo desarrolla el equipo Qwen (Alibaba) y combina una arquitectura MoE (mixture of experts) con un modulo de vision, lo que permite entrada de imagen y texto. Esta version conserva la torre de vision completa en BF16 sin cuantizar, mientras que el modelo de lenguaje se cuantiza de forma afin con 4 bits y grupo de 64.

El checkpoint empaquetado contiene 56.800 millones de parametros, de los cuales unos 3.000 millones estan activos por token (la nomenclatura "A3B" del modelo original), aunque esa cifra no se ha medido en esta ficha. El nombre "35B" corresponde al nombre comercial del modelo original y no al numero real de parametros del checkpoint, cuya diferencia principal es una tabla de embeddings n-gram. La relevancia actual radica en que permite ejecutar un modelo multimodal MoE de gran tamano en un Mac con memoria unificada, algo inviable con el BF16 original de 112 GB.

El paquete esta pensado para mlx-vlm y requiere una version de desarrollo de esa libreria con soporte para `qwen4_moe`; mlx-lm estandar todavia no carga este tipo de modelo. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de vision; transformer con DeltaNet, atencion dispersa, hiper-conexiones y cabeza MTP |
| Parametros totales | 56.823.261.843 en el checkpoint (28.964.694.675 segun safetensors del repo) |
| Parametros activos | aproximadamente 3B por token (cifra del nombre del modelo base, no medida) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, grupo de 64, uniforme, solo en el modelo de lenguaje; torre de vision en BF16 |
| Idiomas soportados | no disponible (la medicion de perplejidad menciona ingles y sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32.668.812.792 bytes (30,4 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mecanismos adicionales: bloques DeltaNet, atencion dispersa con proyeccion de indexado, hiper-conexiones con pesos de inyeccion por bloque y una cabeza MTP (multi-token prediction). La tabla de embeddings n-gram es la que explica la mayor parte de la diferencia entre los 35B del nombre y los 56,8B reales del checkpoint. Esta version cuantizada mantiene sin cuantizar los routers MoE, las compuertas de expertos compartidos, los pesos de hiper-conexion, las proyecciones `in_proj_a`/`in_proj_b` de DeltaNet, la proyeccion del indexador de atencion dispersa, las normas, las convoluciones 1d y los buffers de hash n-gram en I64. La torre de vision se conserva integra en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card solo describe el proceso de cuantizacion. El proceso de conversion se realizo con la herramienta `smt` de Precisit en memoria acotada (0,3 GiB de huella para un intermedio BF16 de 106 GiB), con verificacion byte a byte de los 1.466 tensores extraidos y de cada modulo cuantizado (664 modulos instanciados). El resultado efectivo es de 4,599 bits por parametro sobre el total del checkpoint.

## Capacidades

- Generacion de texto y razonamiento en multiples turnos.
- Entrada de imagen y texto (pipeline image-text-to-text) con la torre de vision completa en BF16.
- Procesamiento de video: la configuracion del procesador de video esta incluida, aunque no se ha probado la entrada de video.
- Modo de pensamiento controlable mediante la plantilla de chat, que entiende `enable_thinking` y `reasoning_effort`.
- Generacion de codigo: HumanEval+ 0,65 y GSM8K 0,95 en las mediciones del paquete de texto hermano.
- Cabeza MTP incluida en los pesos, aunque mlx-vlm la descarta al cargar.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las mediciones solo cubren ingles y sueco.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagenes y texto y cabe en un Mac con 64 GB de memoria unificada (pico de 33,9 GB con una imagen de 448x448), lo que permite desplegar un asistente de vision sin GPU dedicada.
- Descripcion y analisis de imagenes en flujos de trabajo de escritorio: con la torre de vision en BF16, se puede usar para etiquetar, describir o extraer informacion de capturas y fotografias en aplicaciones nativas de macOS.
- Generacion de codigo en local: los resultados de HumanEval+ (0,65) y GSM8K (0,95) del paquete de texto permiten usarlo como asistente de programacion offline en entornos Apple Silicon.
- Procesamiento por lotes de documentos con imagen: el modelo puede recibir paginas escaneadas o capturas y generar texto estructurado, aprovechando el contexto del modelo de lenguaje.
- Investigacion y evaluacion de modelos MoE multimodales: al ser una cuantizacion reproducible con verificacion byte a byte, sirve para estudiar el impacto de la cuantizacion 4-bit en un MoE con torre de vision intacta.
- Prototipado de aplicaciones de vision conversacional: la plantilla de chat con `enable_thinking` y `reasoning_effort` permite alternar entre respuestas directas y razonamiento extendido segun la tarea.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Perplejidad en held-out | 10,690 | Ingles y sueco, 169 documentos |
| HumanEval+ | 0,65 | n = 20 |
| GSM8K | 0,95 | n = 20 |
| Generacion de texto | aproximadamente 74 tokens/s | Mac mini M5 Pro, 64 GB |
| Sonda de imagen | 8/8 correctas | 8 imagenes sinteticas, greedy, thinking off |
| Memoria pico | 33,9 GB | Imagen de 448x448 |

No se midio una referencia BF16 porque el modelo de 112 GB no cabe en la memoria de los equipos de prueba. Las cifras de texto corresponden al paquete hermano de solo texto, que es identico tensor a tensor.

## Requisitos de hardware

- Memoria: 33,9 GB de pico con una imagen de 448x448; el limite de memoria cableada del equipo de prueba era de 56 GB.
- Equipo recomendado: Mac con Apple Silicon y al menos 64 GB de memoria unificada (probado en Mac mini M5 Pro, 64 GB, macOS 27).
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el paquete es exclusivo de MLX para Apple Silicon.
- Despliegue: mlx-vlm en version main (probado en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) con mlx 0.32.5; mlx-lm estandar no carga `qwen4_moe`.
- Throughput: aproximadamente 74 tokens/s en generacion de texto en el hardware de prueba.
- Tamano en disco: 32,7 GB en el repositorio, 30,4 GiB de payload en 7 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | BF16, 112 GB, requiere hardware de gran memoria |
| precisit/Qwen4-35B-A3B-Text-MLX-4bit | identico en texto | no disponible | Apache 2.0 | MLX, solo texto, 0,9 GB mas pequeno |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere mlx-vlm en version de desarrollo; una version estable puede no cargar el modelo.
- Exclusivo de Apple Silicon; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales.
- La entrada de video no se ha probado, aunque la configuracion del procesador esta incluida.
- La sonda de imagen de 8/8 solo demuestra que las imagenes llegan al modelo, no mide calidad visual.
- No se midio la referencia BF16, por lo que no se cuantifica la perdida de calidad por la cuantizacion 4-bit.
- La cifra de 3B parametros activos no se ha medido en esta version.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El modelo base es de Alibaba (Qwen); la licencia Apache 2.0 permite uso comercial, pero los pesos son de Qwen y este repositorio solo contiene un derivado cuantizado.
- El tokenizer de referencia tiktoken con `trust_remote_code` no esta incluido; se usan los ficheros `tokenizer-compat/` de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete de solo texto: https://huggingface.co/precisit/Qwen4-35B-A3B-Text-MLX-4bit
- mlx-vlm (commit probado): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Issue de mlx-lm sobre `qwen4_moe`: https://github.com/ml-explore/mlx-lm/issues/2140
