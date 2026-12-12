# ukisai/Swift-Qwen4-35B-A3B-Basalt

## Resumen

Swift Qwen4-35B-A3B — Basalt es un paquete de pesos cuantizados para GPUs NVIDIA Blackwell (sm_120) publicado por UkisAI, construido a partir de su derivado de razonamiento eficiente `ukisai/Swift-Qwen4-35B-A3B` (BF16) y del drafter `RadixArk/Qwen4-35B-A3B-Dflash2`. El modelo subyacente es un derivado de Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos, con torre de vision y pipeline image-text-to-text, al que UkisAI ha aplicado post-entrenamiento para reducir el numero de tokens de razonamiento sin perder —y en varios benchmarks mejorando— la precision del modelo base.

La relevancia de esta publicacion es doble. Por un lado, demuestra una metodologia de "razonamiento eficiente" que penaliza tokens de alta entropia asociados a sobrepensamiento patologico en lugar de premiar directamente respuestas mas cortas, con una reduccion del 54,2% en tokens de pensamiento (mediana en Terminal-Bench 2.1) y del 48,2% en media. Por otro, el formato Basalt empaqueta en un unico fichero los pesos cuantizados, el tokenizer, la torre de vision, el drafter MTP del modelo y el drafter de bloques DFlash 2, lo que simplifica el despliegue con decodificacion especulativa en hardware Blackwell.

El paquete se ofrece en dos variantes: NVFP4 calibrada (34,4 GB), pensada para caber con todos los expertos en una tarjeta Blackwell de 32 GB, y MXFP8 (61,9 GB) para tarjetas de mayor VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (hybrid-attention MoE), torre de vision, MTP y drafter DFlash 2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (el benchmark de calidad usa ventana de 5.120 tokens) |
| Tipos de cuantizacion | NVFP4 calibrada (GPTQ error feedback, escalas UE4M3 ponderadas, filas densas int8, cabecera de salida int8, hiperconexiones FP8, tabla n-gram IQ4_NL) y MXFP8 (filas densas Q8_0, tabla n-gram Q8_0) |
| Idiomas soportados | no disponible (la calibracion incluye datos no ingleses de `CohereForAI/aya_dataset`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete autocontenido para Basalt 0.7.0+ / 0.7.2+); tambien existe BF16 y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida, 35B parametros totales y 3B activos por token, equipado con torre de vision (pipeline image-text-to-text) y un drafter MTP (multi-token prediction) para decodificacion especulativa. El paquete Basalt anade ademas el drafter de bloques DFlash 2 de RadixArk, lo que permite aceleracion especulativa en inferencia.

El post-entrenamiento de Swift combina dos tecnicas descritas en los papers referenciados: destilacion on-policy contextual (arXiv:2608.07935) y "adaptive entropy-sparing" (arXiv:2611.11901). La innovacion clave es identificar tokens de alta entropia ligados a sobrepensamiento patologico y penalizarlos sin recompensar directamente la brevedad del razonamiento. Ademas, se introduce destilacion on-policy con modulos desacoplados adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar la precision agentica de horizonte largo.

La cuantizacion NVFP4 se calibro sobre 2.600 conversaciones y 1,74 millones de tokens provenientes de `HuggingFaceTB/smoltalk`, `CohereForAI/aya_dataset` (no ingles) y `bigcode/self-oss-instruct-sc2-exec-filter-50k`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), optimizado para reducir tokens de cadena de pensamiento.
- Razonamiento matematico (evaluado en AIME 2026) y generacion de codigo (LiveCodeBench, DeepSWE v1.1).
- Capacidades agenticas y uso de terminal (Terminal-Bench 2.1), con preservacion de precision en horizonte largo gracias al anclaje KL en capas de atencion.
- Vision: pipeline image-text-to-text con torre de vision incluida en el paquete (BF16 en la variante NVFP4).
- Seguimiento de instrucciones (instruction following) evaluado en el conjunto de benchmarks del autor.
- Decodificacion especulativa integrada mediante drafter MTP y DFlash 2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (solo se constata presencia de datos no ingleses en la calibracion).

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta evaluado especificamente en Terminal-Bench 2.1 y mejora al base en ~+7,0 pp, por lo que encaja en pipelines que ejecutan comandos, interpretan salida y corrigen errores de forma iterativa.
- Generacion de codigo en produccion: con +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1, es adecuado para asistentes de codigo y tareas de reparacion de bugs en repositorios, integrable en CI/CD mediante el servidor Basalt.
- Razonamiento matematico con coste controlado: la reduccion del 54,2% en tokens de pensamiento (mediana) y la mejora de +1,3 pp en AIME 2026 lo hacen util para tutoria o resolucion de problemas donde el coste por consulta importa.
- Despliegue en estacion de trabajo Blackwell: la variante NVFP4 (34,4 GB) cabe con todos los expertos en una tarjeta de 32 GB, lo que permite inferencia local de un MoE de 35B con vision y decodificacion especulativa.
- Procesamiento de documentos con imagen y texto: la torre de vision incluida permite tareas image-text-to-text como extraccion de datos de capturas, diagramas o formularios.
- Evaluacion de eficiencia de razonamiento: util como referencia para investigadores que estudien sobrepensamiento, dado que el autor publica protocolos de evaluacion y el conjunto `jesdga/basalt-quality-v2`.
- Servicio de inferencia de alta concurrencia: la variante MXFP8 (61,9 GB) en una tarjeta de 96 GB mantiene todos los expertos en VRAM, adecuada para despliegues con mayor presupuesto de memoria.

## Benchmarks y rendimiento

Comparativa Swift Qwen4-35B-A3B frente al base Qwen4-35B-A3B (medias de cinco semillas, protocolos guardados en el repositorio del autor):

| Benchmark | Diferencia (Swift vs base) |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp (aprox.) |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de pensamiento (mediana, Terminal-Bench 2.1) | -54,2% |
| Tokens de pensamiento (media) | -48,2% |

Calidad de la cuantizacion NVFP4 frente a Swift BF16 (Basalt Quality Suite KLD, RTX PRO 6000 Blackwell, 410 conversaciones, 201.448 tokens de asistente):

| Metrica | `Swift-Qwen4-35B-A3B-NVFP4.basalt` |
|---|---:|
| KLD mean | 0,06564 ± 0,00346 |
| KLD median / p99 | 0,000526 / 1,067 |
| Top-1 agreement | 93,71 ± 0,26% |
| PPL ratio | 1,0457 ± 0,0025 |

No se han publicado en la informacion disponible los valores absolutos de los benchmarks del modelo base, solo las diferencias.

## Requisitos de hardware

- Variante NVFP4: 34,4 GB en disco (32,02 GiB); cabe con todos los expertos en una GPU Blackwell de 32 GB (por ejemplo, RTX PRO 6000 Blackwell). En tarjetas de 16 GB los expertos restantes se mantienen en RAM.
- Variante MXFP8: 61,9 GB en disco (57,62 GiB); requiere una tarjeta de 96 GB para mantener todos los expertos en VRAM.
- Hardware objetivo: GPUs NVIDIA Blackwell con arquitectura sm_120 exclusivamente; no se menciona soporte para generaciones anteriores.
- Despliegue: servidor Basalt (`bin/basalt serve`) con flags `--kv int8`, `--ple-io ram` y `--max-context`; tambien existen pesos BF16 en vLLM y una variante GGUF en repos separados.
- Latencia y throughput: no disponibles de forma numerica; se emplea decodificacion especulativa con MTP y DFlash 2, y la tabla n-gram PLE se puede mantener en RAM (`--ple-io ram`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B — Basalt (NVFP4) | 35B totales / 3B activos | no disponible | Apache 2.0 | Paquete Basalt para Blackwell, drafter MTP + DFlash 2, vision |
| Swift Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Version sin cuantizar del mismo derivado, referencia de calidad |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Modelo original; Swift le supera en los benchmarks citados con menos tokens de pensamiento |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible en la informacion | Fuente del drafter de bloques DFlash 2 incluido en el paquete |

No se dispone de datos de benchmarks absolutos de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: los ficheros `.basalt` estan construidos para GPUs NVIDIA Blackwell (sm_120) y requieren Basalt 0.7.0+ (NVFP4) o 0.7.2+ (MXFP8); no son portables a otras arquitecturas.
- La cuantizacion NVFP4 introduce una divergencia medible frente a BF16 (KLD media 0,06564, ratio de perplejidad 1,0457), aceptable pero no nula.
- En tarjetas de 16 GB parte de los expertos residen en RAM, lo que degrada la latencia de forma no cuantificada en la informacion disponible.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion proporcionada.
- Sesgos conocidos: no documentados; la calibracion incluye datos multilingues de aya_dataset, pero no se detalla la cobertura de idiomas.
- Longitud de contexto maxima: no disponible; el benchmark de calidad se limita a 5.120 tokens, por lo que el comportamiento mas alla de esa ventana no esta verificado en la informacion.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE enlazado y las condiciones de los modelos base y del drafter de terceros incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Web del autor: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Formato Basalt: https://basalt.jgulfo.com/
- Protocolos de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Paper de destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
