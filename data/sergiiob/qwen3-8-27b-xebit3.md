# SergiioB/Qwen3.8-27B-XeBit3

## Resumen

Qwen3.8-27B-XeBit3 es una cuantización de precisión mixta (3,255 bits por peso) del modelo Qwen3.8-27B, publicada por el usuario SergiioB. El checkpoint emplea el esquema propietario XeBit3 (`xebit3_g16/1`, layout `xebit3_g16_v1`), que empaqueta pesos de 3 bits en enteros de 32 bits y aplica una rotación Hadamard (`HadAutoNoPerm`, semilla 101, bloque 128 o 64) antes del empaquetado para reducir el error de cuantización. Su objetivo es hacer viable la inferencia de un modelo de 27B en GPUs Intel Arc Xe2 (Battlemage) con 24-32 GB de VRAM.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible servir modelos de gran tamaño en hardware Intel consumer y profesional mediante kernels nativos para Level-Zero; por otro, documenta un ecosistema incipiente de herramientas (`xe-serve` y el plugin `vllm-hf-int4-g16-xpu`) que extienden vLLM al backend XPU con esquemas de cuantización no estándar. El autor reporta 145,6 tok/s en código y 109,2 tok/s en matemáticas con decodificación especulativa DFlash-2 sobre una única Arc Pro B70 a 230 W.

El checkpoint contiene los pesos completos del modelo base (27B lógicos) aunque el badge de Hugging Face muestre solo 6.098.117.872 parámetros, porque el Hub cuenta las formas elementales de los safetensors empaquetados. La licencia es Apache 2.0, heredada del modelo base. El contexto máximo configurable es de hasta 131.072 tokens, sujeto al presupuesto de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8, familia qwen3_5) con 64 capas |
| Parametros totales | 27B logicos (6.098.117.872 elementos en safetensors empaquetados) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 131.072 tokens (`--max-seq`); por defecto 32.768 |
| Tipos de cuantizacion | XeBit3 exclusivamente (3,255 bpw, grupo 16, empaquetado int32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados en int32 con manifiesto SHA-256) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer decoder-only de 64 capas. Esta publicación no entrena el modelo: aplica una cuantización post-entrenamiento de tipo GPTQ con un esquema propio denominado XeBit3. Los 496 lineales del decoder se almacenan a 3,255 bits por peso en grupos de 16, lo que ocupa 9,23 GiB de pesos y 14,45 GiB de asignación total en GPU con `max_seq=4096`, 16,20 GiB con 32.768 tokens y 17,67 GiB añadiendo el drafter DFlash-2.

La innovación técnica principal es la rotación Hadamard previa al empaquetado (`HadAutoNoPerm`, `had_seed=101`, `had_block=128` cuando la dimensión es múltiplo de 128, `64` en caso contrario), que redistribuye los valores atípicos y reduce el error de cuantización a 3 bits. El autor incluye un `tensor_sha256_manifest.json` con el hash de los 2.191 tensores (SHA-256 `9ff0a11b...`) y verificación bit-exacta de ida y vuelta en los 496 pares empaquetados. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO en esta publicación; esos detalles corresponden a la model card del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Generación de código: el autor reporta 145,6 tok/s en modo código sin thinking con DFlash-2 sobre una Arc Pro B70.
- Razonamiento matemático con modo thinking activado (109,2 tok/s en la misma configuración).
- Decodificación especulativa mediante el drafter DFlash-2 (checkpoint separado `Qwen3.8-27B-DFlash2-XeBit4`), que acelera la generación sin alterar la salida greedy (paridad `ndiff = 0`).
- API compatible con OpenAI (`/v1/chat/completions` con streaming) a través de `xe-serve` y de vLLM XPU.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no verificado aquí).
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o vídeo: no disponibles (el comando de vLLM desactiva explícitamente `image`, `audio` y `video`).

## Casos de uso

- Servicio de generación de código en estaciones de trabajo Intel Arc: con 9,23 GiB de pesos y 145,6 tok/s en modo código, un equipo con una Arc Pro B70 puede servir un asistente de programación local sin depender de la nube.
- Razonamiento matemático interactivo: el modo thinking con DFlash-2 alcanza 109,2 tok/s, adecuado para asistentes de resolución de problemas paso a paso en entornos educativos o de investigación.
- Despliegue en clústeres de GPUs Intel Arc Pro B60/B65/B70: el checkpoint está pensado para 24-32 GB de VRAM, lo que permite montar nodos de inferencia con hardware Intel a un coste inferior al de soluciones NVIDIA equivalentes.
- Sustitución de vLLM sobre CUDA por vLLM XPU: el plugin `vllm-hf-int4-g16-xpu` permite reutilizar la pila de vLLM (servidor OpenAI, batching continuo, `--max-num-seqs 96`) sobre GPUs Intel sin reescribir la integración.
- Evaluación de cuantizaciones de 3 bits: investigadores pueden usar el manifiesto SHA-256 y la verificación de ida y vuelta para auditar la integridad del empaquetado y medir la degradación de calidad (KL 0,065 en WT2, PPL 8,33).
- Prototipado de decodificación especulativa: el par XeBit3 + DFlash-2 sirve como banco de pruebas para estudiar el rendimiento de drafters especulativos en hardware XPU con presupuestos de VRAM ajustados.
- Atención al cliente o procesamiento de documentos largos: con contexto configurable hasta 131.072 tokens, se pueden manejar conversaciones multi-turno o documentos extensos, siempre que la VRAM lo permita (16,20 GiB a 32K).

## Benchmarks y rendimiento

Evaluación causal verdadera de 64 capas frente a BF16, según `xebit3_qwen38_64l_results.json`:

| Metrica | WT2 | Code |
|---|---|---|
| KL divergence | 0,06524 | 0,32447 |
| Perplejidad | 8,330 | 2,825 |
| Top-1 agreement | 89,43 % | 86,06 % |

Rendimiento en `xe-serve v0.2.0` sobre 1× Intel Arc Pro B70 (32 GB, 230 W, `T=1.0, p=0.95, k=20`, 512 tokens):

| Modo | Tokens/s |
|---|---|
| Serial (sin drafter) | 30,5 |
| Código (`--no-think`, + DFlash-2) | 145,6 |
| Matemáticas (thinking activo, + DFlash-2) | 109,2 |
| Explicación | 64,4 |

Paridad numérica: AOT (`bmg_g31`) frente a `--force-spirv` con `max_abs_diff = 0,00000000` sobre 248.320 logits; greedy `--dpas-m1` frente a `--dflash2` con `ndiff = 0`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,45 GiB con `max_seq=4096`, 16,20 GiB con 32.768 tokens, 17,67 GiB con 32K más DFlash-2. A 4K con reserva de 1 GiB se requieren 15,45 GiB, lo que deja el despliegue en el límite de una Arc Pro B50 de 16 GB.
- GPU recomendadas: Intel Arc Pro B60, B65 o B70 (24-32 GB) para máximo margen de KV cache. Verificado en 1× Arc Pro B70 (32 GB, `bmg_g31`).
- GPUs consumer: no se documenta compatibilidad con Arc consumer (A-series o B-series de escritorio); el autor solo menciona la familia Arc Pro.
- Opciones de despliegue: `xe-serve` v0.2.0+ (C++20, binario único, kernels AOT `bmg_g21`/`bmg_g31` y `.spv`) o vLLM XPU con el plugin `vllm-hf-int4-g16-xpu` v0.8.0+ dentro de `vllm/vllm-openai-xpu:v0.31.0`.
- Requisitos de sistema: Linux con runtime Intel GPU compute (`intel-level-zero-gpu`, `libze-dev`), `cmake >= 3.20`, `g++` con C++20 y permisos sobre `/dev/dri/renderD128` (grupos `render` y `video`).
- Latencia y throughput: 30,5 tok/s en serie; hasta 145,6 tok/s en código con DFlash-2 sobre una B70 a 230 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-XeBit3 | 27B | hasta 131.072 | XeBit3 (3,255 bpw) | Apache 2.0 | Intel Arc Xe2 (24-32 GB) |
| Qwen3.8-27B (BF16) | 27B | hasta 131.072 | BF16 | Apache 2.0 | GPU con 54+ GB |
| Cuantizaciones GPTQ/AWQ de 4 bits de Qwen3.8-27B | 27B | hasta 131.072 | GPTQ/AWQ INT4 | Apache 2.0 | NVIDIA/AMD con 16-24 GB |

No se dispone de datos de benchmarks comparativos con estas alternativas en la información proporcionada; la única comparación documentada es frente al propio BF16 en KL, perplejidad y Top-1.

## Limitaciones y advertencias

- Degradación de calidad medible: KL de 0,324 en código y 0,065 en WT2 frente a BF16, con Top-1 del 86,06 % y 89,43 % respectivamente. Para tareas sensibles a la precisión conviene validar contra el modelo completo.
- Dependencia de hardware muy específica: solo funciona con GPUs Intel Arc Xe2 (Battlemage) y kernels compilados para `bmg_g21`/`bmg_g31`. No es portable a NVIDIA, AMD ni a Arc de generaciones anteriores.
- Requiere software propietario del autor: `xe-serve` y el plugin de vLLM son proyectos personales con versiones mínimas exigidas (v0.2.0 y v0.8.0); no forman parte del ecosistema estándar de vLLM.
- El badge de tamaño de Hugging Face induce a error (6.098 millones de parámetros frente a 27B lógicos); hay que leer la model card antes de asumir el tamaño real.
- Contexto limitado por VRAM: aunque se anuncian hasta 131.072 tokens, a 32K ya se consumen 16,20 GiB, por lo que contextos largos exigen GPUs de 32 GB o recortar `--max-seq`.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe concreto sin probarlo.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos: no documentados en la información disponible; se heredan los del modelo Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías del autor y la dependencia de kernels propios implican asumir el mantenimiento del stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter especulativo: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Servidor `xe-serve`: https://github.com/SergiioB/xe-serve
- Plugin vLLM XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
