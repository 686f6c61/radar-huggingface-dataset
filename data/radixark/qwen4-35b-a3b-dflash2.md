# RadixArk/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) de decodificación especulativa publicado por RadixArk para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B dentro de SGLang. No es un modelo generativo autónomo: propone tokens en paralelo que el modelo objetivo verifica después, reduciendo el número de pasos de decodificación necesarios para producir la misma salida. Con 395.158.784 parámetros en BF16 y una arquitectura `DFlash2DraftModel` de 5 capas causales con atención GQA, su función es puramente de aceleración.

La relevancia de esta ficha es práctica: cuantifica cuánta aceleración cabe esperar de un draft DFlash2 sobre un objetivo MoE de 35B con 3B activos, medido como longitud de aceptación (AL, tokens de salida divididos entre pasos de verificación). En la evaluación publicada, con contexto de servicio de 40.960 tokens y concurrencia 64 sobre un GB300, el AL agrupado fue de 4,354 con temperatura 1,0 y 4,664 en modo greedy sobre 2.430 llamadas de seis datasets.

El checkpoint se distribuye como un único archivo Safetensors BF16 y requiere el modelo objetivo para el embedding, la cabeza de salida, el tokenizer y la plantilla de chat. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel`, 5 capas causales GQA (modelo borrador de decodificación especulativa) |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | no disponible (el modelo objetivo es MoE 35B-A3B; el borrador es denso) |
| Longitud de contexto | 1.048.576 posiciones configuradas (evaluado a 40.960 tokens de servicio) |
| Tipos de cuantizacion | BF16 únicamente (el objetivo se sirve en NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors (BF16, un solo archivo) |
| Hidden size | 2.048 |
| Cabezas de atención | 16 query heads, 2 KV heads |
| Ventana deslizante | 2.048 tokens |
| Anchura de verificación | 8 tokens (1 ancla + 7 propuestas) |
| Selector | Rank 256, top-k 16 |
| Capas auxiliares del objetivo | [19, 23, 27, 31, 35] |
| KV cache del borrador | 5.120 bytes por token en BF16 |
| Modelo objetivo | Qwen/Qwen4-35B-A3B, servido como RadixArk/Qwen4-35B-A3B-NVFP4 |
| Tamaño del repo | 1,6 GB |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas causales con atención de grupos de consulta (GQA) de 16 cabezas de consulta y 2 cabezas KV, tamaño oculto de 2.048 y ventana deslizante de 2.048 tokens. En cada paso propone 8 tokens (un ancla más 7 propuestas) que el modelo objetivo verifica en bloque mediante `--speculative-use-block-verification`. Un selector de rank 256 con top-k 16 decide qué propuestas se envían a verificación, y el borrador consume las activaciones de cinco capas auxiliares del objetivo (19, 23, 27, 31 y 35) para alinear su distribución con la del modelo grande.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; se trata de un modelo de destilación para decodificación especulativa, no de un modelo afinado por preferencias. La innovación técnica central es el mecanismo DFlash2 con verificación en bloque y selector de propuestas, que permite anchuras de verificación de 8 tokens manteniendo un KV cache de solo 5.120 bytes por token en BF16. La captura de las taps de Qwen4 requiere una compilación específica de SGLang (`radixark/sglang-day0-qwen4` en el commit `e5465283`).

## Capacidades

- Aceleración de decodificación especulativa: propone tokens en paralelo para verificación por el modelo objetivo Qwen4-35B-A3B.
- Verificación en bloque de 8 tokens por paso con selección top-k 16 sobre un selector de rank 256.
- Aprovechamiento de activaciones de capas intermedias del objetivo (19, 23, 27, 31, 35) para alinear propuestas.
- Funcionamiento con el objetivo cuantizado en NVFP4 manteniendo el borrador y su KV cache en BF16.
- Soporte de contexto largo: configuración de hasta 1.048.576 posiciones, aunque la calidad de aceptación solo se ha medido a 40.960 tokens.
- No genera texto de forma autónoma: no incluye embedding, cabeza de salida, tokenizer ni plantilla de chat.
- No soporta tool calling, agentes, visión ni audio por sí mismo; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B en SGLang con latencia reducida: desplegar el par objetivo NVFP4 más borrador DFlash2 con `--speculative-algorithm DFLASH` para recortar el número de pasos de decodificación en cargas interactivas.
- Razonamiento matemático en producción: con AL de 5,535 en GSM8K y 5,017 en MATH-500 a temperatura 1,0, el borrador es adecuado para pipelines que generan cadenas de razonamiento largas donde cada paso de verificación amortiza varias propuestas.
- Generación de código asistida: AL de 4,519 en HumanEval y 4,521 en MBPP, más 3,91 de media en 80 prompts de SPEED-Bench, lo que lo hace útil en asistentes de código con salidas de hasta 4.096 tokens.
- Despliegue de alta concurrencia: la configuración evaluada con concurrencia 64 y `--max-running-requests 64` demuestra que el borrador mantiene la aceptación bajo carga, apto para APIs multiinquilino.
- Chat multi-turno: aunque MT-Bench muestra el AL más bajo (2,785 a temperatura 1,0), sigue aportando aceleración en conversaciones con turnos cortos y contexto acumulado.
- Evaluación comparativa de técnicas de decodificación especulativa: usar el harness `benchmark` de SpecForge con este checkpoint como referencia reproducible para medir AL frente a otras propuestas.
- Contextos largos con ventana deslizante: el KV cache compacto (5.120 bytes/token) permite servir documentos extensos sin disparar el consumo de memoria del borrador.

## Benchmarks y rendimiento

Longitud de aceptación (AL = tokens de salida / pasos de verificación), medida con thinking activado, plantilla de chat por defecto, TP1 en GB300, objetivo NVFP4 en revisión `7d83fac3`, verificación en bloque, contexto de 40.960 tokens y concurrencia 64:

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Agrupado (6 datasets) | 2.430 | 4,354 | 4,664 |

En 80 prompts de código de SPEED-Bench (temperatura 1,0, top_p 0,95, salida máxima de 4.096 tokens, concurrencia 64, mismo objetivo y verificación en bloque) el AL fue de 3,91 de media sobre 5 ejecuciones, con rango de 3,88 a 3,94. El propio autor advierte que la longitud de aceptación mide comportamiento de decodificación, no calidad de respuesta ni throughput. No se han publicado resultados de benchmarks de calidad (MMLU, etc.) para este checkpoint en la información disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,8 GB para los 395 millones de parámetros en BF16, más el KV cache de 5.120 bytes por token (unos 210 MB para 40.960 tokens).
- VRAM del objetivo: el modelo Qwen4-35B-A3B en NVFP4 requiere hardware con soporte FP4; la evaluación se realizó en un GB300 con TP1.
- GPU recomendadas: GB300 (configuración validada por el autor); para el objetivo NVFP4 se necesita hardware Blackwell o posterior con soporte de FP4.
- GPU de consumo: el borrador por sí solo cabría en cualquier GPU con más de 2 GB, pero no es útil sin el objetivo de 35B, que no cabe en GPUs de consumo convencionales.
- Despliegue: exclusivamente SGLang con la compilación `radixark/sglang-day0-qwen4` (commit `e5465283`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Flags críticos: `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. Con el KV cache FP4 por defecto del objetivo, el borrador falla durante la captura de CUDA graphs.
- Latencia y throughput: no disponibles; el autor solo publica longitud de aceptación, no tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de otros borradores DFlash2 o de decodificación especulativa comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos conocidos del modelo frente a su objetivo:

| Modelo | Rol | Parametros | Contexto | Licencia | Formato |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Dflash2 | Borrador especulativo | 395 M | 1.048.576 configurados | no disponible | Safetensors BF16 |
| Qwen4-35B-A3B (objetivo) | Modelo generativo MoE | 35B totales / 3B activos | 1.048.576 | no disponible | NVFP4 en el despliegue evaluado |

Comparativas con otros borradores (EAGLE, Medusa u otras variantes DFlash) no disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Qwen4-35B-A3B no puede generar texto, tokenizar ni aplicar plantilla de chat.
- La calidad de aceptación solo está validada a 40.960 tokens de contexto; el autor advierte explícitamente que no se ha establecido el comportamiento a la longitud máxima configurada de 1.048.576.
- El AL depende fuertemente del harness y de la formulación de los prompts; otras herramientas de evaluación producen valores distintos para el mismo checkpoint.
- El AL más bajo se da en conversación multi-turno (MT-Bench, 2,785), por lo que la aceleración en chat es menor que en matemáticas o código.
- Requiere una compilación no estándar de SGLang y hardware con soporte FP4 para el objetivo; el KV cache del borrador debe permanecer en BF16.
- Licencia no declarada: no hay confirmación de permisos para uso comercial, lo que supone un riesgo para producción hasta que el autor la publique.
- Idiomas soportados no declarados; las capacidades multilingües dependen enteramente del modelo objetivo.
- Sesgos y riesgo de alucinación: no evaluados en la model card; al no generar contenido propio, hereda los del objetivo sin mitigación adicional documentada.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo en NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang: https://github.com/sgl-project/sglang
- Compilación SGLang con soporte Qwen4: https://github.com/radixark/sglang-day0-qwen4 (commit `e5465283`)
- SpecForge (harness de evaluación): https://github.com/sgl-project/SpecForge (commit `9d585d67`)
- Dataset AIME 2026 usado en la evaluación: https://huggingface.co/datasets/math-ai/aime26
