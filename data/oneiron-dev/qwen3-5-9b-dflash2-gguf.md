# oneiron-dev/Qwen3.5-9B-DFlash2-GGUF

## Resumen

Qwen3.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev en formato GGUF y disenado para acelerar la inferencia de Qwen/Qwen3.5-9B en llama.cpp. No es un modelo generativo autonomo: se carga junto al modelo objetivo mediante `-md` y el tipo de especulacion `draft-dflash2`, y propone bloques de tokens en paralelo que el modelo objetivo verifica en una sola pasada. El autor reporta un aumento de throughput de 140,89 tok/s a 326,21 tok/s (2,315x) en una RTX 4090 con decodificacion greedy.

La arquitectura es un transformer ligero de 6 capas con `block_size=16`, 8 target taps y ventana deslizante de 4096 tokens, inicializado desde z-lab/Qwen3.5-9B-DFlash e incorporando convoluciones causales agrupadas y un selector de candidatos pairwise de bajo rango. Los pesos publicados suman 2.007.623.168 parametros, aunque el drafter comparte embeddings y `lm_head` con el modelo objetivo, por lo que el repositorio ocupa 26,2 GB entre todas las variantes.

Su relevancia practica es directa: permite acelerar Qwen3.5-9B en produccion sin parches al motor ni cambios en el cliente, con variantes cuantizadas que reducen el overhead de VRAM a unos 2,7 GB sobre el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft de 6 capas, `block_size=16`, 8 target taps, ventana deslizante 4096, convoluciones causales agrupadas |
| Parametros totales | 2.007.623.168 (metadatos del Hub; comparte embeddings y `lm_head` con el objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada (`-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix (cuerpo Q4_0 con codebooks y proyecciones en Q8_0) |
| Idiomas soportados | Ingles y japones (segun metadatos del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El drafter es un transformer de 6 capas que predice bloques de 16 tokens en paralelo para que el modelo objetivo los verifique. Incluye 8 target taps (acceso a representaciones intermedias del modelo objetivo), ventana deslizante de 4096 tokens, convoluciones causales agrupadas injertadas sobre el modelo base y un selector de candidatos pairwise de bajo rango con pesos atados. Las variantes `d2t` aplican VocaTrim, un recorte de vocabulario de llama.cpp que reduce la cabeza a 98K, 131K o 163K tokens.

El entrenamiento parte de z-lab/Qwen3.5-9B-DFlash (warm start) y usa rollouts on-policy en BF16 completo con alineacion causal estricta de contexto y destilacion KL dispersa top-64. El autor indica que el modelo se entreno para funcionar en llama.cpp upstream sin modificaciones. La profundidad de borrador `--spec-draft-n-max 12` se selecciono sobre un conjunto de desarrollo sintetico de 8 prompts disjunto del benchmark final.

## Capacidades

- Generacion de texto especulativa como drafter subordinado a Qwen3.5-9B; no genera de forma autonoma.
- Decodificacion especulativa por bloques paralelos (`block_size=16`) con verificacion en una pasada del modelo objetivo.
- Compatibilidad con muestreo no greedy mediante `--spec-draft-sampling probabilistic`.
- Integracion directa en llama-server y llama.cpp (`b12377` o superior) con `--spec-type draft-dflash2`.
- Variantes con recorte de vocabulario VocaTrim (`d2t-98K`, `d2t-131K`, `d2t-163K`) para reducir overhead de VRAM.
- Soporte de KV cache cuantizada (`q8_0`) en la configuracion de referencia.
- Capacidades multilingues heredadas del objetivo: ingles y japones.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Qwen3.5-9B con el drafter en llama-server reduce el tiempo por token de 140,89 a 326,21 tok/s en RTX 4090, lo que mejora la percepcion de fluidez en conversaciones multi-turno con `-c 4096`.
- Generacion de codigo en pipelines de CI/CD: la categoria coding alcanza 312,96 tok/s (2,220x frente a plain) con longitud de aceptacion 4,03, adecuado para autocompletado y generacion de parches en herramientas internas.
- Procesamiento de extraccion estructurada: la categoria extraction logra 386,48 tok/s (2,743x) y aceptacion 5,05, util para convertir documentos en JSON o campos tabulares con baja latencia.
- Razonamiento matematico asistido: la categoria math llega a 490,57 tok/s (3,484x) con aceptacion 6,52, el mejor caso del benchmark, apropiado para tutores o resolutores paso a paso.
- Despliegue en una sola GPU consumer: con Q4_K_M del objetivo y el drafter `d2t-131K`, el pico de VRAM es de 8306 MiB, por lo que cabe en una RTX 4090 de 24 GB con margen para KV cache.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia reproducible frente a `ngram-mod` (141,29 tok/s) y DFlash v1 (321,90 tok/s) en el mismo entorno.
- Asistentes de escritura y roleplay: writing alcanza 347,27 tok/s (2,467x) y roleplay 286,60 tok/s (2,033x), con aceptacion de 4,49 y 3,67 respectivamente.

## Benchmarks y rendimiento

Evaluacion held-out en RTX 4090 con llama.cpp upstream, run `NE-341-qwen35-9b-v4-colab-eval-r1`, sobre `question.jsonl` (80 prompts MT-Bench, greedy, un usuario, `-c 4096`, KV cache `q8_0`, orden A/B/B/A balanceado por categoria, dispersion A/A del 0,02%).

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs `ngram-mod` | vs DFlash v1 | Live acc. len | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos runs en frio) | 140,89 | baseline | — | — | — | — |
| `ngram-mod` | 141,29 | 1,003x | baseline | — | — | — |
| Anbeeld DFlash v1 `Q4_K_M` | 321,90 | 2,285x | — | baseline | 4,33 | — |
| DFlash2 Q8_0 (vocab completo) | 305,70 | 2,170x [2,035; 2,321] | 2,164x | 0,950x | 4,30 | 8436 |
| DFlash2 Q4_K_M (vocab completo) | 317,10 | 2,251x [2,109; 2,406] | 2,244x | 0,985x | 4,28 | 7762 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 320,08 | 2,272x [2,133; 2,426] | 2,265x | 0,994x | 4,18 | 8364 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 326,21 | 2,315x [2,171; 2,473] | 2,309x | 1,013x | 4,21 | 8306 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 315,88 | 2,242x [2,105; 2,395] | 2,236x | 0,981x | 4,23 | 8844 |
| DFlash2 Q8_0 VocaTrim d2t-131K | 314,06 | 2,229x [2,092; 2,381] | 2,223x | 0,976x | 4,24 | 8980 |
| DFlash2 Q8_0 VocaTrim d2t-163K | 313,18 | 2,223x [2,084; 2,377] | 2,216x | 0,973x | 4,26 | 9118 |

Desglose por categoria de `DFlash2 Q4_K_M VocaTrim d2t-131K`:

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 312,96 | 2,220x | 4,03 |
| extraction | 386,48 | 2,743x | 5,05 |
| humanities | 256,69 | 1,822x | 3,28 |
| math | 490,57 | 3,484x | 6,52 |
| reasoning | 349,60 | 2,480x | 4,52 |
| roleplay | 286,60 | 2,033x | 3,67 |
| stem | 283,88 | 2,015x | 3,64 |
| writing | 347,27 | 2,467x | 4,49 |

El autor reporta cero divergencias por encima de 0,50 de margen de logit en las 80 prompts (columna "Large-margin div" = 0 en todas las variantes). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico con objetivo `Qwen3.5-9B-Q4_K_M`, drafter ganador y KV cache `q8_0` a `-c 4096`: 8306 MiB; el objetivo solo consume 5578 MiB, por lo que el overhead del drafter es de 2728 MiB.
- VRAM pico segun variante de drafter: 7762 MiB (Q4_K_M vocab completo), 8306 MiB (Q4_K_M d2t-131K), 8364 MiB (Q4_0-mix d2t-131K), 8436 MiB (Q8_0 vocab completo), 8844 MiB (Q8_0 d2t-98K), 8980 MiB (Q8_0 d2t-131K), 9118 MiB (Q8_0 d2t-163K).
- GPU de referencia: RTX 4090. Cabe en GPU consumer de 24 GB con margen; no hay datos publicados para GPUs de menor VRAM.
- Despliegue: llama.cpp `b12377` o superior con `--spec-type draft-dflash2`; el autor no reporta soporte en vLLM, TGI ni Ollama.
- Throughput medido: 326,21 tok/s ponderados con un usuario en RTX 4090, greedy, `-c 4096` y `--spec-draft-n-max 12`.
- Configuracion de referencia: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2 Q4_K_M VocaTrim d2t-131K (este) | Draft especulativo | 2.007.623.168 | 4096 (eval) | 326,21 tok/s (2,315x) | Apache 2.0 | GGUF en HF |
| Anbeeld DFlash v1 Q4_K_M | Draft especulativo | no disponible | no disponible | 321,90 tok/s (2,285x) | no disponible | GGUF |
| `ngram-mod` | Draft basado en n-gramas | no aplica | no disponible | 141,29 tok/s (1,003x) | no disponible | Integrado en llama.cpp |
| Plain target (Qwen3.5-9B-Q4_K_M) | Modelo objetivo sin drafter | no disponible | 4096 (eval) | 140,89 tok/s | Apache 2.0 (base) | GGUF en HF |

## Limitaciones y advertencias

- Es un modelo borrador: no puede usarse de forma autonoma, requiere Qwen3.5-9B como modelo objetivo y llama.cpp `b12377` o superior.
- Los benchmarks publicados son del autor, con un unico entorno (RTX 4090), un usuario, greedy y 80 prompts; no hay validacion independiente.
- Solo se evaluo a `-c 4096`; el rendimiento con contextos mayores o con batching (`-np` > 1) no esta documentado.
- La decodificacion especulativa con muestreo no greedy requiere `--spec-draft-sampling probabilistic`; el comportamiento por defecto esta optimizado para greedy.
- El modelo base declara solo ingles y japones; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion y sesgos heredados del modelo objetivo Qwen3.5-9B; el drafter no los corrige, solo acelera.
- Las variantes VocaTrim limitan la cabeza a 98K, 131K o 163K tokens, lo que puede afectar a tokens raros fuera del vocabulario recortado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B y de z-lab/Qwen3.5-9B-DFlash.
- El repositorio ocupa 26,2 GB por incluir todas las variantes; en produccion solo se descarga el archivo necesario (entre 867 MB y 1,57 GB).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida (warm start): https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- GGUF del objetivo usado en la evaluacion: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
