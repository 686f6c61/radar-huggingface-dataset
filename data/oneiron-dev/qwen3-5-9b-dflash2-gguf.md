# oneiron-dev/Qwen3.5-9B-DFlash2-GGUF

## Resumen

Qwen3.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario oneiron-dev en Hugging Face y disenado especificamente para acelerar la inferencia de Qwen/Qwen3.5-9B en llama.cpp. No es un modelo generativo autonomo: se carga junto al modelo objetivo mediante el parametro `-md` y el tipo de especulacion `draft-dflash2`, y propone tokens candidatos que el modelo objetivo verifica en paralelo. Su arquitectura DFlash2 emplea bloques de 16 tokens, 6 capas, 8 taps sobre el modelo objetivo y una ventana deslizante de 4096, con convoluciones causales agrupadas y un selector de candidatos de bajo rango.

La relevancia de esta publicacion es acotada: el propio autor la marca como **superseded** y recomienda migrar a Qwen3.5-9B-DFlash-v1-GGUF, que segun la model card alcanza 360 tok/s en una RTX 4090 (2,46x frente a decodificacion plana y un 6,1 % mas rapido que el mejor drafter publico). Aun asi, la ficha conserva interes tecnico porque documenta el metodo de evaluacion (MT-Bench de 80 prompts, decodificacion greedy, KV cache q8_0, contexto 4096) y porque su mejor variante, `Q4_K_M VocaTrim d2t-131K`, logra 326,21 tok/s ponderados (2,315x frente a decodificacion plana) con 8306 MiB de VRAM pico junto al objetivo Q4_K_M.

El repo ocupa 26,2 GB y los metadatos del Hub declaran 2.007.623.168 parametros de pesos completos, si bien el drafter en si tiene 6 capas y comparte embeddings y `lm_head` con el modelo objetivo. La licencia es Apache 2.0 y los idiomas declarados son ingles y japones, heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model (transformer de 6 capas con convoluciones causales agrupadas y selector de candidatos de bajo rango emparejado; `block_size=16`, 8 target taps, ventana deslizante 4096) |
| Parametros totales | 2.007.623.168 (metadatos del Hub; incluye pesos compartidos con el objetivo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 en la evaluacion publicada (ventana deslizante del drafter); el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix (selector y proyecciones de convolucion en Q8_0, cuerpo en Q4_0) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa DFlash2 para Qwen/Qwen3.5-9B. Consta de 6 capas, opera con bloques de 16 tokens, extrae 8 taps del modelo objetivo y usa una ventana deslizante de 4096. Sobre la base se injertaron convoluciones causales agrupadas y un selector de candidatos pairwise de bajo rango con pesos atados. El entrenamiento partio de un warm start desde z-lab/Qwen3.5-9B-DFlash y se realizo con rollouts on-policy residentes en BF16 completo, con alineacion estricta de contexto causal y destilacion KL dispersa top-64.

Las variantes `Q4_0-mix` mantienen los codebooks del selector y las proyecciones de las convoluciones causales en Q8_0 mientras cuantizan el cuerpo del drafter a Q4_0. Las variantes `d2t` aplican el recorte de vocabulario (VocaTrim) estandar de llama.cpp, con cabezas de 98K, 131K o 163K tokens. Las variantes de vocabulario completo comparten embeddings y `lm_head` con el modelo objetivo; las `d2t` comparten solo los embeddings de entrada del objetivo. Se requiere llama.cpp b12377 o superior para el tipo `--spec-type draft-dflash2`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.5-9B (no genera texto de forma autonoma).
- Aceleracion de inferencia en llama.cpp sin parches del motor ni cambios en el cliente: se carga con `-md` y `--spec-type draft-dflash2`.
- Soporte de muestreo probabilistico mediante `--spec-draft-sampling probabilistic` para decodificacion no greedy.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `text-generation` conversacional.
- Longitud de aceptacion en vivo de 4,21 tokens por paso en la mejor variante evaluada.
- Idiomas: ingles y japones (heredados del modelo objetivo).

## Casos de uso

- Servicio de chat de baja latencia en produccion: cargando el drafter `Q4_K_M VocaTrim d2t-131K` junto a Qwen3.5-9B-Q4_K_M en `llama-server`, se obtienen 326,21 tok/s ponderados frente a 140,89 tok/s en decodificacion plana, lo que reduce la latencia percibida en respuestas largas.
- Despliegue en una unica RTX 4090: el pico de VRAM medido con objetivo Q4_K_M, drafter ganador y KV cache q8_0 a contexto 4096 es de 8306 MiB, de modo que cabe en 24 GB con margen para batch y overhead del servidor.
- Evaluacion comparativa de drafters: el repo documenta un protocolo reproducible (80 prompts MT-Bench, orden A/B/B/A, dos baselines en frio con dispersion del 0,02 %) util para validar otros drafters en el mismo hardware.
- Generacion de codigo y extraccion estructurada: las categorias `extraction` (386,48 tok/s, 2,743x) y `coding` (312,96 tok/s, 2,220x) son las de mayor ganancia relativa, adecuadas para pipelines de extraccion de datos y asistencia de codigo.
- Razonamiento y matematicas en entornos interactivos: `math` alcanza 490,57 tok/s (3,484x) y `reasoning` 349,60 tok/s (2,480x), utiles cuando el usuario espera respuestas de cadena de pensamiento sin esperas largas.
- Reproduccion de resultados de investigacion: al fijar `--spec-draft-n-max 12`, greedy y KV cache q8_0, se puede replicar la tabla publicada y comparar con `ngram-mod` o con DFlash v1 en el mismo banco.
- Integracion en entornos con restricciones de memoria: la variante `Q4_K_M` de vocabulario completo ocupa 867 MB en disco, frente a 1574 MB de la Q8_0, lo que facilita empaquetar el drafter junto al modelo objetivo en imagenes de contenedor.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 4090, llama.cpp upstream, `question.jsonl` con 80 prompts MT-Bench, greedy, `-c 4096`, KV cache q8_0, `--spec-draft-n-max 12`):

| Variante | tok/s ponderados | vs Plain | vs DFlash v1 | Long. aceptacion | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 140,89 | baseline | — | — | 5578 |
| `ngram-mod` | 141,29 | 1,003x | — | — | — |
| Anbeeld DFlash v1 Q4_K_M | 321,90 | 2,285x | baseline | 4,33 | — |
| DFlash2 Q8_0 (vocab completo) | 305,70 | 2,170x | 0,950x | 4,30 | 8436 |
| DFlash2 Q4_K_M (vocab completo) | 317,10 | 2,251x | 0,985x | 4,28 | 7762 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 320,08 | 2,272x | 0,994x | 4,18 | 8364 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 326,21 | 2,315x | 1,013x | 4,21 | 8306 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 315,88 | 2,242x | 0,981x | 4,23 | 8844 |
| DFlash2 Q8_0 VocaTrim d2t-131K | 314,06 | 2,229x | 0,976x | 4,24 | 8980 |
| DFlash2 Q8_0 VocaTrim d2t-163K | 313,18 | 2,223x | 0,973x | 4,26 | 9118 |

Desglose por categoria de la variante ganadora `Q4_K_M VocaTrim d2t-131K`:

| Categoria | tok/s ponderados | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 312,96 | 2,220x | 4,03 |
| extraction | 386,48 | 2,743x | 5,05 |
| humanities | 256,69 | 1,822x | 3,28 |
| math | 490,57 | 3,484x | 6,52 |
| reasoning | 349,60 | 2,480x | 4,52 |
| roleplay | 286,60 | 2,033x | 3,67 |
| stem | 283,88 | 2,015x | 3,64 |
| writing | 347,27 | 2,467x | 4,49 |

El overhead del drafter sobre el objetivo solo es de 2728 MiB (5578 MiB frente a 8306 MiB). La model card advierte de que la comparacion con DFlash v1 se midio en conjuntos o metricas distintos y no es una comparacion homogenea.

## Requisitos de hardware

- VRAM estimada: 8306 MiB pico con objetivo Qwen3.5-9B-Q4_K_M, drafter Q4_K_M d2t-131K y KV cache q8_0 a contexto 4096; el objetivo solo consume 5578 MiB y el drafter anade 2728 MiB. Las variantes Q8_0 suben a 8436-9118 MiB.
- GPU recomendadas: RTX 4090 (medida en la model card). No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con margen; no hay datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp b12377 o superior via `llama-server` con `-md`, `--spec-type draft-dflash2`, `-ngl 99 -ngld 99`, `-fa on`, KV cache `q8_0` y `--jinja`. Se descargan los archivos con `hf download`. No se mencionan vLLM, TGI ni Ollama.
- Throughput estimado: 326,21 tok/s ponderados en la mejor variante frente a 140,89 tok/s en decodificacion plana (2,315x). No se publica latencia por peticion ni throughput con batching (`-np 1` en la configuracion de ejemplo).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto de evaluacion | Rendimiento (tok/s, RTX 4090) | Licencia | Estado |
|---|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-9B-DFlash2-GGUF | Drafter DFlash2 | 867 MB (Q4_K_M) a 1,57 GB (Q8_0) | 4096 | 326,21 (mejor variante) | apache-2.0 | Superseded |
| oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF | Drafter DFlash v1 | no disponible | no disponible | 360 (segun la model card del autor) | no disponible en la informacion | Recomendado por el autor |
| Anbeeld DFlash v1 Q4_K_M | Drafter DFlash v1 | no disponible | 4096 | 321,90 | no disponible | Referencia en el banco |
| z-lab/Qwen3.5-9B-DFlash | Drafter DFlash (origen del warm start) | no disponible | no disponible | no disponible | no disponible | Modelo base del entrenamiento |
| `ngram-mod` (integrado en llama.cpp) | Drafter n-grama | 0 | 4096 | 141,29 (1,003x) | incluido en llama.cpp | Baseline |

## Limitaciones y advertencias

- Publicacion marcada como **superseded** por el propio autor: recomienda usar Qwen3.5-9B-DFlash-v1-GGUF, que reporta 360 tok/s y un 6,1 % mas que el mejor drafter publico. Este release no recibira mejoras.
- No es un modelo generativo autonomo: sin el modelo objetivo Qwen3.5-9B cargado en llama.cpp no produce texto util.
- Requiere llama.cpp b12377 o superior; versiones anteriores no reconocen `--spec-type draft-dflash2`.
- Los benchmarks se limitaron a 80 prompts MT-Bench con decodificacion greedy, un solo usuario y contexto 4096; el comportamiento con muestreo probabilistico, batching o contextos mayores no esta documentado.
- La ganancia depende del dominio: en `humanities` cae a 1,822x y en `stem` a 2,015x, frente a 3,484x en `math`.
- Comparacion con DFlash v1 no homogenea segun la propia model card (distintos conjuntos o metricas).
- Idiomas declarados solo en y ja; el rendimiento en castellano no se ha evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y los componentes de z-lab deben verificarse por separado.
- El repo pesa 26,2 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.
- Los metadatos del Hub declaran 2.007.623.168 parametros, cifra que incluye pesos compartidos y no refleja el tamano real del drafter de 6 capas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Version recomendada (sucesora): https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Origen del warm start: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- GGUF del objetivo usados en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
