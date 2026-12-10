# pually1720/Qwen4-35B-A3B-ScaleQAD-GGUF

## Resumen

Qwen4-35B-A3B-ScaleQAD-GGUF es una cuantizacion GGUF de alta precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario pually1720. El modelo base es un transformer con arquitectura MoE (mezcla de expertos) de 35.896.231.808 parametros totales, con 256 expertos enrutados y una capa MTP (multi-token prediction) para decodificacion especulativa. Esta version cuantizada preserva los 256 expertos sin poda alguna (zero expert pruning) y comprime el modelo desde los 67 GiB en BF16 hasta 13.88 GiB y 12.58 GiB, es decir, una reduccion de 4,83x a 5,33x.

El trabajo del autor se centra en la tecnica que denomina Route A v2.1 ScaleQAD: GPTQ intra-superbloque en GPU combinado con una destilacion de reparacion de escalas (QAD) sobre 377M parametros, que ajusta directamente las escalas fp16 de los superbloques de todos los tensores de expertos enrutados junto con el sistema denso. El resultado, segun la model card, es un modelo que iguala o supera la precision del BF16 original en GPQA Diamond (86,87% y 88,38% frente al 86,9% del BF16) manteniendo compatibilidad total con llama.cpp estandar.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion agresiva que permite ejecutar un MoE de 35B en GPUs de consumo de 16 GB; por otro, sirve de referencia sobre los limites y caveats de este tipo de builds, dado que el repositorio no cuenta con descargas ni validacion independiente en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados, atencion, Gated DeltaNet (SSM), indexador DSA, hyper-connections y capa MTP |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; la evaluacion se realizo con `max=256k` tokens en modo Thinking |
| Tipos de cuantizacion | GGUF mixto: expertos enrutados en bits mixtos con GPTQ intra-superbloque; atencion, SSM, indexador, routers, shared experts y cabeceras en Q8_0/BF16/F32; tabla Engram/PLE en IQ4_NL |
| Idiomas soportados | en, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp >= b13016); requiere fichero complementario Engram IQ4_NL |
| Tamano del repo | 28,4 GB |
| Variantes publicadas | 13.879 GiB (13.416 MiB en `model_buf`) y 12.579 GiB (12.084 MiB en `model_buf`) |
| Fichero complementario | `Qwen4-35B-A3B-engram-IQ4_NL.gguf` (10,73 GiB, en RAM de sistema) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados distribuidos en 40 capas troncales, mas una capa MTP oficial (blk.40) para decodificacion especulativa. Ademas de los expertos, incorpora componentes densos de alta sensibilidad: atencion, Gated DeltaNet (tensores `ssm_*`), indexador DSA, hyper-connections, routers MoE, shared experts y cabeceras de salida. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La innovacion de esta build reside en el proceso de cuantizacion. El autor aplica GPTQ intra-superbloque en GPU con compensacion Hessiana consciente de activaciones antes de la cuantizacion mixta de expertos, y despues ejecuta ScaleQAD: una destilacion que entrena directamente las escalas fp16 de los superbloques (`d`, `dmin`) de los 120 tensores de expertos enrutados, junto con el sistema denso, contra los logits Top-64 cacheados del profesor BF16. El dataset de destilacion se compone de un 60% de ingles, codigo y razonamiento, y un 40% de japones limpio con regularizacion de pureza y entropia. Las escalas actualizadas se insertan in-place en el GGUF sin anadir bytes adicionales. El resultado es compatible con llama.cpp estandar, incluida la decodificacion especulativa MTP mediante `--spec-draft-n-max 2`.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso en modo Thinking con esfuerzo de razonamiento configurable (`reasoning_effort="high"`).
- Razonamiento cientifico de nivel doctorado sostenido en contextos largos: la model card reporta resoluciones coherentes a 226.046 y 249.881 tokens sin colapso por repeticion.
- Capacidades multilingues en ingles, japones y otros idiomas (etiqueta multilingual); la build incluye regularizacion especifica para pureza del japones y evitar filtraciones de chino simplificado.
- Preservacion de los 256 expertos, lo que mantiene la diversidad de enrutamiento especializado del modelo original.
- Decodificacion especulativa mediante la capa MTP oficial integrada en el GGUF.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (depende del modelo base, no documentado en esta model card).
- Soporte de agentes: no confirmado en la informacion disponible.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico y tecnico en local: el modelo resuelve problemas de nivel GPQA Diamond con precision cercana al BF16 en una GPU de 16 GB, lo que permite desplegar razonamiento avanzado en estaciones de trabajo sin acceso a la nube.
- Asistente de investigacion con contexto largo: con ventanas de hasta 256k tokens en modo Thinking, se puede usar para analizar articulos completos, tesis o documentacion tecnica extensa manteniendo coherencia multi-paso.
- Procesamiento de documentacion en japones: la build incluye destilacion y regularizacion especificas para japones (PPL retenida de 11,079-11,514 frente a 12,284-13,320 del PTQ), lo que la hace adecuada para tareas de traduccion, resumen o atencion al cliente en ese idioma.
- Entornos con VRAM limitada: con 12,58 GiB de peso, cabe en GPUs de 12 GB con offload parcial de 1-2 capas a CPU, o en 16 GB con margen amplio para cache KV, lo que habilita prototipado en hardware de consumo.
- Inferencia edge o on-premise con requisitos de privacidad: al ejecutarse con llama.cpp estandar y pesos locales, permite desplegar un MoE de 35B sin enviar datos a terceros.
- Evaluacion y benchmarking de tecnicas de cuantizacion: el repositorio documenta metodologia, PPL, KLD y tasas de coincidencia Top-1, lo que lo convierte en referencia para investigadores que comparan GPTQ, QAD y otras tecnicas en modelos MoE.
- Generacion de codigo y matematicas: aunque los benchmarks especificos (HumanEval, MATH-500) aun no estaban publicados en la model card, la arquitectura base y el dataset de destilacion (60% EN/Code/Reasoning) apuntan a un uso viable en asistencia de programacion.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. No hay validacion independiente disponible.

GPQA Diamond (198 preguntas, modo Thinking, `max=256k`, llama.cpp b13016):

| Modelo | Compresion vs BF16 | max=14k | max=32k | max=256k (full-198) | Precision solo completadas |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 (referencia) | 1,00x (67 GiB) | — | — | 86,9% | — |
| Route A v2.1 13.879 GiB ScaleQAD | 4,83x | 75,76% (150/198) | 79,80% (158/198) | 86,87% (172/198) | 87,76% (172/196) |
| Route A v2.1 12.579 GiB ScaleQAD | 5,33x | 73,23% (145/198) | 79,80% (158/198) | 88,38% (175/198) | 88,83% (175/197) |

Perplejidad, divergencia KL y velocidad:

| Modelo | PPL WikiText-2 EN (BF16: 7,708) | KLD media vs BF16 | Same Top-1 | PPL JA held-out | Velocidad decode (MTP n=2) |
|---|---:|---:|---:|---:|---:|
| 13.879 GiB PTQ | 8,428 | 0,2621 | 79,63% | 12,284 | — |
| 13.879 GiB ScaleQAD | 7,634 | 0,2203 | 81,52% | 11,514 | 93,2 tok/s |
| 12.579 GiB PTQ | 8,739 | 0,3697 | 76,05% | 13,320 | — |
| 12.579 GiB ScaleQAD | 7,625 | 0,2899 | 78,28% | 11,079 | 94,1 tok/s |

La model card indica que los resultados del suite Flagship 5 (HumanEval 164, MATH-500 100, MMLU-Pro 196, IFEval 200, Direct JA 8) estaban pendientes de completar en el momento de la publicacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM para la variante 13.879 GiB: `model_buf` de 13.416 MiB (13,10 GiB); pensada para GPUs de 16 GB como RTX 4060 Ti 16GB, RTX 4080, RTX 5070 Ti, RTX 5080 o T4 16GB, con 16 GB o mas de RAM de sistema.
- VRAM para la variante 12.579 GiB: `model_buf` de 12.084 MiB (11,80 GiB); cabe en GPU de 16 GB con margen amplio para cache KV, o en GPU de 12 GB con offload de 1-2 capas a CPU.
- RAM de sistema obligatoria: fichero Engram/PLE `Qwen4-35B-A3B-engram-IQ4_NL.gguf` de 10,73 GiB, cargado en RAM mediante `--ple ... -ot "per_layer_token_embd=CPU,token_embd\.weight=CPU" --load-mode none --lazy-mode on`. Solo se leen 1-2 filas por token, con latencia despreciable.
- GPU profesionales: A100 y H100 son compatibles pero sobredimensionadas para estos pesos; el interes de la build es precisamente el hardware de consumo.
- Despliegue: llama.cpp >= b13016 (llama-server o llama-cli). Compatible con decodificacion especulativa MTP via `--spec-draft-n-max 2`. No se mencionan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Throughput medido: 93,2 tok/s (13.879 GiB) y 94,1 tok/s (12.579 GiB) en decodificacion con MTP n=2; el hardware de la medicion no se especifica en la model card.
- Cache KV: la evaluacion uso Q8_0; el consumo adicional depende del contexto y no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B BF16 (base) | 35,9B totales | no disponible | 86,9% | Apache 2.0 | Hugging Face oficial |
| Route A v2.1 13.879 GiB ScaleQAD | 35,9B totales | 256k en evaluacion | 86,87% | Apache 2.0 | Este repositorio |
| Route A v2.1 12.579 GiB ScaleQAD | 35,9B totales | 256k en evaluacion | 88,38% | Apache 2.0 | Este repositorio |

No se dispone de datos de benchmarks de otros modelos MoE comparables (por ejemplo, variantes de la familia Qwen con cuantizaciones alternativas) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base. No disponible para alternativas externas.

## Limitaciones y advertencias

- Validacion independiente inexistente: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; todos los benchmarks son autoevaluados por el autor y no han sido replicados por terceros.
- Los resultados de GPQA en `max=256k` incluyen truncamientos (1 caso) y la model card reporta precision tanto sobre el total como solo sobre completadas, lo que puede inflar la comparacion si no se lee con cuidado.
- El suite Flagship 5 (HumanEval, MATH-500, MMLU-Pro, IFEval, japones directo) no estaba publicado; no hay evidencia de rendimiento en codigo, matematicas o instrucciones.
- La evaluacion se realizo con llama.cpp b13016 y parametros de muestreo especificos; el rendimiento puede variar con otras versiones o configuraciones.
- Requiere el fichero Engram/PLE separado en RAM (10,73 GiB) ademas del peso del modelo; el requisito total de memoria del sistema es significativamente mayor que el tamano del GGUF.
- La cuantizacion mixta agresiva (hasta 5,33x de compresion) puede degradar tareas no cubiertas por la evaluacion (codigo, matematicas, instrucciones) aunque el autor reporte PPL y KLD contenidos.
- Idiomas: la model card solo declara en, ja y multilingual; el rendimiento en castellano no esta documentado ni evaluado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta build.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantizacion en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros conviene verificar los terminos del modelo original Qwen/Qwen4-35B-A3B.
- El autor no documenta el hardware utilizado para las mediciones de velocidad ni el consumo de VRAM real con cache KV a 256k tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pually1720/Qwen4-35B-A3B-ScaleQAD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion GPQA Diamond: https://huggingface.co/datasets/fingertap/GPQA-Diamond
- llama.cpp (repositorio upstream): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales del autor.
