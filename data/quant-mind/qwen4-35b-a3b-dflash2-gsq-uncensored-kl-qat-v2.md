# quant-mind/Qwen4-35B-A3B-Dflash2-GSQ-Uncensored-KL-QAT-v2

## Resumen

Qwen4-35B-A3B-Dflash2-GSQ-Uncensored-KL-QAT-v2 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por quant-mind como fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2. No genera texto por sí mismo: propone tokens que un modelo objetivo Qwen4-35B-A3B verifica, acelerando la inferencia del modelo grande. El checkpoint está destilado sobre un objetivo cuantizado en IQ3_S con ablación direccional aplicada en las capas 8 a 33, simulando durante el entrenamiento el redondeo NVFP4 que aplica el motor Granite.

La arquitectura procede del checkpoint original: 5 capas y 81 tensores en BF16 (395.158.784 parámetros según metadatos del Hub, 0,8 GB de repo), con bloques de 8 tokens (un ancla y 7 propuestas). No incluye embeddings, cabeza de salida ni tokenizador: los hereda del modelo objetivo. Su relevancia radica en que está entrenado específicamente sobre las features, logits y respuestas del objetivo descensurado, lo que mejora la aceptación frente al borrador original medido en el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificación especulativa (`DFlash2DraftModel`), 5 capas, bloques de 8 tokens (1 ancla + 7 propuestas) |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | No aplica (modelo borrador, no MoE) |
| Longitud de contexto | No disponible (la ventana la determina el modelo objetivo) |
| Tipos de cuantizacion | BF16 en el checkpoint; el motor Granite lo convierte a NVFP4 al construir el pack |
| Idiomas soportados | No disponible (los prompts de entrenamiento incluyen inglés y portugués) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo replica la configuración del checkpoint RadixArk: 5 capas y 81 tensores BF16, con un mecanismo de propuesta por bloques de 8 tokens. No contiene embedding, cabeza de salida ni tokenizador, ya que el objetivo Qwen4-35B-A3B los aporta. El borrador propone tokens y el objetivo los verifica, por lo que no decide lo que el objetivo responde o rechaza.

El entrenamiento partió de 10.433 prompts: 3.852 contextos extraídos de sesiones de agentes de código (esquemas y resultados de herramientas, en inglés y portugués, con secretos redactados), 2.432 de código, 3.806 de instrucciones generales y 343 de sondas de rechazo (`harmful_behaviors`). Todas las respuestas las generó el objetivo a temperatura 1,0, top-p 0,95 y top-k 20 (6,72M tokens). Se capturaron hidden states en las capas de tap 19, 23, 27, 31 y 35 más el último hidden state del objetivo (10.346 muestras, 16,08M tokens). La pérdida combinó KL soft-logit contra la distribución del objetivo y entropía cruzada suave para el selector. Se entrenó con SpecForge en modo offline (128 anclas, batch 1 con acumulación de 4 pasos, learning rate 3e-5 con 3 % de warmup, 3.879 pasos).

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa junto a un objetivo Qwen4-35B-A3B.
- Aceleración de inferencia en escenarios de código y agentes de código, dominios presentes en los datos de entrenamiento.
- Funcionamiento con el objetivo descensurado (ablación direccional en capas 8-33) y cuantización IQ3_S.
- Compatibilidad con modo thinking activado y desactivado del objetivo (aceptación medida de 0,61 sin thinking y 0,52 con thinking).
- No es un modelo autónomo: no genera texto ni responde prompts sin un objetivo Qwen4-35B-A3B.

## Casos de uso

- Servidores de agentes de código con Granite: desplegar el borrador junto al objetivo IQ3_S para elevar el throughput de generación en sesiones de agente con tool schemas y resultados de herramientas, el dominio principal de sus datos.
- Aceleración de modelos descensurados en producción: el borrador está destilado sobre el objetivo con ablación direccional, por lo que mantiene la aceptación cuando se usa una build sin censura del objetivo.
- Inferencia local en GPUs consumer: con el objetivo cuantizado IQ3_S y el borrador en NVFP4, el conjunto cabe en dos RTX 3090 y alcanza medias de 457,5 tok/s en el test del autor.
- Evaluación de contextos largos: la aceptación se mantiene en ventanas de 8k a 253k tokens, útil para tareas de revisión de repositorios o análisis de logs extensos.
- Benchmarking de decodificación especulativa: el checkpoint sirve como referencia de aceptación (0,61 sin thinking) para comparar motores de inferencia y configuraciones de cuantización.
- Despliegue en packs Granite: integrar el borrador en la sección `dflash2` de un pack para servidores que ya sirven Qwen4-35B-A3B con ese motor.

## Benchmarks y rendimiento

| Prueba | Borrador RadixArk | Este checkpoint (paso 3.500) |
|---|---:|---:|
| Longitud de aceptación (offline, SpecForge `simulated_acc_len`) | 2,435 | 3,214 |
| Top-1 (offline) | 0,424 | 0,524 |

| Contexto | RadixArk (tok/s) | Este checkpoint (tok/s) |
|---|---:|---:|
| 0 | 450,5 | 489,0 |
| 8k | 444,5 | 437,8 |
| 32k | 391,7 | 424,6 |
| 96k | 479,4 | 437,6 |
| 253k | 413,3 | 498,7 |
| Media | 435,9 | 457,5 |

El paso publicado (3.879) no tiene puntuación offline. Las pruebas en vivo se hicieron en Granite sobre dos RTX 3090 con el objetivo IQ3_S descensurado, thinking desactivado y temperatura 1,0; las dos columnas se midieron en días distintos y con pocas repeticiones por profundidad, por lo que filas individuales son ruidosas (dos de las cinco son más lentas). No se compararon otras cuantizaciones ni el modelo original.

## Requisitos de hardware

- VRAM del borrador: 0,8 GB en BF16 según el tamaño del repo; en NVFP4 (formato que aplica Granite) ocupa menos, aunque el autor no publica la cifra exacta.
- VRAM total: la determina el objetivo Qwen4-35B-A3B; en la prueba del autor, borrador más objetivo IQ3_S caben en dos RTX 3090 (48 GB combinados).
- GPU recomendadas: RTX 3090 en la configuración validada; el borrador en solitario cabe en cualquier GPU consumer, pero requiere el objetivo para generar.
- Despliegue: solo probado en Granite (`dflash2` del pack); no se ha validado en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: media de 457,5 tok/s en el objetivo IQ3_S descensurado en dos RTX 3090, con aceptación media de 0,61 (thinking off) y 0,52 (thinking on).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceptación offline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 395M | No disponible | 3,214 (paso 3.500) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | 2,435 | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (objetivo, no borrador) | 35B MoE (A3B) | No disponible | No aplica | No disponible | Hugging Face |

El único comparable directo es el checkpoint RadixArk, del que este deriva; no se conocen otros borradores DFlash 2 para Qwen4 en la información disponible.

## Limitaciones y advertencias

- No genera texto por sí mismo: requiere un objetivo Qwen4-35B-A3B y no decide las respuestas ni los rechazos.
- Solo se ha probado en Granite; el formato `DFlash2DraftModel` se mantiene, pero no hay validación en otros motores.
- Las ganancias se midieron únicamente contra el objetivo IQ3_S descensurado; no se evaluaron otras cuantizaciones ni el modelo original.
- El paso publicado (3.879) no tiene puntuación offline; las mediciones en vivo tienen ruido por pocas repeticiones y días distintos.
- Contexto máximo dependiente del objetivo y no especificado para el borrador.
- Idiomas no declarados; los datos de entrenamiento cubren inglés y portugués.
- Licencia Apache 2.0 con uso comercial permitido, según el autor.
- El checkpoint está afinado con sondas de rechazo y un objetivo sin censura; su comportamiento depende por completo de la build del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-GSQ-Uncensored-KL-QAT-v2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Granite: https://github.com/quantforge-br/granite
- SpecForge: https://github.com/sgl-project/SpecForge
