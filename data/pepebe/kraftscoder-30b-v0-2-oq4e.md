# pepebe/KraftsCoder-30B-v0.2-oQ4e

## Resumen

KraftsCoder-30B-v0.2-oQ4e es un ajuste fino (post-training) orientado a programación y flujos agénticos del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario pepebe en Hugging Face. La propuesta no consiste en ampliar capacidades del modelo original, sino en mantener su nivel de inteligencia mientras se reduce de forma notable el número de tokens, llamadas a herramientas y tiempo de reloj necesarios para llegar a la respuesta correcta en tareas de código y agentes.

El artefacto distribuido es una cuantización genuina `oQ4e` de 4 bits generada con `oMLX 0.8.9` y empaquetada en formato MLX/safetensors para Apple Silicon. El modelo base tiene 52 capas densas y fue entrenado mediante LoRA SFT en BF16 sobre todas las capas, seguido de dos rondas de ORPO, con el identificador interno de build `v0.3.2-orpo-s035`. El repositorio ocupa 20,6 GB y está acompañado de un drafter destilado específico para decodificación especulativa DFlash2 (`pepebe/KraftsCoder-30B-v0.2-DFlash2-MLX-4bit`, 1,71 GB).

Su relevancia actual radica en que demuestra un patrón de optimización muy concreto para despliegues locales en Mac: recortar un 30-40 % de tokens y tiempo en evaluaciones agénticas sin degradar los benchmarks de inteligencia (LiveCodeBench, HumanEval, GSM8K). La licencia Apache 2.0 facilita el uso comercial, aunque el ecosistema de ejecución está restringido de facto a MLX y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, segun la model card), sin mezcla de expertos |
| Parametros totales | 30B nominales (recuento sin verificar segun la ficha de Hugging Face) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | Hasta 131.072 tokens evaluados en las pruebas de rendimiento |
| Tipos de cuantizacion | 4 bits `oQ4e` (cuantizacion nativa oMLX 0.8.9); el repo contiene unicamente esta variante |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `safetensors`) |
| Libreria de inferencia | MLX (oMLX 0.8.9) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tamano del repositorio | 20,6 GB |
| Modo de razonamiento | Etiquetas think con 4 niveles de esfuerzo: `low` (8), `medium` (32), `high` (256), `xhigh` (512, por defecto); no existe modo `off` |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B, un transformer denso de 52 capas. El entrenamiento de KraftsCoder v0.2 consistió en un SFT con LoRA aplicado a todas las capas en BF16, seguido de dos pasadas de ORPO (Odds Ratio Preference Optimization), una combinación de ajuste supervisado y optimización de preferencias sin modelo de recompensa separado. La cuantización `oQ4e` se realizó posteriormente con `oMLX 0.8.9` y no es un simple redondeo a 4 bits: la model card la describe como cuantización genuina dentro del ecosistema oMLX.

La innovación técnica más relevante no está en la arquitectura, que es la heredada del base, sino en la eficiencia de razonamiento y agentes. El objetivo declarado de diseño es "preservar la inteligencia completa del base pero llegar a la respuesta correcta significativamente más rápido y con muchos menos tokens y llamadas a herramientas". Para ello se acompaña de un drafter DFlash2 destilado específicamente contra los logits de v0.2 (destilación forward-KL Top-16), que habilita decodificación especulativa con `block_size=16`. El base emplea su propio drafter (`Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit`), de modo que las comparativas de velocidad son homogéneas en metodología.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`) mediante etiquetas think en la plantilla Jinja.
- Programación: resolución de problemas de código evaluada en LiveCodeBench (92,0 %) y HumanEval (97,6 %).
- Matemáticas: evaluación GSM8K con 97,0 %.
- Comportamiento agéntico: uso de herramientas y ejecución de tareas multi-paso, evaluado en el conjunto AE-01..05 con 5/5 tareas resueltas (26/26 subobjetivos).
- Eficiencia en agentes: menos llamadas a API y menos tokens por tarea que el modelo base en todos los niveles de esfuerzo evaluados.
- Decodificación especulativa con drafter DFlash2 dedicado y batching continuo en oMLX.
- Conversacional y `text-generation` como pipeline declarado.
- Capacidades multilingües: no disponible (no se declaran idiomas en la ficha).

## Casos de uso

- Asistentes de programación local en Mac: el modelo está pensado para ejecutarse con MLX sobre Apple Silicon; con 22-24 GB de memoria pico puede atender autocompletado y generación de código en un Mac Studio de 128 GB sin salir de la máquina.
- Agentes de resolución de incidencias en repositorios: la reducción del 31-42 % de tiempo y del 30-38 % de tokens en la evaluación agéntica lo hace adecuado para bucles de agente que inspeccionan ficheros, ejecutan tests y aplican parches, donde el coste dominante es el número de llamadas a herramientas.
- Generación de parches en pipelines de integración continua: al combinarse con un drafter DFlash2 y batching continuo (hasta 400 tok/s con batch 8), puede servir como backend de un servicio de revisión o generación de código con varios desarrolladores concurrentes.
- Refactorización asistida en contextos largos: con ventana de hasta 131k tokens y un coste de caché KV de aproximadamente 14 KB por token (solo +1,8 GB al pasar de 1k a 131k), es viable cargar un repositorio o un conjunto de ficheros extenso en una única pasada.
- Evaluación comparativa de eficiencia de razonamiento: útil como referencia para investigar cómo el ajuste con preferencias afecta al número de tokens de razonamiento necesarios, ya que la model card documenta de forma explícita la matriz de esfuerzo frente a precisión.
- Tutor de matemáticas y resolución de problemas paso a paso: con GSM8K al 97,0 % y modo de razonamiento largo (`high`/`xhigh`), puede emplearse en escenarios educativos donde se prioriza la corrección del resultado sobre la latencia.
- Prototipado de agentes con tool calling en entornos de desarrollo: permite iterar sobre el diseño de agentes sin coste de API, midiendo directamente el número de llamadas necesarias.

## Benchmarks y rendimiento

### Inteligencia (`oMLX 8/8`, batch_size=8, max_tokens=32768, esfuerzo `xhigh`)

| Benchmark | KraftsCoder v0.2 | Muse-Glimmer Base | Diferencia |
|---|---|---|---|
| Agregado | 1436/1564 (91,82 %) | 1441/1564 (92,14 %) | -0,32 pp |
| LiveCodeBench | 92,0 % | 92,0 % | empate |
| HumanEval | 97,6 % | 97,0 % | +0,6 pp |
| GSM8K | 97,0 % | 95,0 % | +2,0 pp |
| Tiempo total de benchmark | -9,6 % | referencia | mejora |

### Razonamiento y agentes por nivel de esfuerzo

| Esfuerzo | v0.2 DT-32 | Base DT-32 | v0.2 AE-01..05 | Base AE-01..05 | Delta AE (v0.2 vs base) |
|---|---|---|---|---|---|
| low (8) | 30/32 (344,9 s) | 31/32 (424,2 s) | 5/5 en 201,6 s · 691,6k tok · 43 llamadas | 5/5 en 243,7 s · 859,8k tok · 49 llamadas | -17,3 % tiempo · -19,6 % tokens · -12,2 % llamadas |
| medium (32) | 30/32 (532,0 s) | 30/32 (604,8 s) | 5/5 en 249,7 s · 873,3k tok · 52 llamadas | 5/5 en 335,4 s · 1,11M tok · 57 llamadas | -25,6 % tiempo · -21,5 % tokens · -8,8 % llamadas |
| high (256) | 32/32 (935,4 s) | 31/32 (1039,7 s) | 5/5 en 311,0 s · 997,6k tok · 57 llamadas | 5/5 en 450,6 s · 1,46M tok · 71 llamadas | -31,0 % tiempo · -31,5 % tokens · -19,7 % llamadas |
| xhigh (512) | 31/32 (1044,1 s) | 30/32 (1247,1 s) | 5/5 en 276,0 s · 977,9k tok · 57 llamadas | 5/5 en 477,1 s · 1,58M tok · 74 llamadas | -42,2 % tiempo · -38,0 % tokens · -23,0 % llamadas |

*Fallos DT-32:* v0.2 falla DT-14 y DT-25 en low, DT-14 y DT-17 en medium, ninguno en high, y DT-14 en xhigh. Base falla DT-14 en low, DT-14 y DT-17 en medium, DT-14 en high, y DT-13 y DT-14 en xhigh.

### Velocidad de decodificación (Mac Studio M5 Max 128 GB, TG 1024, DFlash2 block_size=16)

| Contexto (PP / TG 1024) | Base TG | v0.2 TG | Mejora | v0.2 PP TPS | v0.2 E2E | v0.2 memoria pico |
|---|---|---|---|---|---|---|
| PP 1024 | 118,2 tok/s | 140,6 tok/s | +19,0 % | 983,9 | 8,3 s | 22,3 GB |
| PP 4096 | 143,2 tok/s | 163,0 tok/s | +13,8 % | 1074,4 | 10,1 s | 22,5 GB |
| PP 8192 | 123,6 tok/s | 76,5 tok/s (valor atípico, una sola medida) | -38,1 % | 1063,1 | 21,1 s | 22,6 GB |
| PP 16384 | 150,2 tok/s | 181,8 tok/s | +21,0 % | 1041,9 | 21,4 s | 22,7 GB |
| PP 32768 | 165,9 tok/s | 192,2 tok/s (5,2 ms/tok) | +15,9 % | 1004,5 | 38,0 s | 22,9 GB |
| PP 65536 | 102,2 tok/s | 128,2 tok/s | +25,4 % | 962,5 | 76,1 s | 23,3 GB |
| PP 131072 | 79,2 tok/s | 80,8 tok/s | +2,0 % | 857,6 | 165,5 s | 24,1 GB |

### Batching continuo (PP 1024 / TG 1024)

| Batch | Base TG | v0.2 TG | Mejora | v0.2 E2E | Escalado v0.2 |
|---|---|---|---|---|---|
| 1x | 118,2 tok/s | 140,6 tok/s | +19,0 % | 8,3 s | 1,00x |
| 2x | 178,1 tok/s | 161,5 tok/s | -9,3 % | 14,6 s | 1,15x |
| 4x | 278,1 tok/s | 323,1 tok/s | +16,2 % | 16,5 s | 2,30x |
| 8x | 370,5 tok/s | 400,3 tok/s | +8,0 % | 28,0 s | 2,85x |

## Requisitos de hardware

- Memoria unificada: las medidas de la model card indican 22,3 GB de memoria pico con contexto de 1k y 24,1 GB con 131k (coste aproximado de caché KV: 14 KB/token, es decir, +1,8 GB entre ambos extremos).
- Plataforma objetivo: Apple Silicon con MLX; no se documenta soporte para CUDA ni otros backends en la información disponible.
- Hardware de referencia de las pruebas: Mac Studio M5 Max con 128 GB de memoria unificada. Cualquier Mac con al menos ~32 GB de memoria unificada debería poder cargar el modelo, aunque no hay mediciones publicadas en equipos inferiores.
- GPU de consumo (NVIDIA/AMD): no disponible; el artefacto está empaquetado en MLX y no se ofrecen pesos GGUF ni safetensors estándar para llama.cpp, vLLM o TGI.
- Decodificación especulativa: requiere el drafter `pepebe/KraftsCoder-30B-v0.2-DFlash2-MLX-4bit` (1,71 GB adicionales) para reproducir las cifras de TG publicadas.
- Opciones de despliegue: oMLX 0.8.9 (motor usado en todas las mediciones, con batching continuo); MLX como librería de bajo nivel. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: hasta 192,2 tok/s en decodificación de un único request con contexto de 32k y drafter DFlash2; 400,3 tok/s agregados con batch de 8 a contexto de 1k. La fase de prefill alcanza 1074,4 tok/s en la mejor medición (PP 4096) y desciende a 857,6 tok/s en 131k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento relativo |
|---|---|---|---|---|---|
| KraftsCoder-30B-v0.2-oQ4e (este) | 30B densos, 4 bits oQ4e | Hasta 131.072 tokens | Apache 2.0 | Safetensors MLX / oMLX | 91,82 % agregado (oMLX 8/8); +15-25 % TG sobre base con DFlash2 |
| Muse-Glimmer-1.5-30B (base) | 30B densos, 52 capas | Hasta 131.072 tokens | No disponible en la informacion | BF16 y variante oQ4e en MLX | 92,14 % agregado; referencia de velocidad |
| Muse-Glimmer-1.5-30B-oQ4e | 30B densos, 4 bits oQ4e | Hasta 131.072 tokens | No disponible en la informacion | Safetensors MLX / oMLX | Mismas cifras de inteligencia que el base; sin optimización agéntica |
| KraftsCoder-30B-v0.2-DFlash2-MLX-4bit | Drafter especulativo (1,71 GB) | No aplica | No disponible en la informacion | Safetensors MLX | Complemento, no alternativa: destilación Top-16 contra logits de v0.2 |

No se dispone de datos sobre otros modelos comparables de la misma categoría y mismo ecosistema en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está especializado en código y agentes; el agregado de inteligencia es ligeramente inferior al del base (-0,32 pp) y la mejora en LiveCodeBench es un empate, no una ganancia.
- En el nivel de esfuerzo `low` el modelo rinde peor que el base en DT-32 (30/32 frente a 31/32) y el mejor resultado global en DT-32 se obtiene en `high` (32/32), no en `xhigh` (31/32), por lo que el nivel de esfuerzo debe calibrarse por tarea en lugar de fijarse en el valor por defecto.
- La medición de PP 8192 muestra una caída del 38,1 % que el propio autor identifica como un valor atípico de una sola ejecución; conviene no tratarla como comportamiento estable.
- No se declaran idiomas soportados, por lo que no hay garantía documentada de calidad multilingüe fuera del inglés.
- Restricciones de despliegue: el artefacto es exclusivamente MLX; no hay conversiones a GGUF ni a safetensors estándar para vLLM, llama.cpp o TGI, lo que limita su uso a Apple Silicon.
- El recuento de parámetros figura en la ficha de Hugging Face como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Riesgo de alucinación en tareas de código y agentes no cuantificado: la model card solo reporta tasas de éxito en tareas cerradas y no analiza trazas de error.
- Sesgos: no se documenta ninguna evaluación de sesgos o de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que las obligaciones de atribución y la ausencia de restricciones adicionales se cumplen en el producto final, además de revisar las condiciones del modelo base.
- Los resultados de velocidad y precisión provienen de un único equipo (Mac Studio M5 Max de 128 GB) y de un pipeline concreto (oMLX 0.8.9 con drafter DFlash2); sin drafter las cifras de decodificación no serán reproducibles.
- El modelo requiere reconstruir la plantilla Jinja con los cuatro niveles de esfuerzo; no existe modo desactivado del razonamiento, lo que puede inflar el consumo de tokens en tareas triviales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pepebe/KraftsCoder-30B-v0.2-oQ4e
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2 para este modelo: https://huggingface.co/pepebe/KraftsCoder-30B-v0.2-DFlash2-MLX-4bit
- Paper, blog o repositorio adicional del runtime oMLX: no disponible en la informacion proporcionada.
