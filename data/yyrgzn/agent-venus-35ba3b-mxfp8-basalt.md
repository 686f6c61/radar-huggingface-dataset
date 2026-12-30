# yyrgzn/Agent-Venus-35BA3B-MXFP8-Basalt

## Resumen

Agent-Venus-35BA3B-MXFP8-Basalt es un paquete cuantizado del modelo inclusionAI/Agent-Venus-35BA3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, desarrollado por el Venus Team de Ant Group sobre la arquitectura Qwen4-35B-A3B. Es un modelo multimodal de tipo image-text-to-text orientado a tareas de agente, razonamiento y atencion a contexto largo. El paquete lo publica el usuario yyrgzn y esta pensado para GPUs NVIDIA Ada Lovelace (RTX 40-series, `sm_89`).

La ficha del autor indica que se trata de una conversion directa del checkpoint BF16 original sin cambios adicionales de pesos antes de la cuantizacion, empaquetada en un unico archivo `.basalt` de 75,38 GiB que incluye pesos, tokenizer, protocolo de chat, torre de vision, drafter MTP propio con vocabulario de draft y un drafter de bloque DFlash 2.

Su relevancia radica en que ofrece un modelo MoE de 35B con ventana nativa de 1.048.576 tokens, vision y video, decodificacion especulativa y API compatible con OpenAI y Anthropic, todo en un formato de ejecucion optimizado para tarjetas RTX 40-series. No obstante, no se han publicado metricas de calidad (KLD o perplejidad) para este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa), 256 expertos enrutados de anchura 512 con seleccion top-8 mas un experto compartido, hyper-connections de 4 flujos, tabla n-gram (PLE) con hash en una capa, bloque MTP y torre de vision |
| Parametros totales | 35B (segun el nombre Agent-Venus-35BA3B) |
| Parametros activos | 3B (A3B, segun el nombre y la arquitectura top-8) |
| Longitud de contexto | 1.048.576 tokens nativos; `--max-context` por defecto 8.192, configurable hasta 1.048.576 |
| Tipos de cuantizacion | MXFP8 en expertos enrutados (E4M3 con escala potencia de 2 cada 32 valores), Q8_0 en atencion/GDN/QSA/shared-expert/embedding, int8 con escalas FP16 en hyper-connections (`hc8`), BF16 en tabla PLE, int8 en head de salida (`head_i8`), Q2_0 en expertos del MTP, Q8_0/NVFP4 en proyecciones del drafter DFlash 2 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada del checkpoint fuente) |
| Formato de pesos | `.basalt` (formato version 2, 19 secciones); no GGUF ni safetensors en este repositorio |
| Tamano del repositorio | 80,9 GB (archivo `.basalt` de 80.943.209.065 bytes / 75,38 GiB) |
| Pipeline | image-text-to-text |
| Libreria | basalt |
| Modelo base | inclusionAI/Agent-Venus-35BA3B |
| Descargas | 9.813 |

## Arquitectura y entrenamiento

La arquitectura combina 30 capas de Gated DeltaNet con 10 capas de atencion dispersa, dentro de un total de 40 capas. En cada capa hay 256 expertos enrutados de anchura 512 con seleccion top-8 mas un experto compartido, lo que da lugar a un modelo MoE de 35B totales y 3B activos. Ademas incorpora hyper-connections de 4 flujos con rango 256, una tabla n-gram (PLE) con hash ubicada en una capa y un bloque MTP (multi-token prediction) propio, acompanado de un vocabulario de draft. Tambien incluye una torre de vision.

El proceso de cuantizacion lo detalla la model card: se partio del checkpoint BF16 (141 shards) y se ejecuto `Basalt-Ada convert.py` con los parametros `--experts-mxfp8 0-39 --dense-q8-0 --ple-q bf16 --head-i8 --drafter incoai-Qwen4-35B-A3B-DFlash2 --workers 16`. Se ejecuto en CPU-only durante 262,4 segundos en un entorno con RTX 4090 de 48 GB, Windows 11, Python 3.12, torch 2.14.1+cu130 y transformers 5.27.1. La unica diferencia respecto al paquete de referencia `jesdga/Qwen4-35B-A3B-Basalt` es que la tabla n-gram se conserva en BF16 en lugar de Q8_0, lo que lleva el archivo de 61,9 GB a 75,38 GiB.

No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible. El paquete incluye el drafter DFlash 2 de cinco capas con capas objetivo 19/23/27/31/35, proyecciones Q8_0/NVFP4 y convoluciones y selector en BF16.

## Capacidades

- Generacion de texto, razonamiento y resolucion de problemas matematicos complejos (la model card documenta una respuesta correcta a un problema de teoria de numeros tras un razonamiento largo).
- Capacidad multimodal image-text-to-text mediante torre de vision, con soporte de imagenes de hasta 16.384 tokens fusionados y video de hasta 12.288 tokens por defecto.
- Soporte de agentes y razonamiento multi-paso, segun la orientacion del modelo base "Agent-Venus".
- Decodificacion especulativa mediante drafter MTP propio e drafter de bloque DFlash 2, con verificacion de tokens redactados: la salida greedy es identica con o sin drafting.
- Contexto largo nativo de 1.048.576 tokens.
- Idiomas: ingles y chino unicamente.
- API compatible con OpenAI y Anthropic por defecto en `127.0.0.1:8090`.
- Soporte de formato de chat y tokenizer empaquetados en el propio archivo.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales extensos y referencias a documentacion adjunta sin truncar.
- Agentes de automatizacion sobre aplicaciones: la API compatible con OpenAI y Anthropic permite conectar el modelo a frameworks de agentes existentes sin adaptadores propios, y el soporte de razonamiento multi-paso facilita tareas encadenadas.
- Analisis de documentos extensos: la ventana de 1M de tokens permite procesar manuales, expedientes o bases de codigo completos en una sola pasada, con `--kv int8` para reducir memoria de cache.
- Procesamiento de imagenes y video con descripcion o preguntas: la torre de vision integrada admite imagenes de hasta 16.384 tokens fusionados y video de forma nativa, util para moderacion de contenido o generacion de subtitulos tecnicos.
- Inferencia local en RTX 40-series: el empaquetado esta especificamente optimizado para `sm_89` y la model card documenta ejecucion completa en una RTX 4090 de 48 GB, lo que permite despliegues en equipos de desarrollo en lugar de en la nube.
- Generacion y revision de codigo asistida: el modelo base Qwen4-35B-A3B y la cuantizacion MXFP8 de expertos reducen el coste de inferencia manteniendo precisiones cercanas a BF16 en tareas de generacion.
- Servicios de chat con baja latencia: la decodificacion especulativa con `--spec 32` reduce el coste de generacion manteniendo salida greedy identica, adecuado para entornos de produccion con requisitos de latencia estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se midieron KLD ni perplejidad para este paquete. Si se documenta que la receta de 8 bits (MXFP8 en expertos mas Q8_0 en proyecciones densas) esta mas cerca de BF16 que el paquete NVFP4 de referencia. Se verifico la integridad del archivo (19 secciones comprobadas por SHA-256), los metadatos (expertos MXFP8 en capas 0-39, filas PLE en BF16, DFlash 2 y MTP presentes) y una ejecucion end-to-end en RTX 4090 48 GB que respondio correctamente a un problema de teoria de numeros con razonamiento largo (log `ada-av4mx8-20261227T142337.txt`).

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 75,38 GiB en disco; la model card documenta ejecucion end-to-end en una RTX 4090 de 48 GB con `--kv int8`, `--max-context 524288` y `--kv-pool 1048576`. Los tamaños de seccion son: expertos 30,94 GiB, gguf (tabla n-gram mas embedding) 41,30 GiB, dense 0,75 GiB, vision 0,84 GiB, dflash2 0,39 GiB, hc8 0,35 GiB, head_i8 0,47 GiB, mtp 0,28 GiB.
- La opcion `--ple-io ram` exige aproximadamente 38,1 GiB adicionales de RAM para mantener la tabla n-gram BF16; sin ella la tabla se lee desde SSD.
- GPU recomendadas: NVIDIA Ada Lovelace (`sm_89`), es decir, RTX 40-series. El motor esta compilado para esa arquitectura. No hay datos disponibles sobre ejecucion en A100, H100 u otras generaciones.
- Caben en GPU consumer: si, en RTX 4090 de 48 GB segun la documentacion; no hay datos sobre modelos con menos VRAM.
- Opciones de despliegue: `basalt.exe serve` del proyecto Basalt-Ada (o build compatible), con API compatible OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. La decodificacion especulativa con `--drafter dflash2 --spec 32` reduce coste de generacion y se puede desactivar con `--spec 0`, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MXFP8-Basalt (este) | 35B totales / 3B activos | 1.048.576 tokens | `.basalt` (MXFP8 + Q8_0 + BF16 PLE) | Apache-2.0 | 75,38 GiB; optimizado para RTX 40-series; sin KLD/public benchmarks |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos | no disponible (nativo segun arquitectura 1.048.576) | safetensors BF16 (141 shards) | Apache-2.0 | Checkpoint fuente sin cuantizar; mayor huella de memoria |
| jesdga/Qwen4-35B-A3B-Basalt (referencia de receta) | 35B totales / 3B activos | no disponible | `.basalt` (tabla n-gram Q8_0) | Apache-2.0 | 61,9 GB; diferencia principal: PLE en Q8_0 en lugar de BF16 |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | Apache-2.0 | Drafter DFlash 2 de 5 capas usado en este paquete |

## Limitaciones y advertencias

- No se han publicado metricas de calidad (KLD o perplejidad) para este empaquetado; el autor solo confirma integridad de archivo y una prueba cualitativa.
- Solo se soportan ingles y chino; no hay datos sobre otros idiomas.
- El paquete esta compilado para NVIDIA Ada Lovelace (`sm_89`); no hay datos de ejecucion en otras arquitecturas y podria no ser portable.
- La opcion de memoria `--ple-io ram` requiere unos 38,1 GiB de RAM adicionales; sin ella, la tabla n-gram se lee desde SSD, lo que puede afectar a la latencia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que no es una release oficial de Qwen; el modelo base es Agent-Venus-35BA3B de Venus Team / Ant Group, basado en Qwen4-35B-A3B del equipo Qwen. El motor Basalt es MIT y el drafter DFlash 2 es Apache-2.0.
- Dependencia de un motor no estandar (Basalt-Ada) y de un formato propietario `.basalt` version 2; no hay soporte documentado en servidores de inferencia habituales.
- Riesgo de alucinacion no cuantificado; no se dispone de evaluaciones de fidelidad ni de seguridad.
- El archivo se distribuye como un unico bloque de 75,38 GiB, lo que complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyrgzn/Agent-Venus-35BA3B-MXFP8-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Repositorio del motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Documentacion de la receta de 8 bits de Qwen4-35B-A3B: https://github.com/KurrynDev13/Basalt-Ada/blob/main/docs/model-file/qwen4-35b-a3b.md#the-8-bit-pack
- Paquete de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
