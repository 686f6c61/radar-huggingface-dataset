# oneiron-dev/Gemma-4-31B-it-SoloSpec-MLX

## Resumen

Gemma-4-31B-it-SoloSpec-MLX es un adaptador LoRA (formato PEFT, 218,8 MiB en BF16) desarrollado por oneiron-dev que acelera la inferencia del modelo base google/gemma-4-31B-it mediante decodificación especulativa de una sola pasada (SoloSpec, de NVIDIA Labs). El adaptador actúa como drafter: se activa únicamente en las filas de borrador y se desactiva en las filas de verificación dentro de una misma pasada de 5 filas, sin necesidad de cargar un segundo modelo en memoria.

Resuelve un problema concreto: en Apple Silicon con MLX, la generación autoregresiva de un modelo denso de 31B en 4 bits está limitada por el ancho de banda de memoria. SoloSpec permite proponer varios tokens por paso y verificarlos con el propio modelo objetivo, logrando un 1,22x de aceleración end-to-end (21,58 frente a 17,71 tok/s) y un 1,27x en decode (26,31 frente a 20,69 tok/s) sobre un Apple M4 Max.

Es relevante ahora porque, a fecha de 24 de diciembre de 2026, ni mlx-lm, ni llama.cpp, ni vLLM, ni SGLang ofrecen soporte de SoloSpec de una pasada para Gemma 4, por lo que el repositorio incluye un runner MLX temporal para Apple Silicon. El alcance es deliberadamente estrecho: un solo usuario, decodificación greedy, contexto fijo de 1008 tokens y texto únicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso; drafter de decodificacion especulativa SoloSpec aplicado a la proyeccion o_proj |
| Parametros totales | No disponible para el adaptador; el modelo base google/gemma-4-31B-it tiene 31B (segun su nombre) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1008 tokens (capacidad KV fija del runner incluido) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base objetivo se usa en 4 bits (mlx-community/gemma-4-31b-it-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); el modelo base en formato MLX cuantizado a 4 bits |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de 218,8 MiB en BF16 que modifica la proyección o_proj del modelo base Gemma 4 31B instruct. La innovación técnica es la aplicación de SoloSpec de NVIDIA Labs: en lugar de mantener un modelo drafter separado, el adaptador se activa para las filas de borrador y se desactiva para las filas de verificación dentro de una única pasada de 5 filas, aprovechando la visibilidad estándar de borrador. El resultado es que el modelo objetivo 4-bit genera propuestas y las verifica sin copias adicionales de matrices cuantizadas.

El runner utiliza `packed_v21` con las instrucciones MMA 8x8 de hardware de MLX (`mx.quantized_matmul`). Por ello, las salidas no son bit-idénticas al baseline M=1 sin adaptador: se auditan por márgenes (`exact_lossless=false`, `m1_zero_diff=true`, `tapped_equal=true`). En los 120 prompts de prueba (9.209 tokens emitidos distintos) se registraron 40 diferencias locales de casi empate (gap máximo de logits 0,3750 nats, por debajo del umbral de 0,50 nats), con 0 violaciones de gap, margen, rango, repetición o comparación plano-vs-stock. No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens empleados ni si hubo RLHF o DPO.

## Capacidades

- Aceleración de decodificación especulativa de una pasada para Gemma 4 31B en MLX sobre Apple Silicon (M4 Max).
- Generación de texto en modo greedy, hasta 64 tokens nuevos por respuesta en las pruebas realizadas.
- Reducción de la necesidad de memoria: 0 copias adicionales de matrices cuantizadas; pico de memoria MLX de 22.266.503.280 bytes (RSS de proceso 18.141.478.912 bytes) incluyendo el modelo 4-bit, el adaptador, 60 slabs KV donados y el runner.
- Integración con el runner MLX incluido en el repositorio (`infer_mlx.py`).
- Capacidades del modelo base (no verificadas en este adaptador): generación de texto instructivo, código y matemáticas, evaluadas en el panel de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K).
- No soporta: muestreo no greedy, múltiples usuarios simultáneos, entradas de visión, contextos largos, modo thinking ni tool calling en esta configuración.

## Casos de uso

- Aceleración de inferencia local en Mac con Apple Silicon: usar el adaptador junto con `mlx-community/gemma-4-31b-it-4bit` y el runner incluido para reducir la latencia de generación de texto en un 22% end-to-end en un M4 Max, sin cargar un segundo modelo drafter.
- Prototipado de decodificación especulativa en investigación: el adaptador sirve como referencia reproducible de SoloSpec aplicado a un modelo denso de 31B, útil para estudiar aceptación de borradores (1,527 tokens aceptados por ronda) y trade-offs de memoria.
- Evaluación de paridad numérica en cuantización 4-bit: el repositorio documenta una auditoría de márgenes con 40 casi-empates y umbral de 0,50 nats, aplicable como metodología para validar runners MLX frente a baselines M=1.
- Generación de texto en un único usuario y contexto corto (hasta 1008 tokens): tareas como resumen de fragmentos breves, clasificación o respuestas instructivas de hasta 64 tokens en local.
- Benchmarking de hardware Apple: el panel de 120 prompts (IFEval, HumanEval, GSM8K) permite medir throughput y speedup en distintos chips Apple Silicon, aunque el autor solo ha probado M4 Max.
- Integración futura en pipelines MLX: cuando mlx-lm incorpore SoloSpec nativo para Gemma 4, el adaptador podrá sustituir al runner temporal sin cambiar el modelo base ni el formato PEFT.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), decodificación especulativa greedy de un solo usuario en Apple M4 Max con MLX, panel retenido de 120 prompts (80 IFEval, 20 HumanEval, 20 GSM8K), hasta 64 tokens nuevos:

| Metrica | Valor |
|---|---|
| Throughput end-to-end (tok/s) | 21,58 |
| Speedup end-to-end vs decodificacion plana | 1,2187x |
| Throughput de decode (tok/s) | 26,31 |
| Speedup de decode vs decodificacion plana | 1,2712x |
| Tokens aceptados de media por ronda | 1,527 |

Baseline de comparación citado en la model card: 17,71 tok/s end-to-end y 20,69 tok/s en decode para Gemma 4 31B sin adaptador. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K como precisión) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el runner reporta un pico de 22.266.503.280 bytes de memoria MLX (RSS de proceso 18.141.478.912 bytes) con el modelo 4-bit, el adaptador de 218,8 MiB, 60 slabs KV y el runner. Se requiere un Mac con memoria unificada suficiente para ~22 GB de pico.
- GPU recomendadas: Apple M4 Max (único chip probado). No se han probado otros chips Apple Silicon.
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA; el adaptador es específico de MLX en Apple Silicon.
- Opciones de despliegue: runner MLX temporal incluido en el repositorio (`infer_mlx.py`). mlx-lm, llama.cpp, vLLM y SGLang no soportan SoloSpec de una pasada para Gemma 4 a fecha de 24 de diciembre de 2026.
- Latencia y throughput: 21,58 tok/s end-to-end y 26,31 tok/s en decode en M4 Max con batch 1 y greedy, excluyendo el cooldown entre chunks.
- Dependencias: descarga separada de `mlx-community/gemma-4-31b-it-4bit` (revisión 696d436c...) y verificación de `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-31B-it-SoloSpec-MLX | LoRA drafter SoloSpec sobre Gemma 4 31B | 31B base + 218,8 MiB adaptador | 1008 tokens (runner) | 21,58 tok/s E2E, 1,22x speedup en M4 Max | Apache-2.0 | Hugging Face (oneiron-dev) |
| oneiron-dev/gemma-4-31B-it-DFlash2-GGUF | Drafter GGUF separado para llama.cpp | 31B base + drafter GGUF | No disponible | No disponible (no es comparación head-to-head) | No disponible | Hugging Face (oneiron-dev) |
| google/gemma-4-31B-it | Modelo base instruct | 31B | No disponible | 17,71 tok/s E2E en M4 Max (4-bit MLX) | No disponible en la informacion | Hugging Face (google) |

## Limitaciones y advertencias

- Ámbito muy restringido: solo decodificación greedy, un único usuario (batch 1), contexto fijo de 1008 tokens y respuestas de hasta 64 tokens.
- No soporta muestreo no greedy, visión, modo thinking, tool calling ni contextos largos.
- Solo probado en Apple M4 Max; no hay datos para otros chips Apple Silicon ni para hardware NVIDIA.
- El adaptador está ligado a revisiones concretas del modelo base (google/gemma-4-31B-it rev. 842da3794eaa0b77d5f08bae87a17459d91ff475 y mlx-community/gemma-4-31b-it-4bit rev. 696d436c404745a59f30e4939a658162b0a9e57f) y no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Las salidas no son bit-idénticas al baseline sin adaptador (`exact_lossless=false`); existen 40 diferencias de casi-empate con gap máximo de 0,3750 nats, auditadas dentro de un umbral de 0,50 nats.
- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- El runner MLX es temporal; el autor recomienda migrar a soporte upstream cuando esté disponible.
- Idiomas: solo inglés.
- Riesgo de alucinación: no evaluado en la información disponible; el panel de pruebas mide throughput, no calidad factual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Gemma-4-31B-it-SoloSpec-MLX
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo base cuantizado 4-bit MLX: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Alternativa GGUF con drafter separado: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-GGUF
- SoloSpec (NVIDIA Labs): https://github.com/NVlabs/SoloSpec
- Metadatos de release: https://huggingface.co/oneiron-dev/Gemma-4-31B-it-SoloSpec-MLX/resolve/main/oneiron-release.json
