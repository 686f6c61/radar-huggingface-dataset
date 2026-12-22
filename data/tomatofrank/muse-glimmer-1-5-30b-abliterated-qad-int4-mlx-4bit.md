# TomatoFrank/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit es una redistribucion publica, en formato MLX de 4 bits, del modelo multimodal Muse-Glimmer-1.5-30B de Meta, en su variante "abliterated" (sin mecanismos de rechazo) y cuantizada con la rejilla QAD-INT4 nativa del autor original. El repositorio lo publica TomatoFrank a partir de la build de lukejstern, que a su vez combina tres piezas: la base MLX QAD-INT4 de seudonym, la ablacion direccional rank-2 de mrfakename y el tower de vision intacto. No es un fine-tune nuevo ni una cuantizacion nueva: los shards de pesos, configuracion, tokenizador y plantilla de chat se verificaron contra el manifiesto SHA256SUMS del upstream.

El modelo esta pensado para Apple Silicon (oMLX 0.8.7+ y mlx-vlm) y cubre la tarea image-text-to-text, con soporte de vision, modo de razonamiento configurable y decodificacion especulativa DFlash-2. Su relevancia practica es que permite ejecutar un modelo de 30B con vision en Macs de 32 GB de memoria unificada manteniendo la rejilla QAD de Meta y la aceleracion DFlash, algo que las re-cuantizaciones MLX desde BF16 o los GGUF actuales de llama.cpp no consiguen con la misma fidelidad.

El tamano del repositorio es de 17,4 GB. La informacion disponible no detalla longitud de contexto, numero de parametros activos ni composicion del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de vision de 1,8B + torre de lenguaje); detalles de atencion no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la benchmark menciona KV cache hibrida SWA con 13 capas globales + 39 a 2048, sin cifra total) |
| Tipos de cuantizacion | INT4 / 4-bit MLX affine con group size 64 y escalas/sesgos en BF16; rejilla QAD uint4 nativa de Meta en 314 tensores de lenguaje y en el tower de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 17,4 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-INT4 (relacion: quantized) |
| Hardware objetivo | Apple Silicon, oMLX 0.8.7+ / mlx-vlm |

## Arquitectura y entrenamiento

El modelo es una build cuantizada de Muse-Glimmer-1.5-30B con dos modificaciones sobre la base QAD-INT4 de Meta. Por un lado, se preservan byte a byte 314 tensores de lenguaje y la totalidad del tower de vision de 1,8B con la rejilla uint4 nativa de QAD, de modo que la cuantizacion conserva la cuadricula de destilacion consciente de cuantizacion del autor original. Por otro, se aplica una ablacion direccional rank-2 "sandwich-norm" sobre los 104 matrices escritoras del flujo residual (o_proj y down_proj), proyectadas en float64 y re-cuantizadas a affine gs=64, que elimina los vectores de rechazo de los modos low (chat) y xhigh (think) con un drift KL minimo. El tower de vision, compuesto por 300 modulos de perception-encoder, permanece sin tocar.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO para el modelo base. Si se indica que la build soporta DFlash-2, el mecanismo de decodificacion especulativa nativo de Meta, emparejandose con un drafter QAT-INT4 separado y alcanzando tasas de aceptacion del 73-90% en un M2 Max de 32 GB. Tambien se documenta soporte de KV cache hibrida SWA (ventana deslizante) con 13 capas globales y 39 a 2048, mas prefix cache en SSD/RAM.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento con esfuerzo configurable (reasoning_effort, con modos low y xhigh mencionados).
- Comprension de imagen: pipeline image-text-to-text con tower de vision de 1,8B operativo de serie.
- Generacion de codigo y JSON, con decodificacion medida en el rango de 27-33,6 tokens/s en M2 Max.
- Decodificacion especulativa DFlash-2 con drafter companion y modo de verificacion adaptativo.
- Soporte de KV cache hibrida SWA y prefix cache.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imagenes y texto en el mismo pipeline (image-text-to-text) con el tower de vision intacto, lo que permite construir un asistente que describa capturas, extraiga texto de imagenes o responda preguntas sobre documentos escaneados sin salir del equipo.
- Generacion de codigo y JSON en local: con decodificacion de 27-33,6 tokens/s en M2 Max y soporte de plantilla de chat, es adecuado para autocompletado, generacion de estructuras JSON y tareas de transformacion de codigo en un flujo de desarrollo sin conexion.
- Razonamiento con presupuesto de tokens controlado: al usar aproximadamente 2-4 veces menos tokens de razonamiento en effort low que alternativas comparadas, encaja en escenarios donde la latencia importa, como clasificacion de tickets o resumen de incidencias con justificacion breve.
- Prototipado de agentes con decodificacion especulativa: la integracion con DFlash-2 y un drafter companion permite acelerar la generacion de pasos intermedios en bucles multi-paso, con tasas de aceptacion del 73-90% documentadas en M2 Max.
- Analisis de documentos con imagenes en entornos con privacidad estricta: al ejecutarse en Apple Silicon con 19,5 GB de RSS en M2 Max de 32 GB, sirve para procesar facturas, formularios o informes con imagenes sin enviar datos a la nube.
- Evaluacion de modelos sin censura en investigacion: la variante abliterated elimina los vectores de rechazo de los modos chat y think, lo que resulta util para estudiar comportamiento, sesgos y robustez en condiciones controladas, siempre con las advertencias de uso responsable.
- Benchmarking reproducible en Apple Silicon: el repositorio incluye informes versionados (oMLX 0.8.7 y 0.8.8) con mediciones de tokens/s y calidad, utiles como referencia para comparar configuraciones de runtime.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un Apple M2 Max con 32 GB de memoria unificada:

| Metrica | Esta build (oMLX 0.8.7 + DFlash-2) | Glimmer 1.5 GGUF (llama.cpp + DFlash) | Qwen 4 35B-A3B (llama.cpp + MTP) |
|---|---|---|---|
| Huella / presion de memoria | 19,5 GB RSS, Normal (1) | 17,4 GB RSS | ~23-24 GB GPU, Normal (1) |
| Aceptacion especulativa | 73%-90% (2,6-5,5 tok/ciclo, ~0,1 s de overhead) | 10%-24% (62-65% en tools) | 61%-83% (MTP) |
| Decode de prosa | 21-24 tok/s | 11,9-18,6 tok/s | 49-60 tok/s |
| Decode de codigo / JSON / vision | 27-33,6 tok/s | 22-23 tok/s | 49-60 tok/s |
| KV cache SWA hibrida + prefix cache | Si (13 global + 39 @2048 + SSD/RAM) | Pendiente de PR upstream | Lineal + KV dispersa |
| Vision por imagen | Funciona de serie (9,3 s, 29,1 tok/s, 89% DFlash) | Pendiente de PR mmproj | Funciona (mmproj) |

Adicionalmente, la actualizacion de compatibilidad con oMLX 0.8.8 documenta una mejora de decode local de 64,81 a 77,38 tokens/s con `dflash_enabled=true`, `dflash_draft_quant_enabled=true`, `dflash_block_size=8`, `dflash_verify_mode=adaptive` y `a8_prefill_enabled=false`, sin cambios en las puntuaciones de calidad de 80 items ni en las predicciones finales emparejadas de 30 items. El informe independiente de DFlash on/off midio 24,66 a 62,49 tokens/s (2,53x) sin cambios de precision en un subconjunto emparejado de 30 items. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 19,5 GB de RSS en M2 Max de 32 GB con la configuracion de benchmark; el repositorio ocupa 17,4 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada de 32 GB o superior; la card cita explicitamente M2 Max de 32 GB y M5 Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta orientado a Apple Silicon; no hay datos de despliegue en CUDA.
- Cabe en GPU de consumo: si, en Macs con 32 GB de memoria unificada; no hay datos para GPUs de consumo NVIDIA.
- Despliegue: oMLX 0.8.7+ y mlx-vlm; el drafter DFlash-2 se carga como modelo companion.
- Throughput estimado: 21-24 tok/s en prosa y 27-33,6 tok/s en codigo/JSON/vision en M2 Max con DFlash-2; 77,38 tok/s de decode local con la configuracion oMLX 0.8.8 en M5 Max.
- Latencia de vision: 9,3 s por imagen en M2 Max con 29,1 tok/s y 89% de aceptacion DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (M2 Max 32 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit) | 30B | no disponible | 21-33,6 tok/s; DFlash 73-90% | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-abliterated-INT4-Q4_K (GGUF) | 30B | no disponible | 11,9-23 tok/s; DFlash 10-24% | Apache 2.0 | Hugging Face, GGUF; vision pendiente de PR mmproj |
| Qwen 4 35B-A3B abliterated (GGUF + MTP) | 35B (MoE, activos no disponibles) | 96K en la prueba | 49-60 tok/s; MTP 61-83% | no disponible | Hugging Face, GGUF |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (base sin ablacion) | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |

La comparativa se limita a los datos de la benchmark local del autor; no hay cifras de benchmarks academicos para ninguno de los modelos en la informacion disponible.

## Limitaciones y advertencias

- La variante abliterated elimina los vectores de rechazo de los modos chat y think: el modelo puede responder a solicitudes que otros modelos rechazarian, lo que exige politicas de uso y filtros adicionales en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, puede generar contenido incorrecto con aparente seguridad.
- Longitud de contexto no documentada; la benchmark menciona KV cache SWA hibrida, pero no se especifica la ventana maxima efectiva.
- Idiomas soportados no disponibles; no hay garantia de calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la redistribucion debe conservar la atribucion y la politica de uso del upstream.
- Dependencia de hardware: solo Apple Silicon con oMLX 0.8.7+ o mlx-vlm; no hay soporte documentado para CUDA ni para llama.cpp.
- El rendimiento medido es especifico del hardware, runtime y ajustes documentados (M2 Max 32 GB, oMLX 0.8.7/0.8.8); no debe extrapolarse sin recalibrar.
- La cuantizacion INT4 y la ablacion pueden introducir degradaciones de calidad no medidas en benchmarks estandar; la card solo reporta comparaciones sinteticas locales.
- El recuento de parametros de 30B proviene del nombre del modelo y no esta verificado en la informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TomatoFrank/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit
- Upstream redistribuido: https://huggingface.co/lukejstern/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit
- Base QAD-INT4 MLX: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Drafter DFlash-2 companion: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Drafter DFlash-2 de TomatoFrank: https://huggingface.co/TomatoFrank/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Abliterated GGUF de referencia: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Benchmark independiente oMLX en M5 Max: https://huggingface.co/TomatoFrank/muse-glimmer-1.5-omlx-m5-max-benchmark
- Informe versionado oMLX 0.8.8: https://huggingface.co/TomatoFrank/muse-glimmer-1.5-omlx-m5-max-benchmark/blob/main/benchmarks/omlx-0.8.8/README.md
