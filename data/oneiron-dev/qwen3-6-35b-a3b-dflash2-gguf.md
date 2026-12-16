# oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF

## Resumen

Qwen3.6-35B-A3B-DFlash2-GGUF es una coleccion de modelos borrador (draft models) cuantizados en formato GGUF para decodificacion especulativa sobre el modelo base Qwen/Qwen3.6-35B-A3B, un transformer MoE de 35B parametros totales y 3B activos. Lo publica el usuario oneiron-dev, que parte de la conversion original de incoai/Qwen3.6-35B-A3B-DFlash2 (licencia Apache 2.0) y aplica cuantizacion y, en algunas variantes, un recorte de vocabulario (VocaTrim, prefijo d2t).

El problema que resuelve es el coste de decodificacion autoregresiva del modelo objetivo: el borrador propone hasta 7 tokens en paralelo (block_size=8) que el modelo objetivo verifica en una sola pasada. Segun los datos del autor, en una RTX 4090 con llama.cpp upstream y el objetivo Qwen3.6-35B-A3B-UD-IQ4_XS, la variante Q4_0_D2 alcanza 349,28 tok/s frente a 191,86 tok/s del objetivo sin borrador (1,821x), con una longitud aceptada media de 4,28 tokens y 18.722 MiB de VRAM pico.

Es relevante porque permite acelerar la inferencia local de un MoE de 35B en una GPU de consumo sin modificar el motor ni el cliente: basta cargar el borrador con `-md` y activar `--spec-type draft-dflash2` en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash2 sobre transformer MoE (block_size=8, 6 capas de ventana deslizante, 8 taps del objetivo) |
| Parametros totales | 660.534.784 (metadatos del Hub para los pesos del borrador) |
| Parametros activos | No disponible (el modelo base Qwen3.6-35B-A3B es MoE con 3B activos; el borrador no declara activos) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2; cabezas VocaTrim d2t-65K y d2t-98K en Q8_0 o Q4_0; selector y convolucion causal en F16 en la variante Q4_0_D2 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador DFlash2 es un modelo auxiliar de decodificacion especulativa disenado para el objetivo Qwen3.6-35B-A3B. Segun la model card, emplea bloques de 8 tokens, 6 capas de ventana deslizante y 8 taps de capas del modelo objetivo, con proyecciones de selector y convolucion causal. La conversion a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp upstream, preservando los taps de capas objetivo con indexacion 1-based, las secciones de dimension M-RoPE y los metadatos del tokenizador objetivo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las innovaciones destacables son la propuesta paralela de 7 tokens por paso, el recorte de vocabulario VocaTrim (cabezas d2t de 65.536 y 98.304 tokens) para reducir el coste de la cabeza de salida, y la compatibilidad directa con llama.cpp upstream mediante `--spec-type draft-dflash2` sin parches del motor.

## Capacidades

- Generacion de texto como borrador especulativo: propone hasta 7 tokens en paralelo que el modelo objetivo verifica en una sola pasada.
- Aceleracion de decodificacion en llama.cpp con `--spec-type draft-dflash2` y carga del borrador con `-md`.
- Compatibilidad con cualquier GGUF de Qwen3.6-35B-A3B como objetivo (el ejemplo usa Qwen3.6-35B-A3B-UD-IQ4_XS).
- Soporte de muestreo no greedy: modo greedy (`--spec-draft-sampling greedy`) y probabilistico (`--spec-draft-sampling probabilistic`).
- Integracion con `llama-server` y endpoints compatibles, con soporte de plantillas Jinja (`--jinja`).
- Capacidades multilingues: solo ingles declarado.
- No es un modelo de proposito general: no genera respuestas finales por si mismo, sino candidatos para el objetivo.

## Casos de uso

- Aceleracion de inferencia local de Qwen3.6-35B-A3B en GPU de consumo: cargar el borrador Q4_0_D2 junto al objetivo UD-IQ4_XS en una RTX 4090 con `-ngl 99 -ngld 99 -fa on` y KV cache q8_0, logrando 349,28 tok/s frente a 191,86 tok/s (1,821x) con 18.722 MiB de VRAM pico.
- Servicio de chat de baja latencia con llama-server: lanzar `llama-server` con `-md` y `--spec-type draft-dflash2 --spec-draft-n-max 7`, exponiendo un endpoint compatible con clientes existentes sin cambios en el cliente.
- Generacion de codigo asistida: la categoria coding alcanza 386,54 tok/s (2,015x) con longitud aceptada de 4,78 tokens, adecuada para autocompletado y generacion de codigo en IDE.
- Extraccion estructurada de datos: la categoria extraction logra 408,70 tok/s (2,134x) y 5,11 tokens aceptados, util para pipelines de extraccion de entidades o JSON.
- Razonamiento matematico por lotes: la categoria math alcanza 448,83 tok/s (2,338x) y 5,68 tokens aceptados, el mejor caso del benchmark, apropiado para evaluaciones y generacion de soluciones.
- Despliegue con muestreo no greedy: con T=1,0, top_p=0,95 y top_k=20, el modo probabilistico rinde 333,18 tok/s (1,736x) y el greedy 339,41 tok/s (1,769x), util para chat creativo con temperatura.
- Reduccion de huella en entornos con VRAM ajustada: las variantes VocaTrim d2t-65K y d2t-98K recortan el vocabulario de la cabeza; d2t-98K Q4_0 alcanza 352,06 tok/s (1,835x) con 4,06 tokens aceptados y 18.958 MiB pico.
- Evaluacion comparativa de decodificacion especulativa: el repositorio incluye el protocolo A/B/B/A con dos baselines en frio y dispersion del 0,23%, replicable para validar aceleraciones en otros objetivos.

## Benchmarks y rendimiento

Los datos provienen de la model card, medidos en la ejecucion NE-435-qwen36-35b-a3b-dflash2-eval-r2 sobre 80 prompts de MT-Bench (question.jsonl), decodificacion greedy, un solo usuario, KV cache q8_0, en RTX 4090 con llama.cpp upstream.

| Brazo | Tok/s ponderado | vs Plain (IC bootstrap) | vs ngram-mod | Long. aceptada | VRAM pico (MiB) | Divergencias del borrador |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo sin borrador (dos ejecuciones en frio) | 191,86 | baseline | — | — | — | — |
| ngram-mod | 190,29 | 0,992x | baseline | — | — | — |
| Q8_0 de la comunidad (aminya) | 347,73 | 1,812x | — | 4,31 | — | — |
| DFlash2 Q8_0 (vocabulario completo) | 345,72 | 1,802x [1,710; 1,901] | 1,817x | 4,31 | 18.780 | 0 |
| DFlash2 Q4_K_M (vocabulario completo) | 348,09 | 1,814x [1,719; 1,916] | 1,829x | 4,27 | 18.538 | 0 |
| DFlash2 Q4_0-mix (vocabulario completo) | 349,02 | 1,819x [1,724; 1,922] | 1,834x | 4,28 | 18.596 | 0 |
| DFlash2 Q4_0_D2 (vocabulario completo, selector+conv F16) | 349,28 | 1,821x [1,724; 1,924] | 1,835x | 4,28 | 18.722 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 342,95 | 1,788x [1,700; 1,881] | 1,802x | 3,96 | 18.922 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q8_0 | 348,92 | 1,819x [1,731; 1,912] | 1,834x | 4,06 | 19.054 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 343,97 | 1,793x [1,706; 1,886] | 1,808x | 3,94 | 18.858 | 1 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 352,06 | 1,835x [1,747; 1,927] | 1,850x | 4,06 | 18.958 | 1 |

Desglose por categoria de DFlash2 Q4_0_D2 (vocabulario completo, selector+conv F16):

| Categoria | Tok/s ponderado | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| coding | 386,54 | 2,015x | 4,78 |
| extraction | 408,70 | 2,134x | 5,11 |
| humanities | 280,20 | 1,460x | 3,37 |
| math | 448,83 | 2,338x | 5,68 |
| reasoning | 368,93 | 1,921x | 4,53 |
| roleplay | 280,69 | 1,464x | 3,39 |
| stem | 338,99 | 1,768x | 4,12 |
| writing | 355,77 | 1,854x | 4,38 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts):

| Modo | Tok/s | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| Objetivo sin borrador | 191,90 | baseline | — |
| Borrador greedy | 339,41 | 1,769x | 4,16 |
| Borrador probabilistico | 333,18 | 1,736x | 4,08 |

VRAM pico con objetivo Qwen3.6-35B-A3B-UD-IQ4_XS, borrador ganador y KV cache q8_0: 18.722 MiB (objetivo solo: 17.134 MiB; sobrecoste del borrador: 1.588 MiB).

## Requisitos de hardware

- VRAM estimada: 18.722 MiB pico con objetivo UD-IQ4_XS, borrador Q4_0_D2 y KV cache q8_0; el objetivo solo consume 17.134 MiB y el borrador anade 1.588 MiB.
- GPU recomendadas: RTX 4090 (medido); cualquier GPU con al menos ~19 GiB de VRAM libre para el objetivo IQ4_XS. Para objetivos en cuantizaciones mayores o contexto mas largo, se requiere mas VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con el objetivo en IQ4_XS y contexto moderado (el ejemplo usa `-c 4096`). No cabe en GPUs de 16 GB o menos con este objetivo.
- Opciones de despliegue: llama.cpp upstream con `llama-server` o `llama-cli`, usando `-md` para el borrador y `--spec-type draft-dflash2`; requiere una version de llama.cpp que soporte ese tipo de especulacion.
- Latencia y throughput: 349,28 tok/s en RTX 4090 con MT-Bench 80 y decodificacion greedy; 333-339 tok/s con muestreo no greedy; 280-449 tok/s segun categoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-DFlash2-GGUF (este, Q4_0_D2) | 660,5M (borrador) | No disponible | 349,28 (1,821x sobre objetivo) | Apache 2.0 | Hugging Face, GGUF |
| aminya/Qwen3.6-35B-A3B-DFlash2-GGUF (Q8_0) | No disponible | No disponible | 347,73 (1,812x) | No disponible | Hugging Face, GGUF |
| incoai/Qwen3.6-35B-A3B-DFlash2 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (origen de la conversion) |
| ngram-mod (borrador n-grama de llama.cpp) | No aplica | No disponible | 190,29 (0,992x) | No disponible | Integrado en llama.cpp |

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo de proposito general: no debe usarse solo para generar respuestas finales; requiere el objetivo Qwen3.6-35B-A3B cargado en llama.cpp.
- Requiere una version de llama.cpp con soporte de `--spec-type draft-dflash2`; versiones anteriores no lo reconocen.
- Solo declara ingles como idioma; el rendimiento en otros idiomas no esta documentado.
- La aceleracion depende de la categoria: va de 1,460x en humanities y 1,464x en roleplay a 2,338x en math; en tareas creativas el beneficio es menor.
- Las variantes VocaTrim con cabeza Q4_0 registran 1 divergencia especifica del borrador en el benchmark, frente a 0 en las variantes de vocabulario completo.
- El recorte de vocabulario (d2t-65K y d2t-98K) reduce la longitud aceptada (3,94-4,06 frente a 4,28) y puede limitar la cobertura de tokens raros.
- El muestreo probabilistico rinde algo menos que el greedy (333,18 frente a 339,41 tok/s) y reduce la longitud aceptada (4,08 frente a 4,16).
- Los benchmarks son de un unico entorno (RTX 4090, llama.cpp upstream, MT-Bench 80, un usuario); el rendimiento en otros hardware, contextos largos o cargas concurrentes no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B tiene sus propias condiciones que deben revisarse por separado.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo DFlash2 original: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- GGUF del objetivo (ejemplo): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- GGUF DFlash2 de la comunidad: https://huggingface.co/aminya/Qwen3.6-35B-A3B-DFlash2-GGUF
