# XxACCOxX/Qwen4-distill-qwen3.5-9b

## Resumen

Qwen4-distill-qwen3.5-9b es un ajuste fino por destilación del modelo Qwen3.5-9B de 9.197 millones de parámetros, publicado por el usuario XxACCOxX. El objetivo declarado es corregir el pensamiento interminable y los bucles de repetición del modelo base mediante destilación on-policy desde un modelo profesor de mayor tamaño (Qwen4-35B-A3B-Uncensored-Heretic-v3 cuantizado en IQ4_XS) combinada con refuerzo por verificador en matemáticas y código.

El resultado principal es una reducción drástica de las respuestas sin terminar (GSM8K pasa de 22/200 sin acabar a 1/200, con precisión del 88,0 % al 96,5 %) y un pensamiento mucho más corto en conversación cotidiana (50-240 tokens frente a 900-4100 del original). El repositorio se distribuye principalmente en GGUF para llama.cpp, con cuantizaciones que van de Q8_0 (9,1 GB) a Q3_K_M (4,5 GB), además de pesos bf16 en safetensors y un motor llama.cpp parcheado para Windows con la opción `--think-guard`.

Es relevante porque demuestra una técnica práctica de destilación con profesor cuantizado y RL con verificador para eliminar patologías de razonamiento en modelos de 9B, manteniendo el conocimiento general sin cambios. La licencia es Apache-2.0, heredada de Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 32768` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M; bf16 en safetensors |
| Idiomas soportados | zh, en (chino simplificado y tradicional, ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors bf16 (carpeta `bf16/`) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen3.5-9B y aplica un proceso de destilación on-policy en 35 rondas. En cada ronda se generan 181 rollouts del estudiante que se puntúan con la distribución top-32 completa del profesor (divergencia KL inversa), enmascarando las decisiones de parada del cálculo de KL. El profesor es Qwen4-35B-A3B-Uncensored-Heretic-v3 en cuantización UD-IQ4_XS con un LoRA de seguimiento de escritura china (escala 3), evaluado con esfuerzo de razonamiento alto en matemáticas y bajo en el resto.

Además de la destilación, se aplica RL con verificador en matemáticas y KodCode (16 prompts × 4 muestras), con recompensa +1 para respuestas correctas, 0 para incorrectas y −1 para respuestas sin terminar, en bucle o sin respuesta. Posteriormente se hace SFT sobre respuestas verificadas del profesor (filtrando fugas de chino simplificado) y se remuestrean los puntos donde los rollouts fallidos empezaron a entrar en bucle. El checkpoint publicado corresponde a la ronda 36 (`r036`). Se probaron y descartaron parches solo en `lm_head` y autodestilación sobre respuestas filtradas propias porque degradaban bucles o código. Solo se entrenaron los pesos del modelo de lenguaje; la torre de visión y la cabeza MTP son las originales y no se evaluaron con este modelo.

## Capacidades

- Generación de texto conversacional en chino (simplificado y tradicional) e inglés.
- Razonamiento con modo pensamiento (etiquetas think) mucho más acotado que el modelo base: 50-240 tokens en chat cotidiano.
- Matemáticas: resolución de problemas tipo GSM8K con precisión del 96,5 % y muy pocas respuestas sin terminar.
- Generación de código: HumanEval del 94,5 % (Q8_0) y mejora en LiveCodeBench v6 con presupuesto de 12K tokens (17 % → 35 %).
- Capacidad de seguir instrucciones sobre el tipo de escritura china (simplificado/tradicional) gracias al LoRA del profesor, con alguna fuga residual.
- Integración con llama.cpp vía `llama-server` y `llama-cli`, con soporte de plantilla Jinja (`--jinja`) y endpoint compatible con OpenAI.
- Opción `--think-guard` (parche de ~50 líneas sobre llama.cpp) para impedir que la generación termine dentro del bloque de pensamiento.
- No incluye proyector de visión (mmproj): los GGUF son solo texto.

## Casos de uso

- Asistentes conversacionales en chino e inglés: el modelo piensa entre 50 y 240 tokens en chat cotidiano, lo que reduce latencia y coste frente al Qwen3.5-9B original (900-4100 tokens de pensamiento), manteniendo calidad en MMLU (80,4 %).
- Resolución de problemas matemáticos en producción: con GSM8K al 96,5 % y solo 1/200 respuestas sin terminar, es adecuado para pipelines de corrección automática de ejercicios donde las respuestas incompletas rompen el flujo.
- Generación de código asistida en IDE o CI: HumanEval del 94,5 % y soporte de plantilla Jinja permiten integrarlo en herramientas de autocompletado o revisión de código con llama-server.
- Despliegue en hardware modesto: las cuantizaciones Q4_K_M (5,4 GB) e IQ4_XS (5,0 GB) caben en GPUs de consumo de 8 GB, útiles para prototipos locales o entornos sin GPU dedicada.
- Razonamiento con presupuesto acotado: en LiveCodeBench v6 con 12K tokens de presupuesto mejora al modelo base (35 % frente a 17 %), por lo que encaja en escenarios donde el límite de tokens es estricto.
- Evaluación de técnicas de destilación: el repositorio incluye el motor parcheado, el patch de `think-guard` y los pesos bf16, lo que lo convierte en una referencia reproducible para investigar destilación on-policy con profesor cuantizado.
- Chat multilingüe chino-inglés con control de escritura: el LoRA del profesor permite seguir instrucciones de chino tradicional o simplificado, aunque con fugas ocasionales (3/80 en tradicional).

## Benchmarks y rendimiento

Datos publicados en la model card (configuración de despliegue: temperatura 0,6, presence penalty 1,5, think guard; cuantización Q8_0):

| Benchmark | Qwen3.5-9B | Este modelo |
|---|---:|---:|
| TMMLU+ (600) | 73,8 % | 74,2 % |
| MMLU (570, 10 por asignatura) | 80,4 % | 80,4 % |
| MMLU-Pro (280) | 53,9 % | 53,6 % |
| GSM8K (primeros 200) | 88,0 % (22 sin terminar) | 96,5 % (1 sin terminar) |
| HumanEval (164) | 95,7 % | 94,5 % |
| Matemáticas held-out (48) | 25 | 39 |
| KodCode held-out (48) | 23 | 28 |
| LiveCodeBench v6 easy+medium (63), presupuesto 32K | 88,9 % | 76,2 % |
| LiveCodeBench v6 completo (175), presupuesto 12K | 17 % | 35 % |

Por cuantización, la model card indica GSM8K 200 y HumanEval 164 para Q8_0 (96,5 % / 94,5 %), Q4_K_M (95,5 % / 92,7 %) y Q3_K_M (95,5 % / 93,9 %). Los benchmarks de conocimiento se ejecutaron con pensamiento desactivado y puntuando log-probabilidades de la letra; los de generación con pensamiento activado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q8_0 ~9,1 GB, Q6_K ~7,0 GB, Q5_K_M ~6,2 GB, Q4_K_M ~5,4 GB, IQ4_XS ~5,0 GB, Q3_K_M ~4,5 GB. Hay que sumar la caché KV para el contexto elegido (el ejemplo usa 32768 tokens).
- GPUs recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M o IQ4_XS; 12 GB o más para Q6_K y Q8_0. El motor incluido soporta GPUs NVIDIA sm75 a sm120 (Turing a Blackwell) con CUDA 13.3.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con Q4_K_M o IQ4_XS; en 12 GB con Q6_K; en 16 GB o más con Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server` / `llama-cli`, con `--jinja`, `-ngl 999`, `-fa on` y `--think-guard`), y los pesos bf16 de `bf16/` son cargables con transformers para cuantización o fine-tuning propio.
- Latencia y throughput: no disponible en la información proporcionada. El repositorio incluye binarios precompilados de llama.cpp para Windows x64 con CUDA 13.3 (AVX2 en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9,2B | No disponible | 88,0 % (22/200 sin terminar) | 95,7 % | Apache-2.0 | Pensamiento muy largo (900-4100 tokens en chat) |
| Qwen4-distill-qwen3.5-9b | 9,2B | No disponible (ejemplo a 32K) | 96,5 % (1/200 sin terminar) | 94,5 % | Apache-2.0 | Destilado con profesor 35B-A3B y RL con verificador |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B (MoE, A3B activos) | No disponible | No disponible | No disponible | No disponible | Profesor del proceso de destilación; sin datos de benchmarks en la información disponible |

La comparativa se limita al modelo base y al profesor, que son los únicos modelos mencionados en la información disponible. No hay datos de benchmarks del profesor ni de otros modelos de 9B comparables en el material proporcionado.

## Limitaciones y advertencias

- El profesor es un modelo sin censura (abliterated); el comportamiento de rechazo y seguridad del estudiante no se evaluó y puede diferir del Qwen3.5-9B original.
- El razonamiento largo en programación competitiva empeora: LiveCodeBench v6 easy+medium con presupuesto de 32K baja 13 puntos (88,9 % → 76,2 %). El modelo piensa mucho menos, lo que ayuda con presupuestos ajustados pero pierde en problemas difíciles sin límite de tokens.
- En chino tradicional, 3 de 80 prompts recibieron respuesta íntegramente en chino simplificado (frente a 1 del original).
- Con muestreo por defecto (presence penalty 0) siguen apareciendo bucles: 8 de 96 prompts held-out. Es necesario usar presence penalty 1,5.
- Con presence penalty 1,5 y sin think guard, unas 2 de 96 respuestas terminan dentro del pensamiento sin dar respuesta; el guard elimina este caso.
- Los GGUF son solo texto: no incluyen proyector de visión (mmproj). La torre de visión y la cabeza MTP originales no se evaluaron con este modelo.
- El motor parcheado con `--think-guard` solo se distribuye compilado para Windows x64 con CUDA 13.3; en otras plataformas hay que compilar llama.cpp aplicando el patch.
- El repositorio ocupa 60,1 GB e incluye binarios y runtime CUDA redistribuidos bajo la EULA de NVIDIA CUDA, además de llama.cpp bajo licencia MIT.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de conocimiento se midieron con pensamiento desactivado y log-probabilidades, no con generación libre.

## Enlaces

- Hugging Face: https://huggingface.co/XxACCOxX/Qwen4-distill-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp (motor incluido y parcheado): no se proporciona URL en la información disponible.
- Paper, blog o demo del autor: no disponible.
