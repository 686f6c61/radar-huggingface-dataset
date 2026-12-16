# oneiron-dev/Qwen3.5-2B-DFlash2-GGUF

## Resumen

Qwen3.5-2B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, empaquetado en formato GGUF para su uso con llama.cpp. Lo publica el usuario oneiron-dev y se deriva por fine-tuning de rasyosef/Qwen3.5-2B-DFlash2, que a su vez parte de Qwen/Qwen3.5-2B. Su funcion no es generar respuestas de forma autonoma, sino acelerar la inferencia del modelo objetivo Qwen3.5-2B mediante borrador de bloques en paralelo (parallel block drafting) con un tamano de bloque de 8 tokens.

El modelo emplea 4 capas y 6 taps sobre el modelo objetivo, con un total de 488.526.848 parametros en los pesos. En la evaluacion publicada por el autor sobre RTX 4090 con llama.cpp, eleva el rendimiento de 379,29 tok/s (objetivo solo) a 569,85 tok/s, una mejora de 1,503x, con un pico de VRAM de 3086 MiB. Es relevante porque permite acelerar la decodificacion de un modelo de 2B en GPU de consumo sin parches al motor ni cambios en el cliente, usando unicamente las opciones `-md` y `--spec-type draft-dflash2` de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas como draft model para decodificacion especulativa (DFlash2, block_size=8, 6 target taps) |
| Parametros totales | 488.526.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix (cuerpo Q4_0 con selector y proyecciones de convolucion en Q8_0); cabezas d2t en Q4_0 |
| Idiomas soportados | ingles y japones (segun la model card; los tags del Hub solo listan ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un draft model especializado para decodificacion especulativa con la variante DFlash2 de llama.cpp. Consta de 4 capas y realiza borrador de bloques en paralelo con `block_size=8`, apoyandose en 6 taps del modelo objetivo. Se inicializa (warm-start) a partir de rasyosef/Qwen3.5-2B-DFlash2 y se entrena sobre rollouts on-policy en BF16 completo, con alineacion causal estricta del contexto y destilacion mediante KL dispersa top-64 mas un selector de candidatos por pares (pairwise candidate-selector distillation).

La distribucion publicada combina el cuerpo cuantizado en Q4_0-mix (con selector y proyecciones de convolucion causal en Q8_0) y cabezas de borrador d2t recortadas con VocaTrim en Q4_0. El modelo comparte embeddings de entrada con el objetivo y, segun la variante, tambien `lm_head`. Se ofrecen variantes con vocabulario completo (Q8_0, Q4_K_M, Q4_0-mix) y variantes con cabeza d2t de 65536 o 98304 tokens.

## Capacidades

- Borrador de tokens para decodificacion especulativa en paralelo sobre Qwen3.5-2B en llama.cpp.
- Compatible con el motor estandar de llama.cpp mediante `--spec-type draft-dflash2`; no requiere parches ni cambios en el cliente.
- Soporte de muestreo greedy por defecto y muestreo probabilistico con `--spec-draft-sampling probabilistic`.
- Longitud de aceptacion en vivo de 3,00 tokens con profundidad de borrador `--spec-draft-n-max 7`.
- Capacidad multilingue heredada del modelo objetivo (ingles y japones segun la model card).
- No es un modelo generativo autonomo: su proposito es acelerar al objetivo, no responder por si mismo.

## Casos de uso

- Servicio de inferencia local en GPU de consumo: desplegar Qwen3.5-2B-Q4_K_M con este borrador en una RTX 4090 permite pasar de 379,29 a 569,85 tok/s con 3086 MiB de pico de VRAM, adecuado para asistentes personales o prototipos en una sola GPU.
- Generacion de codigo interactiva: la categoria coding alcanza 606,28 tok/s (1,575x frente a plano) con longitud de aceptacion de 3,22, lo que reduce la latencia percibida en autocompletado y chat de programacion.
- Extraccion de informacion estructurada: la categoria extraction logra 674,68 tok/s (1,758x) con aceptacion de 3,66, util para pipelines que convierten texto en JSON o campos tabulares en lote.
- Razonamiento matematico: la categoria math alcanza 871,34 tok/s (2,384x) con aceptacion de 4,87, el mejor caso del borrador, adecuado para tutoria o resolucion de problemas paso a paso.
- Evaluacion y benchmarking de modelos: al acelerar la generacion greedy sobre conjuntos como MT-Bench, permite ejecutar evaluaciones comparativas con menor coste de tiempo en un solo usuario.
- Despliegue en entornos con VRAM limitada: el borrador anade 1288 MiB sobre los 1798 MiB del objetivo solo, por lo que cabe en GPUs de 8 GB o superiores junto al modelo Q4_K_M y cache KV q8_0.
- Chat multi-turno y roleplay: la categoria roleplay rinde 484,97 tok/s (1,262x) y writing 588,81 tok/s (1,612x), suficiente para conversaciones interactivas con baja latencia.

## Benchmarks y rendimiento

Evaluacion del autor en RTX 4090 con llama.cpp upstream, run `NE-358-qwen35-2b-v2-colab-eval-r1`, sobre `question.jsonl` (80 prompts MT-Bench, decoding greedy, un usuario, cache KV q8_0):

| Arm | Weighted tok/s | vs Plain | vs ngram-mod | Live acc. len | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos runs en frio) | 379,29 | baseline | — | — | — |
| ngram-mod | 370,37 | 0,977x | baseline | — | — |
| Full-vocab Q8_0 (v1 rasyosef) | 496,25 | 1,308x | — | 2,98 | — |
| v2 DFlash2 Q8_0 (full vocab) | 498,79 | 1,315x | 1,347x | 3,02 | 2890 |
| v2 DFlash2 Q4_K_M (full vocab) | 508,06 | 1,340x | 1,372x | 3,02 | 2728 |
| v2 DFlash2 Q4_0-mix (full vocab) | 537,29 | 1,417x | 1,451x | 3,02 | 2786 |
| v2 DFlash2 Q4_0-mix VocaTrim d2t-64K | 559,74 | 1,476x | 1,511x | 2,94 | 2986 |
| v2 DFlash2 Q4_0-mix VocaTrim d2t-98K | 569,85 | 1,503x | 1,539x | 3,00 | 3086 |
| v2 DFlash2 Q8_0 VocaTrim d2t-64K | 553,36 | 1,459x | 1,494x | 2,95 | 3090 |
| v2 DFlash2 Q8_0 VocaTrim d2t-98K | 559,69 | 1,476x | 1,511x | 3,01 | 3190 |

Desglose por categoria para la variante ganadora (Q4_0-mix VocaTrim d2t-98K):

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 606,28 | 1,575x | 3,22 |
| extraction | 674,68 | 1,758x | 3,66 |
| humanities | 427,83 | 1,115x | 2,19 |
| math | 871,34 | 2,384x | 4,87 |
| reasoning | 614,42 | 1,594x | 3,27 |
| roleplay | 484,97 | 1,262x | 2,52 |
| stem | 515,44 | 1,345x | 2,67 |
| writing | 588,81 | 1,612x | 3,08 |

## Requisitos de hardware

- VRAM estimada: 3086 MiB de pico con objetivo Qwen3.5-2B-Q4_K_M, borrador ganador y cache KV q8_0 (objetivo solo: 1798 MiB; sobrecoste del borrador: 1288 MiB).
- GPU recomendadas: RTX 4090 (medicion oficial); el consumo de VRAM permite otras GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, con al menos 8 GB de VRAM para el objetivo Q4_K_M mas el borrador y cache KV q8_0.
- Opciones de despliegue: llama-server y llama.cpp upstream con soporte de `--spec-type draft-dflash2`; requiere descargar el objetivo (por ejemplo Qwen3.5-2B-Q4_K_M.gguf) y cargar el borrador con `-md`.
- Latencia y throughput: 569,85 tok/s ponderado en RTX 4090 con 80 prompts MT-Bench, single user, greedy y `--spec-draft-n-max 7`; la aceptacion en vivo es de 3,00 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en el mismo test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| oneiron-dev/Qwen3.5-2B-DFlash2-GGUF (v2, d2t-98K) | 488,5 M | no disponible | 569,85 (1,503x) | Apache 2.0 | GGUF en HF |
| rasyosef/Qwen3.5-2B-DFlash2 (v1, Q8_0) | no disponible | no disponible | 496,25 (1,308x) | no disponible | GGUF en HF |
| ngram-mod (drafting n-grama de llama.cpp) | no aplica | no disponible | 370,37 (0,977x) | no disponible | incluido en llama.cpp |
| Qwen3.5-2B sin borrador (target plano) | no disponible | no disponible | 379,29 (baseline) | no disponible | GGUF en HF |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo produce borradores para el objetivo Qwen3.5-2B; no debe usarse como chat o generador independiente.
- Requiere una version de llama.cpp con soporte de `--spec-type draft-dflash2`; versiones anteriores no cargaran el borrador.
- Los benchmarks son de un unico usuario, decoding greedy y 80 prompts MT-Bench; el rendimiento con batching, sampling no greedy o contextos mas largos no esta documentado.
- La mejora depende de la categoria: en humanities es solo 1,115x, mientras que en math alcanza 2,384x.
- Riesgo de alucinacion: no aplica de forma directa al ser un borrador, pero los errores de borrador se corrigen en la verificacion del objetivo; la calidad final depende de Qwen3.5-2B.
- Idiomas: los tags del Hub solo listan ingles, mientras la model card declara ingles y japones; el rendimiento multilingue no esta medido.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del modelo base rasyosef/Qwen3.5-2B-DFlash2, cuya licencia no consta en la informacion disponible.
- El modelo tiene 0 likes y 1045 descargas en el momento de la consulta; es un artefacto reciente (creado el 7 de diciembre de 2026) con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base intermedio: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
- Objetivo GGUF recomendado en el ejemplo de ejecucion: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Repositorio de llama.cpp (motor requerido): https://github.com/ggml-org/llama.cpp
