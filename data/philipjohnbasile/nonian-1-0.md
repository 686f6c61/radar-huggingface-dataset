# philipjohnbasile/Nonian-1.0

## Resumen

Nonian 1.0 es una release de inferencia y recuantizacion del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos, publicado por Wisp Science Lab (usuario philipjohnbasile) en formato MLX para Apple Silicon. No es un modelo entrenado desde cero: es una adaptacion del checkpoint base Qwen/Qwen4-35B-A3B con vocabulario ingles reducido (Fovea-EN, 129.657 filas frente a las 248.320 del original), cuantizacion mixta y un runtime de servidor propio con decodificacion especulativa (DFlash2).

El problema que aborda es la velocidad de inferencia en Mac: frente al Qwen4-35B-A3B 4-bit de mlx-community, el autor reporta 228,0 tok/s en MBPP (2,90x) y 257,1 tok/s en HumanEval (3,29x), con un pico de RSS de 23,24 GiB en las ejecuciones emparejadas. La release se organiza en cinco repositorios con roles diferenciados (hub, daily driver oQ4h, draft model DFlash2, Turbo-MLX y Studio-MLX multilingue).

Es relevante ahora porque demuestra que un MoE de 35B puede servirse en un Mac de 128 GB con velocidades de decodificacion comparables a las de APIs en la nube en tareas de codigo, a coste marginal cero y con pesos abiertos bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Fast-MixQ 4/4/4), oQ4h (tronco 8-bit + routers BF16 + expertos 4-bit Hadamard trellis), DFlash2-4bit (draft) |
| Idiomas soportados | Ingles (en); variante Studio-MLX con vocabulario completo para multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |
| Tamano del repo | 37,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Descargas / likes | 177 / 0 |
| Requisito de memoria (Mac) | 23,24 GiB RSS en ejecuciones emparejadas; carga en frio 33-34 GiB; 48 GB o mas recomendado |

## Arquitectura y entrenamiento

Nonian 1.0 no incorpora entrenamiento nuevo documentado: es una release de inferencia y recuantizacion sobre Qwen4-35B-A3B. La arquitectura es la del modelo base, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. El autor no detalla numero de tokens de entrenamiento, composicion del dataset ni si el base uso RLHF o DPO; esos datos corresponden a Qwen y no aparecen en la informacion disponible.

Las innovaciones tecnicas documentadas son de despliegue: (1) vocabulario reducido Fovea-EN de 129.657 filas para los builds en ingles, que reduce el coste de la capa de salida; (2) cuantizacion oQ4h con tronco protegido en 8 bits, routers en BF16 y expertos en 4 bits con trellis de Hadamard; (3) decodificacion especulativa DFlash2, un draft model de 0,44 GB y 4 bits que se acopla a los builds oQ4h y Turbo-MLX; y (4) un runtime de servidor propio con verificacion especulativa exacta solicitada, aunque el autor advierte que la salida no esta garantizada como identica a la decodificacion serial (se verifico reproduccion byte a byte de 40/40 respuestas MBPP frente a la ejecucion emparejada previa). El build Studio-MLX conserva el vocabulario completo de 248.320 filas y usa decodificacion greedy sin especulacion.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento extensible (el runtime puede prolongar el razonamiento mas alla del limite de 2.048 tokens solicitado).
- Generacion de codigo en Python, Rust y shell POSIX, con tareas de fast-apply de fichero completo y comprobaciones anti-elipsis en el harness del autor.
- Tool calling / function calling con salida JSON estricta conforme a RFC 8259 (4 tareas en el eval quick16).
- Razonamiento multi-paso y agentes: el modelo resuelve tareas de codigo de varios pasos en sandbox determinista.
- Decodificacion especulativa integrada mediante DFlash2 (draft de 0,44 GB), con aceleracion reportada de ~2,5x a 3,3x en codigo.
- Capacidades multilingues solo en la variante Studio-MLX (vocabulario completo, 31/31 prompts de idioma en IFEval); los builds Fovea-EN estan orientados a ingles.
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Asistente de codigo local en Mac: el build oQ4h con DFlash2 sirve de daily driver en un Apple M5 Max con 128 GB, con 182-200 tok/s y 23-33 GiB de memoria, adecuado para autocompletado y generacion de funciones sin coste de API.
- Generacion de codigo en pipelines de CI/CD: el modelo soporta tool calling con JSON estricto RFC 8259 y tareas de fast-apply de fichero completo, por lo que puede integrarse como paso de parcheo automatizado en un runner con Apple Silicon.
- Evaluacion comparativa de modelos: el harness quick16 (8 tareas de codigo, 4 de fast-apply, 4 de tool calling) permite medir pass@1 de forma reproducible frente a APIs en la nube con el mismo grader.
- Prototipado de agentes con razonamiento extendido: el runtime puede prolongar el razonamiento mas alla de los 2.048 tokens solicitados, util para tareas de depuracion multi-paso donde se necesita cadena de pensamiento larga.
- Servicio de inferencia en red local: el hub incluye runtime de servidor con verificacion especulativa exacta, apto para exponer el modelo a herramientas internas en una LAN sin salida a internet.
- Procesamiento de prompts largos de codigo en lote: el Turbo-MLX dispone de una linea base auditada de 1.720 prompts en seis suites, con solo 8 respuestas cortadas por limite de salida frente a 151 del stock, lo que lo hace adecuado para generacion masiva de parches.
- Flujos multilingues: la variante Studio-MLX con vocabulario completo de 248.320 filas cubre cargas no inglesas, con 31/31 prompts de idioma superados en IFEval.

## Benchmarks y rendimiento

Rendimiento de decodificacion frente al stock Qwen4-35B-A3B 4-bit (mlx-community), medido en un Apple M5 Max de 128 GB, temperatura 0, una pasada por item:

| Metrica | Stock Qwen4-35B-A3B 4-bit | Nonian 1.0 Turbo + DFlash2 | Mejora |
|---|---:|---:|---:|
| Velocidad MBPP (257 tareas), tok/s medio | 78,8 | 228,0 | 2,90x |
| Tiempo por respuesta correcta MBPP | 18,97 s | 4,34 s | 4,37x menos |
| Velocidad HumanEval (164 tareas), tok/s medio | 78,1 | 257,1 | 3,29x |
| Respuestas cortadas por limite de salida (6 suites, 1.720 items) | 151 | 8 | -143 |
| Memoria pico RSS en ejecuciones emparejadas | 30,43 GiB | 23,24 GiB | -7,19 GiB |

Evaluacion quick16 (16 tareas: 8 de codigo, 4 de fast-apply, 4 de tool calling), modelos en la nube en modo ciego sin ejecucion de herramientas:

| Modelo | Despliegue | pass@1 global | Codigo (8) | Fast-Apply (4) | Tool-Call (4) |
|---|---|---:|---:|---:|---:|
| Claude Sonnet 5.5 (effort=medium) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |
| Claude Haiku 5.5 (effort=medium) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |
| GPT-6.3 Astra (reasoning=medium) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |
| GPT-6.2 Sol (reasoning=low) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |
| Gemini 4 Carbon (thought=medium) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |
| Gemini 4 Hydrogen (thought=medium) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |
| DeepSeek V4.1 Flash 1214 (default) | API en la nube | 16/16 (100%) | 8/8 | 4/4 | 4/4 |

La fila de Nonian 1.0 en la tabla quick16 aparece truncada en la informacion disponible, por lo que no se puede reportar su pass@1 global. No hay resultados publicados de MMLU, GSM8K ni otros benchmarks estandar en la informacion proporcionada.

## Requisitos de hardware

- Memoria: 23,24 GiB de pico RSS en las ejecuciones emparejadas; la carga en frio alcanza 33-34 GiB. Se recomienda un Mac con 48 GB o mas; solo se midio un Mac de 128 GB.
- GPU: unicamente Apple Silicon (formato MLX). El hardware medido es un Apple M5 Max de 128 GB. No hay soporte documentado para NVIDIA (A100, H100, RTX 4090) ni para CUDA.
- Encaje en GPU de consumo: cabe en un Mac de 48 GB o superior; no se documenta comportamiento en Mac de 32 GB o menos.
- Despliegue: libreria MLX y runtime de servidor propio del autor; el build oQ4h requiere omlx >= 0.8.6rc2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 228,0 tok/s en MBPP y 257,1 tok/s en HumanEval con Turbo + DFlash2; 182-200 tok/s con oQ4h + DFlash2 en M5 Max. El draft DFlash2-4bit ocupa 0,44 GB y no es autonomo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian 1.0 (Turbo + DFlash2) | 35B totales / 3B activos | no disponible | 228-257 tok/s (MBPP/HumanEval) | Apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B 4-bit (stock, mlx-community) | 35B totales / 3B activos | no disponible | 78,1-78,8 tok/s | Apache-2.0 | MLX, Apple Silicon |
| Nonian 1.0-oQ4h-8BitTrunk-Fovea-EN | 35B totales / 3B activos | no disponible | 182-200 tok/s | Apache-2.0 | MLX, Apple Silicon |
| APIs en la nube del eval quick16 (Claude Sonnet 5.5, GPT-6.3 Astra, Gemini 4 Carbon, DeepSeek V4.1 Flash) | no disponible | no disponible | no comparable (sin tok/s documentado) | propietarias / abiertas segun modelo | API remota |

La comparativa directa mas relevante es contra el stock Qwen4-35B-A3B 4-bit de mlx-community: mismo modelo base, misma licencia y mismo formato, con 2,90x-3,29x de velocidad y 7,19 GiB menos de pico de memoria a favor de Nonian 1.0. Frente a las APIs en la nube, el eval quick16 muestra 16/16 para todos los modelos medidos, pero el resultado de Nonian 1.0 esta truncado en la informacion disponible.

## Limitaciones y advertencias

- La salida con decodificacion especulativa no esta garantizada como identica a la decodificacion serial: el servidor solicita verificacion exacta, pero una prueba de prompt separada mostro diferencias frente a respuestas seriales. Solo se verifico reproduccion byte a byte de 40/40 respuestas MBPP contra la ejecucion emparejada previa.
- Los builds Fovea-EN tienen vocabulario reducido a 129.657 filas y estan orientados a ingles; para cargas multilingues hay que usar Studio-MLX.
- Requiere Apple Silicon y la libreria MLX; no hay soporte CUDA ni despliegue documentado en vLLM, llama.cpp, Ollama o TGI.
- El build oQ4h exige omlx >= 0.8.6rc2; el runtime de servidor es propio del autor y no se documenta su madurez en produccion.
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo base y no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Solo se midio en un Apple M5 Max de 128 GB; el comportamiento en Mac de 48 GB, el minimo recomendado, no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B impone sus propios terminos, que no se detallan en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de sesgo ni de tasas de alucinacion publicadas en la informacion disponible.
- La longitud de contexto no esta documentada; no se debe asumir la del modelo base sin verificacion.
- Los resultados del eval quick16 para Nonian 1.0 estan truncados en la informacion disponible, por lo que no se puede confirmar su pass@1 global frente a las APIs en la nube.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Coleccion Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Build oQ4h-8BitTrunk-Fovea-EN: https://huggingface.co/philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN
- Draft model DFlash2-4bit: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Build Turbo-MLX: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Build Studio-MLX: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Stock de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Wisp Science Lab: https://wisp.science/
- Recibo de benchmarks: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/gate1_paired_ledger.json
- Paper referenciado en tags: https://arxiv.org/abs/2403.10444
