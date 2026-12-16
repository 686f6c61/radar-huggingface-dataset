# tsuza/Jinen-2B

## Resumen

Jinen-2B es un modelo de lenguaje bilingüe (japonés e inglés) de 1,97 mil millones de parámetros desarrollado por tsuza, construido sobre `tsuza/Jinen-2B-Base` y publicado como checkpoint final de instrucción, programación y function calling. Su rasgo diferencial es una arquitectura de transformer recurrente con mezcla de expertos (MoE) en la que la profundidad de ejecución se selecciona en tiempo de inferencia (`R ∈ {1, 2, 3}`, equivalentes a 8, 12 y 16 capas efectivas), con aproximadamente 0,32B de parámetros activos por pasada.

El modelo se entrenó desde cero con un presupuesto de investigación muy reducido: 11,76B de tokens de preentrenamiento y 15,18M de tokens de post-entrenamiento con múltiples profesores. Esto lo sitúa entre 850 y 2.380 veces por debajo de los modelos pequeños convencionales (Sarashina2.2, LFM2.5), por lo que su propósito declarado es estudiar refinamiento recurrente de profundidad, compresión de caché latente y dinámicas de post-entrenamiento multi-profesor, no la memorización de conocimiento del mundo.

Su relevancia práctica reside en la eficiencia: con solo 2,81 GiB de VRAM estable en una RTX 4090 (descargando la tabla Engram de 0,70B a RAM del host) y 363,7 tokens/s en modo residente en GPU, ofrece soporte de tool calling con esquema JSON, contexto de 32.768 tokens y una caché de secuencia de 158 MiB (`R=2`) o 204 MiB (`R=3`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer recurrente con mixture-of-experts (MoE), caché TALA-MLA + FoX y tabla de prefijos CausalEngram v2 |
| Parametros totales | 1,97B (1,97 mil millones) |
| Parametros activos | ~0,32B por pasada |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en `mixed_bf16`) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | `research-mixed-upstream-attribution` (etiquetada como `other`) |
| Formato de pesos | PyTorch (`jinen-2b.pt`, 3.957.493.164 bytes); tokenizer `tokenizer.json` (DH-MinGram-65k, vocabulario de 65.536) |

## Arquitectura y entrenamiento

Jinen-2B emplea un transformer recurrente ("looped transformer") en el que un bloque de capas se ejecuta repetidamente un número variable de veces en inferencia: `R=1` (8 capas efectivas), `R=2` (12 capas) y `R=3` (16 capas). Cada pasada activa aproximadamente 0,32B de parámetros mediante enrutamiento MoE. La atención usa TALA-MLA (atención multi-cabeza latente) combinada con FoX, lo que permite comprimir la caché de secuencia a 158,0 MiB en `R=2` y 204,0 MiB en `R=3` para 32.768 tokens. Además, incorpora una tabla de prefijos CausalEngram v2 de 0,699B de parámetros que puede mantenerse en GPU o descargarse a RAM del host.

El preentrenamiento consumió 11,76B de tokens brutos (coste declarado de 339,16 USD) y el post-entrenamiento 15,18M de tokens con múltiples profesores (10,06 USD), usando una combinación TIES con pesos [0,5, 0,5] y Open-MOPD. Los datasets de post-entrenamiento incluyen `tokyotech-llm/swallow-magpie-ultra-v0.1`, `Aratako/Synthetic-JP-Preference-Dataset-Qwen2.5_72B-191k`, `Aratako/Japanese-Creative-Writing-39.6k`, `lightblue/tagengo-gpt4`, `llm-jp/llm-jp-4.1-thinking-sft-data`, `allenai/tulu-3-sft-personas-instruction-following`, `Team-ACE/ToolACE`, `argilla/apigen-function-calling`, `OpenCoder-LLM/opc-sft-stage2` y `Aratako/Synthetic-JP-EN-Coding-Dataset-801k`. El post-entrenamiento reduce el solapamiento del router MoE en las vueltas 2-3 (de 0,688 a 0,566) y desbloquea una mejora de NLL de +0,0189 nats (IC 95% [+0,0126, +0,0232]) en la tercera pasada sobre el 10% de tokens de código y herramientas de mayor entropía.

## Capacidades

- Generación de texto en japonés e inglés con modo chat multi-turno.
- Razonamiento con profundidad de cómputo ajustable en inferencia (`R=1/2/3`), permitiendo más refinamiento en tareas complejas.
- Generación de código en Python y otros lenguajes (evaluado en HumanEval, JHumanEval y MBPP-Sanitized).
- Function calling con esquemas JSON y salida `<tool_call>`, evaluado en BFCL v3.
- Restricción de herramientas (tool restraint): tasa de falsos tool calls del 0,0% en el conjunto Frozen-64.
- Comprensión de contexto largo hasta 32.768 tokens, con NIAH bilingüe no visto evaluado en 4k/8k/16k/32k.
- Capacidades de escritura creativa en japonés (dataset de creative writing incluido en el entrenamiento).
- Despliegue con kernels Triton propios y modo de bajo consumo de VRAM mediante offload de la tabla Engram a CPU.

## Casos de uso

- Atención al cliente en japonés: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y una caché de secuencia de solo 158 MiB en `R=2`, lo que permite mantener sesiones largas en una única GPU consumer sin agotar memoria.
- Asistentes con function calling en producción: la salida `<tool_call>` con esquema JSON y la tasa de falsos positivos del 0,0% en restraint lo hacen adecuado para orquestación de herramientas donde una llamada espuria es costosa.
- Generación de código asistida en IDE o CI/CD: con HumanEval del 7,9% y JHumanEval del 4,9% en `R=2`, es viable para autocompletado y generación de fragmentos cortos en entornos con presupuesto de VRAM muy ajustado (2,81 GiB).
- Investigación en arquitecturas recurrentes: el checkpoint permite estudiar el efecto de la profundidad de bucle (`R=1/2/3`) sobre NLL y enrutamiento MoE sin reentrenar, gracias a la selección de profundidad en tiempo de inferencia.
- Procesamiento de documentos largos bilingües japonés-inglés: con NIAH del 100% a 4k y 8k y del 80% a 16k, es utilizable para extracción de información en contratos o informes de hasta 32k tokens.
- Despliegue en dispositivos con GPU de gama media: el modo `--offload-engram-to-cpu` reduce la VRAM estable a 2,81 GiB con 280,8 tokens/s, lo que permite servir el modelo en una RTX 4090 compartida o en GPUs de 8 GB.
- Evaluación de dinámicas de post-entrenamiento multi-profesor: el modelo documenta la fusión TIES y Open-MOPD, sirviendo como referencia reproducible para experimentos de destilación multi-profesor.

## Benchmarks y rendimiento

| Modelo (presupuesto de preentrenamiento) | BFCL v3 (500) | Google IFEval (541, estricto/laxo) | M-IFEval-Ja (172, estricto/laxo) | HumanEval (164) | JHumanEval (164) | MBPP-Sanitized (257) | Media de código | NIAH bilingüe no visto (4k/8k/16k/32k) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Jinen-2B-Base (0,012T) | — | — | — | 4,9% | — | — | — | 90 / 40 / 60 / 20% |
| Jinen-2B @ R=2 (0,012T) | 35,0% | 24,8% / 26,6% | 11,6% / 13,4% | 7,9% | 4,9% | 13,2% | 8,7% | 100 / 100 / 80 / 30% |
| Jinen-2B @ R=3 (0,012T) | 36,0% | 25,1% / 26,6% | 10,5% / 12,2% | 6,7% | 3,7% | 12,8% | 7,7% | 100 / 100 / 80 / 30% |
| Sarashina2.2-1B (10T+) | 20,0%* | 21,6% / 23,3% | 15,7% / 18,6% | 21,3% | 18,9% | 20,6% | 20,3% | 10 / 50 / N/A / N/A% |
| Sarashina2.2-3B (10T+) | 20,0%* | 33,8% / 37,5% | 19,2% / 25,0% | 48,8% | 42,1% | 37,4% | 42,7% | 100 / 100 / N/A / N/A% |
| LFM2.5-1.2B (28T) | 79,0% | 79,7% / 81,5% | 35,5% / 39,0% | 54,9% | 39,0% | 42,0% | 45,3% | 100 / 90 / 100 / 90% |

Desglose BFCL v3 en `R=3` (100 ítems por split, evaluador AST local): Simple 51,0%, Multiple 52,0%, Live Simple 22,0%, Live Multiple 14,0%, Irrelevance 41,0%. Sarashina2.2 obtiene 0% en los cuatro splits de llamada y 100% en Irrelevance, lo que explica su 20,0% global. Tool Restraint (Frozen-64): 10,9% en `R=2` y 14,1% en `R=3`, con 0,0% de falsos tool calls y 62,5% de aprobación en restraint. La decontaminación automática (`v5_leak_guard.py`) verificó `leak_count = 0` en los 58.003 episodios SFT+FTPO y las 640 tareas RLVR frente a los 8 conjuntos evaluados.

## Requisitos de hardware

- VRAM estimada: 2,81 GiB en régimen estable con la tabla Engram (0,699B) descargada a RAM del host; en modo residente en GPU el consumo es mayor (el modelo pesa ~3,96 GB en `mixed_bf16`).
- GPU recomendadas: RTX 4090 como plataforma de referencia declarada (363,7 tokens/s residente en GPU, 280,8 tokens/s con offload a CPU); GPUs consumer de 8 GB o más son viables con `--offload-engram-to-cpu`.
- Cabe en GPU consumer: sí, en RTX 4090 y previsiblemente en GPUs de 8-12 GB con offload; no se han publicado medidas para otras GPUs.
- Opciones de despliegue: inferencia propia con `minimal_infer.py` y kernels Triton del repositorio `tsuzakiii/jinen`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 363,7 tokens/s en modo residente en GPU y 280,8 tokens/s con offload de Engram a CPU, ambos sobre 1× RTX 4090.
- Caché de secuencia: 158,0 MiB (`R=2`) y 204,0 MiB (`R=3`) para 32.768 tokens con TALA-MLA + FoX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v3 | Media de código | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jinen-2B | 1,97B totales / ~0,32B activos | 32.768 | 35,0-36,0% | 7,7-8,7% | research-mixed-upstream-attribution | Hugging Face (`tsuza/Jinen-2B`) |
| Sarashina2.2-1B | ~1B | no disponible (NIAH hasta 8k) | 20,0% | 20,3% | no disponible | Hugging Face |
| Sarashina2.2-3B | ~3B | no disponible (NIAH hasta 8k) | 20,0% | 42,7% | no disponible | Hugging Face |
| LFM2.5-1.2B | ~1,2B | no disponible (NIAH hasta 32k) | 79,0% | 45,3% | no disponible | Hugging Face |

Jinen-2B supera a Sarashina2.2-1B y 3B en BFCL v3 y en NIAH a 4k/8k/16k, pero queda muy por detrás en código (media de 8,7% frente a 20,3-45,3%) y en IFEval frente a LFM2.5-1.2B. La comparación está condicionada por el presupuesto de preentrenamiento: 0,012T tokens frente a 10T+ de Sarashina2.2 y 28T de LFM2.5.

## Limitaciones y advertencias

- Presupuesto de preentrenamiento extremadamente bajo (11,76B tokens, entre 1/850 y 1/2.380 de modelos comparables): el conocimiento del mundo y el rendimiento en código son muy limitados (media de código 8,7%).
- Riesgo alto de alucinación en preguntas factuales por la escasez de datos de preentrenamiento.
- Contexto efectivo degradado más allá de 16k tokens: NIAH del 30% a 32k, pese a la ventana nominal de 32.768.
- Repetición ocasional de cláusulas en prompts abiertos en japonés; el autor recomienda `--repetition-penalty 1.06`.
- Licencia `research-mixed-upstream-attribution` (etiquetada como `other`): restricciones para uso comercial no detalladas; requiere revisar la atribución de los datasets upstream antes de cualquier despliegue productivo.
- Solo japonés e inglés; no hay soporte multilingüe más allá de esos dos idiomas.
- No se documentan integraciones con servidores de inferencia estándar (vLLM, TGI, llama.cpp) ni cuantizaciones GGUF publicadas.
- El checkpoint se publicó con 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- El modelo base satura en `R=2`; el beneficio de `R=3` solo se manifiesta tras el post-entrenamiento y se concentra en tokens de alta entropía.

## Enlaces

- Hugging Face: https://huggingface.co/tsuza/Jinen-2B
- Modelo base: https://huggingface.co/tsuza/Jinen-2B-Base
- Repositorio GitHub y kernels Triton: https://github.com/tsuzakiii/jinen
- Informe técnico (PDF): https://github.com/tsuzakiii/jinen/blob/main/paper/Jinen_Technical_Report.pdf
