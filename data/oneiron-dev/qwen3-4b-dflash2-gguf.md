# oneiron-dev/Qwen3-4B-DFlash2-GGUF

## Resumen

Qwen3-4B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa sobre Qwen/Qwen3-4B, publicado por oneiron-dev en formato GGUF para llama.cpp. No es un modelo generativo autonomo: es un acelerador que propone tokens candidatos en paralelo (block drafting) que el modelo objetivo Qwen3-4B verifica en una sola pasada. Su proposito es aumentar el throughput de decodificacion en escenarios de un solo usuario sin modificar el motor ni el cliente.

La version v2 emplea una columna vertebral de 5 capas con atencion de ventana deslizante completa (ALL-SWA, `sliding_window=2048`), `block_size=16`, cinco puntos de enganche al modelo objetivo (`[1, 9, 17, 25, 33]`) y `mask_token_id=151669`. Se calibro sobre trayectorias on-policy del Qwen3-4B en BF16 completo, con un selector de candidatos de delta atado residual y destilacion KL dispersa top-64. El resultado es un modelo de aproximadamente 632 millones de parametros que mantiene la cache KV del borrador constante en contexto largo.

La relevancia practica es medible: en una RTX 4090 con llama.cpp upstream, el borrador eleva la decodificacion de 242,99 tok/s (objetivo solo) a 464,16 tok/s con la variante `Q4_0-mix + VocaTrim d2t-98K Q4_0`, un factor de 1,910x con un coste de 1174 MiB adicionales de VRAM. La licencia Apache 2.0 y la compatibilidad con llama.cpp b12377 o superior lo hacen directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 con backbone ALL-SWA (5 capas, `sliding_window=2048`), selector de candidatos con delta atado residual |
| Parametros totales | 632.360.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens por capa; cache KV del borrador constante en contexto largo |
| Tipos de cuantizacion | Q4_0, Q4_0-mix (backbone Q4_0 + selector/conv Q8_0), Q4_0_D2 (backbone Q4_0 + selector/conv F16), cabezas VocaTrim `d2t` en Q4_0 o Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con arquitectura DFlash2. El backbone consta de 5 capas con atencion de ventana deslizante de 2048 tokens (ALL-SWA), lo que mantiene el coste de la cache KV del borrador constante independientemente de la longitud del contexto. El bloque de propuesta es de 16 tokens y se engancha al modelo objetivo en cinco capas concretas (`[1, 9, 17, 25, 33]`), con `mask_token_id=151669`. Incorpora un selector de candidatos de delta atado residual que elige entre las propuestas del bloque antes de la verificacion por el objetivo.

El entrenamiento parte de un calentamiento sobre `RedHatAI/Qwen3-4B-speculator.dflash2` (ALL-SWA-2048) y continua con adaptacion on-policy a `block_size=16` sobre trayectorias generadas por el Qwen3-4B completo en BF16, usando destilacion KL dispersa top-64. La cuantizacion es mixta: el backbone se reduce a Q4_0 mientras el selector de candidatos y las proyecciones de convolucion causal se mantienen en Q8_0 (variante `Q4_0-mix`) o F16 (variante `Q4_0_D2`). Las cabezas `lm_head` del borrador (151.936 tokens) se recortan mediante VocaTrim `d2t` a 65.536 o 98.304 tokens para reducir su huella.

## Capacidades

- Aceleracion de decodificacion especulativa sobre Qwen3-4B en llama.cpp upstream, con factor medido de hasta 1,910x sobre decodificacion plana.
- Propuesta paralela de bloques de 16 tokens verificados en una sola pasada por el modelo objetivo.
- Compatibilidad con muestreo greedy y no greedy (anadiendo `--spec-draft-sampling probabilistic`).
- Soporte de profundidad de borrador configurable (`--spec-draft-n-max`, valor recomendado 11).
- Funcionamiento sin parches del motor ni cambios en el cliente: se carga con `-md` y `--spec-type draft-dflash2`.
- Cache KV del borrador constante en contexto largo gracias al backbone ALL-SWA.
- No genera texto de forma autonoma; su unica funcion es proponer tokens candidatos.

## Casos de uso

- Servicio de chat interactivo de un solo usuario: el borrador duplica aproximadamente el throughput de decodificacion (de 242,99 a 464,16 tok/s en RTX 4090), lo que reduce la latencia percibida en respuestas largas de Qwen3-4B.
- Generacion de codigo asistida en IDE: la categoria coding alcanza 489,51 tok/s (2,013x) con longitud de aceptacion 3,96, adecuado para autocompletado y refactorizacion en tiempo real.
- Razonamiento matematico y paso a paso: la categoria math llega a 700,83 tok/s (2,882x) con aceptacion 5,83, el mejor escenario medido, util para pipelines de resolucion de problemas.
- Extraccion estructurada de datos: la categoria extraction rinde 604,03 tok/s (2,493x) con aceptacion 5,02, apropiada para procesar lotes de documentos con salida JSON.
- Despliegue en estaciones de trabajo con GPU consumer: el conjunto objetivo + borrador + cache KV q8_0 a 4096 tokens consume 4422 MiB, por lo que cabe en GPUs de 8 GB o mas.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible con metricas publicadas por categoria y orden simetrico A/B/B/A.
- Asistentes conversacionales de rol y escritura: aunque con menor ganancia (1,519x y 1,707x respectivamente), sigue aportando mejora sin degradar la calidad del objetivo.

## Benchmarks y rendimiento

Medidos en RTX 4090 con llama.cpp upstream sobre `question.jsonl` (80 prompts MT-Bench, decoding greedy, un usuario, `-c 4096`, cache KV `q8_0`).

| Arm | tok/s ponderados | vs Plain | vs DFlash v1 | Long. aceptacion | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones en frio) | 242,99 | baseline | — | — | 3248 |
| `ngram-mod` | 244,13 | 1,005x | — | — | — |
| Anbeeld DFlash v1 `Q4_K_M` | 322,33 | 1,327x | baseline | 2,58 | — |
| v2 ALL-SWA Q8_0 (152K completo) | 443,72 | 1,826x | 1,377x | 3,76 | 4350 |
| v2 ALL-SWA Q4_K_M (152K completo) | 451,51 | 1,858x | 1,401x | 3,70 | 4062 |
| v2 ALL-SWA Q4_0-mix (152K completo) | 453,77 | 1,867x | 1,408x | 3,76 | 4094 |
| v2 ALL-SWA Q4_0_D2 (152K completo) | 451,91 | 1,860x | 1,402x | 3,76 | 4178 |
| v2 Q4_0-mix + VocaTrim d2t-65K Q4_0 | 455,06 | 1,873x | 1,412x | 3,66 | 4312 |
| v2 Q4_0-mix + VocaTrim d2t-98K Q4_0 | 464,16 | 1,910x | 1,440x | 3,75 | 4422 |
| v2 Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 446,98 | 1,839x | 1,387x | 3,65 | 4478 |
| v2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 454,68 | 1,871x | 1,411x | 3,66 | 4398 |

Desglose por categoria de la variante ganadora (`Q4_0-mix + VocaTrim d2t-98K Q4_0`):

| Categoria | tok/s ponderados | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 489,51 | 2,013x | 3,96 |
| extraction | 604,03 | 2,493x | 5,02 |
| humanities | 379,04 | 1,559x | 3,02 |
| math | 700,83 | 2,882x | 5,83 |
| reasoning | 504,65 | 2,077x | 4,09 |
| roleplay | 369,39 | 1,519x | 2,96 |
| stem | 421,95 | 1,735x | 3,39 |
| writing | 414,41 | 1,707x | 3,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: 4062 a 4478 MiB con objetivo `Qwen3-4B-Q4_K_M` y cache KV `q8_0` a 4096 tokens, segun variante de borrador; la variante ganadora consume 4422 MiB.
- Sobrecarga del borrador sobre el objetivo solo: 1174 MiB (objetivo solo: 3248 MiB).
- GPU recomendadas: RTX 4090 (entorno de medida), A100 y H100 para mayor margen de contexto y concurrencia.
- Cabe en GPU consumer: si, desde 8 GB de VRAM con el objetivo en Q4_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp upstream b12377 o superior mediante `llama-server` con `--spec-type draft-dflash2`; no se documentan otros motores (vLLM, TGI, Ollama) para este formato.
- Throughput medido: 464,16 tok/s ponderados en RTX 4090 con el objetivo Qwen3-4B Q4_K_M; latencia no reportada de forma explicita.
- Parametros de ejecucion recomendados: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 11 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento medido |
|---|---:|---|---|---|---|
| oneiron-dev/Qwen3-4B-DFlash2-GGUF v2 | 632,36 M | ventana 2048 por capa | Borrador DFlash2 ALL-SWA, bloques de 16 | apache-2.0 | 464,16 tok/s (1,910x) |
| Anbeeld DFlash v1 `Q4_K_M` | no disponible | no disponible | Borrador DFlash v1 | no disponible | 322,33 tok/s (1,327x) |
| `ngram-mod` (baseline llama.cpp) | no aplica | no aplica | Propuesta por n-gramas | no aplica | 244,13 tok/s (1,005x) |
| Qwen3-4B sin borrador | 4 B (aprox.) | no disponible en esta ficha | Decodificacion autoregresiva plana | apache-2.0 | 242,99 tok/s |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere Qwen3-4B como objetivo y llama.cpp b12377 o superior; no funciona en otros motores sin adaptacion.
- Solo declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta medido y puede degradar la tasa de aceptacion.
- La ventana deslizante de 2048 tokens por capa limita la informacion disponible para proponer tokens en contextos muy largos, aunque mantiene la cache KV constante.
- El benchmark se realizo con un unico usuario y `-np 1`; el comportamiento en concurrencia o batching no esta documentado.
- Los resultados proceden de una RTX 4090 con llama.cpp upstream; otras GPU o versiones del motor pueden variar el factor de aceleracion.
- Riesgo de alucinacion: no aplica directamente al borrador, ya que el objetivo verifica cada token; la calidad final la determina Qwen3-4B.
- Las etiquetas think del modelo objetivo no afectan al borrador, pero el prompt y el muestreo deben configurarse en el objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3-4B por separado.
- El autor no publica analisis de sesgos del borrador; al heredar trayectorias del objetivo, podria reflejar los sesgos de Qwen3-4B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base de calentamiento: https://huggingface.co/RedHatAI/Qwen3-4B-speculator.dflash2
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales.
