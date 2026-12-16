# TuanAnhHoangBui/super-nvfp4-w4a8

## Resumen

`TuanAnhHoangBui/super-nvfp4-w4a8` es un prototipo de investigación publicado en Hugging Face que implementa un esquema híbrido de cuantización para las capas MoE de NVIDIA Nemotron-3 Super 120B: pesos en formato NVFP4 (bloques de 16 elementos con escalas E4M3) y activaciones en FP8, pensado para ejecutarse en GPU Hopper (SM90, H200) mediante vLLM. No es un modelo entrenado desde cero, sino un checkpoint/plugin de cuantización derivado del checkpoint NVFP4 original de ModelOpt.

El problema que aborda es la ausencia en vLLM de una ruta MoE que combine pesos NVFP4 con activaciones FP8 en Hopper: Marlin W4A8 fue eliminado y el resolvedor de esquemas de Humming cae a W4A16 cuando se piden activaciones de 8 bits con group size 16. El autor construye esa ruta híbrida (prefill en FP8, decode en Marlin W4A16) para obtener la precisión de NVFP4 con parte de la velocidad de W4A8.

Su relevancia es limitada y el propio autor lo advierte: el estado es "research prototype" y recomienda usar el backend por defecto de vLLM (Humming W4A16). Frente a ese valor por defecto, la ganancia medida es de +11% en prefill puro, +6% en carga mixta y prácticamente nula en decode, con un ligero aumento del error de capa por las activaciones FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NVIDIA Nemotron-3 Super 120B; E512, top-22, H1024, I2688 en capa 1) |
| Parametros totales | 120B (modelo base Nemotron-3 Super) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A8 híbrido (pesos NVFP4 bloque 16 con escalas E4M3, activaciones FP8); decode en Marlin W4A16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | No especificado en la información disponible (checkpoint NVFP4 de ModelOpt) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: parte del checkpoint NVFP4 (W4A16) de Nemotron-3 Super 120B generado con ModelOpt y añade una ruta de ejecución híbrida para las capas MoE. La cuantización se define como `W[e,n,k] = G[e] · S[e,n,k/16] · e2m1(code)`, donde cada peso se reconstruye como un operando FP8 tensor-core mediante `W8 = fp8_rne(e2m1 · S_rel)`, con `S_rel = S / r` y `r[e,n]` una potencia de dos elegida por fila para que `6·max S/r ≤ 448`. El factor `B[e,n] = G·r` se aplica en el epílogo. El producto es exacto en fp16, de modo que el único error de peso añadido es un redondeo RNE.

El reparto de trabajo por fase es: prefill con la ruta FP8 personalizada y decode con Marlin W4A16 (el kernel W4A8 fusionado para decode, `cuda_ops.w4a8_small_gemm`, resultó numéricamente exacto pero limitado por ALU, unas 2× el tiempo de Marlin). Las capas no expertas del checkpoint NVFP4 son FP8 estáticas, frente a BF16 en la línea base MXFP4, lo que compensa el mayor coste de la capa MoE híbrida en prefill. También se documenta una variante para Nemotron-3 Lightning 30B (E128, top-6, H2688, I1856), donde el kernel MXFP4×FP8 de FlashInfer SM90 no es compatible porque requiere K/32 divisible por 4 y 1856/32 = 58.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Nemotron-3 Super 120B (no se documentan capacidades específicas en la información disponible).
- Aritmética básica: todas las variantes comparadas responden correctamente 8/8 sondas de QA aritmético.
- Razonamiento matemático evaluado con GSM8K 5-shot en modo greedy.
- Ejecución de capas MoE cuantizadas con pesos NVFP4 y activaciones FP8 en vLLM sobre Hopper.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación de kernels de cuantización en Hopper: sirve como banco de pruebas para medir rutas W4A8 sobre pesos NVFP4 en vLLM, comparando con Marlin W4A16 forzado y con el backend Humming por defecto.
- Evaluación de precisión de cuantización: permite cuantificar el impacto de las activaciones FP8 sobre un modelo de 120B mediante GSM8K y KL simétrica top-20 del primer token frente a Marlin A16 (0,015 en el híbrido frente a 0,021 en MXFP4).
- Servicio de inferencia en H200 con cargas de prefill largas: en escenarios de 8192 tokens de entrada y 64 peticiones, el prefill alcanza 22.278 tok/s totales frente a 20.038 del backend por defecto, lo que interesa en pipelines de resumen o RAG con prompts extensos.
- Cargas mixtas de 1024 entrada / 256 salida con 256 peticiones: el híbrido mide 11.644 tok/s frente a 10.954 del valor por defecto, útil para servicios conversacionales con prompts medios.
- Análisis de cuellos de botella con torch-profiler: las trazas por fase (`SERVE_PROFILE=1`) permiten separar el coste de la capa MoE (4,9 ms a 8192 tokens frente a 3,6 ms de MXFP4) del de las capas densas.
- Estudio de compresión de escalas en Marlin: el repo documenta que la compresión E5M3 de Marlin lleva a cero escalas fuera de rango (hasta 1,4 M bloques en la capa 3 de Lightning 30B), lo que sirve para diseñar evaluaciones a nivel de modelo que cubran ese efecto.
- No se recomienda su uso en producción: el autor indica explícitamente servir el checkpoint NVFP4 con `--moe-backend auto` (Humming W4A16).

## Benchmarks y rendimiento

Rendimiento de servicio completo, Super 120B, 1× H200, tok/s totales (vLLM 0.33, `max-num-batched-tokens 8192`, KV cache fp8, CUDA graphs activadas):

| Carga | Marlin W4A16 (forzado) | Humming W4A16 (defecto) | NVFP4 W4A8 híbrido | MXFP4 W4A8 (FlashInfer, ckpt BF16) |
|---|---:|---:|---:|---:|
| prefill (8192 in / 1 out, 64 req) | 14.697 | 20.038 | 22.278 (+11%) | 21.688 |
| mixta (1024 / 256, 256 req) | 9.362 | 10.954 | 11.644 (+6%) | 12.206 |
| decode (128 / 512, 128 concurrentes) | 3.275 | 3.353 | 3.398 (+1%) | 3.936 |
| batch 1 (512 / 256), TPOT ms | 6,41 | 6,43 | 6,49 | 8,19 |

vLLM main (nightly `c2cc003c`, 2026-11-25), mismo orden de filas: Marlin 14.800 / 9.393 / 3.257 / 454; Humming 19.565 / 10.632 / 3.285 / 450; plugin híbrido 21.973 / 11.245 / 3.302 / 445.

GSM8K (lm-eval-harness 0.4.9, 5-shot, greedy, 1319 preguntas, error estándar ≈ ±0,7):

| Super 120B | strict-match | flexible-extract |
|---|---:|---:|
| Marlin NVFP4 W4A16 (forzado, 0.33) | 92,80 | 93,40 |
| Humming NVFP4 W4A16 (defecto, main) | 91,96 | 93,18 |
| NVFP4 W4A8 híbrido (0.33) | 93,10 | 93,86 |
| MXFP4 W4A8 (0.33) | 92,27 | 92,95 |

| Lightning 30B (error estándar ≈ ±1,0) | strict-match | flexible-extract |
|---|---:|---:|
| Marlin NVFP4 W4A16 (forzado, 0.33) | 83,47 | 84,53 |
| Humming NVFP4 W4A16 (defecto, main) | 82,11 | 83,78 |
| NVFP4 W4A8 híbrido (0.33) | 82,49 | 84,15 |

Lightning 30B (E128, top-6, H2688, I1856), vLLM 0.33, tok/s totales, línea base Marlin forzado:

| Carga | Marlin W4A16 (forzado) | NVFP4 W4A8 híbrido | MXFP4 W4A8 |
|---|---:|---:|---:|
| prefill | 49.829 | 73.862 | no soportado |
| mixta | 27.279 | 37.236 | — |
| decode | 10.772 | 10.842 | — |
| batch 1 | 919 | 979 | — |

Frente al defecto Humming en vLLM main, el prefill FP8 de estilo híbrido en Lightning 30B solo mide +1% en prefill y +3% en mixta.

## Requisitos de hardware

- GPU objetivo: NVIDIA H200 (Hopper, SM90), 1 unidad para Super 120B según las pruebas publicadas.
- El kernel MXFP4×FP8 de FlashInfer SM90 exige K/32 divisible por 4; con I = 1856 (58 bloques) falla al cargar, lo que descarta esa ruta en Lightning 30B.
- VRAM estimada: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el prototipo está orientado a Hopper y no se documentan pruebas en otras arquitecturas.
- Opciones de despliegue: vLLM (0.33 y main) con `vllm serve` y `vllm bench serve`; backend MoE Marlin (`--moe-backend marlin`) o Humming (`--moe-backend auto`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia: batch 1 (512 / 256) con TPOT de 6,49 ms en el híbrido frente a 6,43 ms en Humming y 8,19 ms en MXFP4.
- Throughput: ver tabla de benchmarks; la dispersión entre ejecuciones es de unos pocos por ciento y las cifras son de ejecuciones únicas.

## Comparativa con modelos similares

| Variante sobre Nemotron-3 Super 120B | Formato | Prefill (tok/s) | Mixta (tok/s) | Decode (tok/s) | GSM8K strict-match | Notas |
|---|---|---:|---:|---:|---:|---|
| Marlin NVFP4 W4A16 (forzado) | NVFP4 W4A16 | 14.697 | 9.362 | 3.275 | 92,80 | No es el defecto en H200 |
| Humming NVFP4 W4A16 (defecto) | NVFP4 W4A16 | 20.038 | 10.954 | 3.353 | 91,96 | Recomendado por el autor |
| NVFP4 W4A8 híbrido (este repo) | NVFP4 W4A8 | 22.278 | 11.644 | 3.398 | 93,10 | +11% / +6% / +1% frente a Humming |
| MXFP4 W4A8 (FlashInfer) | MXFP4 W4A8 | 21.688 | 12.206 | 3.936 | 92,27 | Requiere ckpt BF16 |

En decode concurrente, MXFP4 W4A8 supera al híbrido (3.936 frente a 3.398 tok/s) porque sus escalas E8M0 son un simple desplazamiento de exponente, mientras que las escalas E4M3 de NVFP4 exigen multiplicación y redondeo RNE por peso.

## Limitaciones y advertencias

- Estado de prototipo de investigación: el autor recomienda explícitamente no usarlo en producción y servir el checkpoint NVFP4 con `--moe-backend auto`.
- Ganancia marginal: +11% en prefill puro, +6% en mixta y paridad en decode frente al backend por defecto de vLLM; las tablas anteriores del repo comparaban contra Marlin forzado, que no es el valor por defecto en H200.
- Precisión: las activaciones FP8 introducen un error de capa ligeramente superior (KL simétrica top-20 de 0,015 frente a Marlin A16).
- Decode limitado por ALU: el kernel W4A8 fusionado es numéricamente exacto pero tarda unas 2× lo que Marlin, por lo que el decode se delega a W4A16.
- Compresión de escalas de Marlin: la compresión E5M3 lleva a cero las escalas fuera de rango (hasta 1,4 M bloques en una capa de Lightning 30B), lo que afecta igual a Marlin A16 y al híbrido; las evaluaciones deben hacerse a nivel de modelo.
- Compatibilidad restringida: el kernel MXFP4×FP8 de FlashInfer SM90 no carga con I = 1856; la ruta está pensada para Hopper y no se documenta soporte en otras arquitecturas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; las únicas métricas de calidad son GSM8K y 8 sondas aritméticas.
- Cifras de rendimiento de ejecución única con dispersión de pocos puntos porcentuales; no son resultados repetidos ni promediados.

## Enlaces

- Hugging Face: https://huggingface.co/TuanAnhHoangBui/super-nvfp4-w4a8
- Repositorio de vLLM (backend de servicio citado): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
