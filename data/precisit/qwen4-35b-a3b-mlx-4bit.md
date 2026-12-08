# precisit/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B de Qwen, preparada por Precisit para su ejecucion en Apple Silicon. El paquete incluye tanto el modelo de lenguaje como la torre de vision, lo que permite entrada de imagen y texto (pipeline image-text-to-text) sobre hardware de Apple. La cuantizacion es de tipo afina a 4 bits con group size 64, aplicada unicamente al modelo de lenguaje, mientras que la torre de vision se conserva integra en BF16 tal como la publico Qwen.

El nombre "35B" corresponde al modelo original, pero el checkpoint real contiene 56.800 millones de parametros, en su mayoria por la tabla de embeddings n-gram. La designacion "A3B" indica unos 3000 millones de parametros activos por token, aunque el autor aclara que no se midio en esta cuantizacion. El modelo base emplea una arquitectura MoE con innovaciones como DeltaNet y atencion dispersa, segun se deduce de los tensores preservados en BF16 (routers MoE, compuertas de expertos compartidos, proyecciones DeltaNet, indexador de atencion dispersa).

La relevancia actual radica en que permite ejecutar un modelo multimodal de gran tamano en un Mac con memoria unificada de 64 GB, con un pico de 33,9 GB durante inferencia con imagen, a costa de requerir una version de desarrollo de mlx-vlm (rama main) que aun no tiene soporte estable de `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con componentes DeltaNet y atencion dispersa; torre de vision multimodal |
| Parametros totales | 56.823.261.843 en el checkpoint (el nombre comercial "35B" no refleja el total real); safetensors reporta 28.964.694.675 |
| Parametros activos | Aproximadamente 3B por token (designacion "A3B" del modelo original, no medida en esta cuantizacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina 4 bits, group size 64, uniforme, solo en el modelo de lenguaje; 4,599 bits efectivos por parametro sobre los 56,8B del checkpoint |
| Idiomas soportados | no disponible (la model card no los detalla; las mediciones de perplejidad se hicieron en EN y SV) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32.668.812.792 bytes (30,4 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora mecanismos adicionales: bloques DeltaNet (con proyecciones `in_proj_a`/`in_proj_b` que se mantienen en BF16), atencion dispersa con una proyeccion de indexado, y pesos de inyeccion por bloques de hiperconexion. La cuantizacion preserva en BF16 los routers MoE, las compuertas de expertos compartidos, las normas, las conv1d y los buffers de hash n-gram (en I64), de modo que la parte sensible numericamente no se degrada. La torre de vision se mantiene integra en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. El proceso de cuantizacion, realizado con la herramienta `smt` de Precisit, se hizo en memoria acotada (0,3 GiB para un intermedio BF16 de 106 GiB), verificando la identidad byte a byte de los 1466 tensores extraidos y reconciliando las cabeceras de safetensors con el indice (113.646.523.896 bytes, 56.823.261.843 parametros). El paquete incluye la cabeza MTP (que mlx-vlm descarta al cargar) y el embedding n-gram en 128 shards. El modelo de lenguaje es byte-identico al paquete de solo texto `precisit/Qwen4-35B-A3B-Text-MLX-4bit`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo thinking configurable: la plantilla de chat entiende `enable_thinking` y `reasoning_effort`.
- Entrada de imagen (image-text-to-text) mediante la torre de vision en BF16; el procesador de imagen y video esta incluido.
- Entrada de video: el procesador esta incluido, pero el autor no probo la entrada de video.
- Generacion de codigo: HumanEval+ 0,65 y GSM8K 0,95 en las mediciones del paquete de texto.
- Capacidades multilingues: no detalladas en la model card (las pruebas de perplejidad usaron EN y SV).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y la cabeza MTP (descartada por mlx-vlm) sugieren capacidades de razonamiento extendido.

## Casos de uso

- Asistente local multimodal en Mac: ejecutar un modelo que acepta imagenes y texto directamente en un Mac con 64 GB de memoria unificada, sin depender de la nube, gracias al pico de 33,9 GB con imagen de 448x448.
- Descripcion y analisis de imagenes en flujos de accesibilidad: el modelo puede recibir una foto y generar descripciones textuales; la sonda de imagen del autor (8/8 aciertos en color, forma, conteo, numero impreso, palabra impresa y posicion) confirma que las imagenes llegan al modelo.
- Generacion de codigo en local: con HumanEval+ 0,65 y unos 74 tokens/s generados en un M5 Pro, es viable para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Resolucion de problemas matematicos: GSM8K 0,95 en las pruebas del paquete de texto lo hace adecuado para tutoria o verificacion de calculos paso a paso con el modo thinking activado.
- Prototipado de aplicaciones de vision sobre Apple Silicon: al estar empaquetado para mlx-vlm con los configs de procesador de imagen y video, sirve para validar pipelines multimodales antes de desplegar en hardware mayor.
- Investigacion y evaluacion de cuantizaciones: el paquete incluye manifiesto de empaquetado y verificaciones byte a byte, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantizacion 4-bit en un MoE multimodal.
- Procesamiento de documentos con imagen y texto: al combinar vision y contexto de lenguaje, puede extraer informacion de capturas o formularios y generar respuestas textuales, aunque el autor no midio calidad visual mas alla de la sonda sintetica.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del paquete de texto (identico byte a byte al modelo de lenguaje de este repositorio) y de la sonda de imagen, ejecutados en un Mac mini M5 Pro de 64 GB con mlx 0.32.5 y mlx-vlm en el commit `bb224121`.

| Prueba | Resultado | Condiciones |
|---|---|---|
| Perplejidad en held-out | 10,690 | EN + SV, 169 documentos |
| HumanEval+ | 0,65 | n = 20 |
| GSM8K | 0,95 | n = 20 |
| Sonda de imagen | 8/8 correctas | 8 imagenes sinteticas, greedy, thinking off |
| Throughput de generacion | ~74 tokens/s | Mac mini M5 Pro, 64 GB |
| Memoria pico | 33,9 GB | con imagen de 448x448 |

No se midio una referencia BF16 porque el modelo completo (112 GB) no cabe en la memoria de los equipos de prueba. No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 33,9 GB de pico con una imagen de 448x448; el payload pesa 30,4 GiB y requiere unos 56 GB de limite de memoria cableada en el equipo de prueba.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 64 GB (probado en M5 Pro). No aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: solo en equipos Apple con memoria unificada suficiente; no es compatible con CUDA.
- Opciones de despliegue: mlx-vlm en rama main (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`), con mlx 0.32.5. mlx-lm estandar no carga `qwen4_moe` (issue ml-explore/mlx-lm#2140 abierta). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 74 tokens/s de generacion en M5 Pro; no se dispone de datos de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 56,8B en checkpoint, ~3B activos | no disponible | MLX safetensors 4-bit | Apache 2.0 | Multimodal, solo Apple Silicon |
| Qwen4-35B-A3B-Text-MLX-4bit | identico en el modelo de lenguaje | no disponible | MLX safetensors 4-bit | Apache 2.0 | Solo texto, 0,9 GB mas pequeno |
| Qwen4-35B-A3B (BF16 original) | 56,8B | no disponible | safetensors BF16 | Apache 2.0 | 112 GB, no cabe en 64 GB |
| Alternativas no MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Requiere mlx-vlm en rama main, no una version estable; la API puede cambiar y el soporte de `qwen4_moe` no esta consolidado.
- Solo funciona en Apple Silicon (MLX); no es desplegable en GPU NVIDIA ni en entornos CUDA.
- El nombre "35B" no coincide con los 56,8B parametros reales del checkpoint, lo que puede inducir a error al planificar recursos.
- La cuantizacion 4-bit puede degradar la calidad frente al BF16 original; no se midio la referencia BF16 por falta de memoria, por lo que no hay comparacion directa.
- La sonda de imagen es una prueba de conectividad (8 imagenes sinteticas), no una evaluacion de calidad visual; no se probo la entrada de video.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni composicion del entrenamiento del modelo base.
- El tokenizer de referencia tiktoken (`trust_remote_code`) no esta incluido; se usan los archivos `tokenizer-compat/` de Qwen.
- La licencia Apache 2.0 permite uso comercial, pero los pesos son de Qwen y este repositorio solo contiene un derivado cuantizado.
- Los benchmarks de HumanEval+ y GSM8K tienen n = 20, una muestra pequena con alta varianza.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version de solo texto: https://huggingface.co/precisit/Qwen4-35B-A3B-Text-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Commit de mlx-vlm usado: `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`
- Issue de mlx-lm sobre `qwen4_moe`: ml-explore/mlx-lm#2140
- Visualizacion de asignacion de bits: https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-4bit
