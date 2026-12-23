# Xylolabs/Ling-3.2-air-MLX-3bit

## Resumen

Ling-3.2-air-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con la libreria `mlx-lm` en Apple Silicon. El modelo base es un MoE hibrido de tipo linear (arquitectura `bailing_hybrid`) con 124.000 millones de parametros totales y 5.500 millones activos por token, pensado para tareas de automatizacion de flujos de trabajo, razonamiento sobre documentos profesionales y analisis cuantitativo.

La cuantizacion ocupa 59,418 GB en disco con 3,71 bits por peso, lo que la situa como la variante mas ligera de la familia de cuantizaciones MLX publicada por Xylolabs (que tambien ofrece 4, 6 y 8 bits). El repo incluye ademas una cabeza MTP (multi-token prediction) de 1,78 GB para decodificacion especulativa en oMLX. La licencia es MIT y el modelo esta orientado a generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (`bailing_hybrid`), 35 capas KDA + 7 capas Gated MLA (proporcion 5:1), 2 capas densas |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (3,71 bpw) en formato MLX; el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), incluye `model-mtp.safetensors` (1,78 GB, cabeza MTP de la capa 42) |

Otros datos de arquitectura del modelo base: 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atencion, hidden size 2560, tamano intermedio de experto 768, tamano intermedio denso 6144, vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida lineal: 35 capas con atencion KDA (kernelized linear attention) y 7 capas con Gated MLA (multi-head latent attention con compuerta), en proporcion 5:1, mas 2 capas densas. El enrutado usa 512 expertos con 8 activos por token y un experto compartido, lo que permite mantener un coste computacional de ~5,5B parametros activos pese a los 124B totales. La cuantizacion incluye un script `bailing_moe_v3_clamped.py` que aplica los clamps SwiGLU definidos en `config.json` en las capas 34 a 41, por lo que es necesario cargar con `--trust-remote-code`.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF o DPO. La model card del modelo base menciona que comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, pero esta cuantizacion es text-only. Como innovacion tecnica destacable, el repo incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa en oMLX (Lightning MTP).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento sobre documentos profesionales y analisis cuantitativo.
- Automatizacion de flujos de trabajo (AutomationBench-AA: 61% frente al 15,7% del predecesor).
- Tareas de terminal y agentes (Terminal-Bench 4.0: 27% de tasa de exito).
- Razonamiento legal (Harvey LAB-AA v1.1: 87,7% de criterios superados).
- Decodificacion especulativa mediante cabeza MTP (solo en oMLX).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (esta cuantizacion es text-only).

## Casos de uso

- Automatizacion de flujos de trabajo documentales: el modelo destaca en AutomationBench-AA (61%), por lo que es adecuado para pipelines que encadenan lectura de documentos, extraccion de datos y generacion de informes.
- Analisis cuantitativo de datos: su rendimiento en evaluaciones de analisis cuantitativo y su arquitectura MoE con 5,5B activos permiten ejecutar tareas de interpretacion de tablas y calculos en entornos con memoria limitada.
- Razonamiento legal asistido: con 87,7% de criterios superados en Harvey LAB-AA v1.1, sirve para revision preliminar de contratos y resumenes de expedientes, siempre con supervision humana por la tasa de alucinacion material (0,8% all-pass tras el chequeo).
- Agentes de terminal: el 27% en Terminal-Bench 4.0 lo hace util para tareas acotadas de automatizacion de shell y diagnostico en entornos controlados.
- Inferencia local en Apple Silicon: al estar en formato MLX 3-bit (59,4 GB), permite ejecutar el modelo en Macs de gama alta con memoria unificada grande, sin GPU dedicada.
- Decodificacion especulativa en oMLX: la cabeza MTP incluida acelera la generacion en despliegues oMLX con Lightning MTP, util para reducir latencia en chat interactivo.
- Prototipado de agentes multi-paso: el bajo coste por token (5,5B activos) facilita iterar sobre prompts y flujos de agentes antes de pasar a la variante 4-bit u 8-bit para mayor fidelidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 (medidas en NVIDIA H200 con backend MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit (esta) | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |
| MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 8-bit | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |

Resultados del modelo base (no de la cuantizacion): Artificial Analysis Intelligence Index v5.0.1 = 23; AutomationBench-AA 61% (antes 15,7%); GDP.pdf all-pass 16% (antes 8,4%); AA-Briefcase v1.1 Elo 1340 (antes 987); Terminal-Bench 4.0 27% (antes 0%); Harvey LAB-AA v1.1 87,7% criterios, 8,3% all-pass antes del chequeo de alucinacion material y 0,8% despues.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 59,4 GB solo de pesos; con overhead de contexto y KV cache se recomienda al menos 64-70 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max de 64/128 GB). El autor midio la fidelidad en NVIDIA H200 con backend MLX CUDA, pero el despliegue objetivo es MLX en Apple Silicon.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo (24 GB) por el tamano de pesos; si en Macs de gama alta con memoria unificada.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (obligatorio `--trust-remote-code`), y oMLX para decodificacion especulativa con la cabeza MTP. El modelo base se recomienda con SGLang (`lmsysorg/sglang:dev-Ling-3.0-flash-VL`), aunque esta cuantizacion concreta es MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Ling-3.2-air MLX 3-bit | 124B totales / 5,5B activos | no disponible | MIT | Hugging Face (MLX) | 59,4 GB, Mean KL 0,103 |
| Xylolabs Ling-3.2-air MLX 4-bit | 124B / 5,5B | no disponible | MIT | Hugging Face (MLX) | 74,5 GB, Mean KL 0,041 |
| inclusionAI Ling-3.2-air (BF16) | 124B / 5,5B | no disponible | MIT | Hugging Face / ModelScope | Modelo base sin cuantizar |
| inclusionAI Ling-3.0-flash-VL | no disponible | no disponible | no disponible | Hugging Face | Predecesor multimodal |

## Limitaciones y advertencias

- La cuantizacion 3-bit degrada notablemente la fidelidad: Mean KL 0,103 frente a 0,041 en 4-bit y 0,014 en 8-bit; el top-1 en WikiText-2 cae al 85,41%. El autor la recomienda explicitamente solo para uso con memoria limitada.
- Riesgo de alucinacion: el modelo base tiene un 8,3% all-pass en Harvey LAB-AA antes del chequeo de alucinacion material y solo 0,8% despues, lo que indica una tasa alta de material inventado en tareas legales.
- Requiere `--trust-remote-code` para aplicar los clamps SwiGLU en las capas 34-41; sin ello el modelo puede producir resultados incorrectos.
- Idioma y contexto: no se dispone de informacion sobre idiomas soportados ni longitud de contexto; no asumir cobertura multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y los avisos de terceros deben revisarse en `LICENSE` y `NOTICE`.
- Esta cuantizacion es text-only, aunque el modelo base comparte arquitectura multimodal; no esperar capacidades de vision.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 59,4 GB es el dato fiable para planificacion de memoria.
- Solo es ejecutable con `mlx-lm` en Apple Silicon (o backend MLX CUDA experimental); no es directamente compatible con llama.cpp, vLLM ni Ollama.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit/blob/main/BENCHMARKS.md
- oMLX (decodificacion especulativa): https://github.com/jundot/omlx
- Repo Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- inclusionAI en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
