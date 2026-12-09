# oneiron-dev/Qwen3.5-9B-DFlash2-GGUF

## Resumen

Qwen3.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev. No es un modelo generativo autonomo: es un componente auxiliar que se ejecuta junto al modelo objetivo Qwen/Qwen3.5-9B para acelerar la inferencia en llama.cpp mediante la tecnica DFlash2. Su funcion concreta es proponer bloques de tokens candidatos que el modelo objetivo valida en paralelo, reduciendo el numero de pasos de decodificacion secuencial.

La arquitectura DFlash2 emplea bloques de tamano 16, seis capas, ocho taps sobre el modelo objetivo y una ventana deslizante de 4096 tokens. Se inicializa a partir de z-lab/Qwen3.5-9B-DFlash (warm start) y anade convoluciones causales agrupadas y un selector de candidatos pairwise de bajo rango con pesos atados. El resultado es un borrador de aproximadamente 2.000 millones de parametros que comparte embeddings de entrada y, en algunas variantes, la cabeza lm_head con el modelo objetivo.

Su relevancia practica es medible: en las pruebas del autor sobre una RTX 4090 con llama.cpp, el borrador Q4_K_M con VocaTrim d2t-131K alcanza 307,05 tok/s frente a los 136,04 tok/s del modelo objetivo en solitario, un factor de 2,257x con decodificacion greedy y contexto de 4096. La licencia Apache 2.0 y la compatibilidad con llama.cpp sin parches facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2 (bloques de 16 tokens, 6 capas, 8 target taps, ventana deslizante 4096) sobre transformer Qwen3.5 |
| Parametros totales | 2.007.623.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 4096 tokens en el borrador; el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix (cuerpo Q4_0 con codebooks y convoluciones en Q8_0); cabezas VocaTrim d2t en Q4_0 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7 ficheros, entre 867 MB y 1.953 MB) |

## Arquitectura y entrenamiento

El borrador DFlash2 parte de z-lab/Qwen3.5-9B-DFlash mediante warm start y se modifica con convoluciones causales agrupadas y un selector de candidatos pairwise de bajo rango con pesos atados. La decodificacion especulativa opera por bloques de 16 tokens con 8 taps sobre el modelo objetivo y ventana deslizante de 4096, lo que limita el coste de atencion del borrador. Las variantes d2t incorporan VocaTrim, un recorte de vocabulario implementado con llama.cpp estandar: cabezas de 98.304, 131.072 o 163.840 tokens en lugar del vocabulario completo, a cambio de compartir embeddings de entrada con el objetivo.

El entrenamiento se realizo sobre rollouts on-policy en BF16 completo residente, con alineacion estricta de contexto causal y destilacion KL dispersa top-64. El autor no detalla el volumen de tokens de entrenamiento ni la composicion del dataset. La evaluacion se hizo en el run NE-191-qwen35-9b-colab-eval-r2 sobre 80 prompts MT-Bench sin tocar, en 8 categorias balanceadas, con decodificacion greedy, un solo usuario, contexto 4096 y cache KV q8_0; la profundidad de borrador se fijo en 10 tras seleccionarla en un conjunto de desarrollo disjunto de 8 prompts sinteticos.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo objetivo Qwen3.5-9B en llama.cpp mediante `--spec-type draft-dflash2`.
- Generacion de candidatos por bloques de 16 tokens con validacion paralela por el modelo objetivo.
- Soporte de decodificacion greedy y, con `--spec-draft-sampling probabilistic`, muestreo no greedy.
- Compatibilidad con llama.cpp upstream desde la build b12377, sin parches de motor ni cambios en el cliente.
- Variantes con vocabulario recortado (VocaTrim d2t) para reducir el consumo de VRAM del borrador.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo ni soporta tool calling, agentes o vision de forma independiente.

## Casos de uso

- Servicio de inferencia de Qwen3.5-9B en produccion: cargar el borrador Q4_K_M VocaTrim d2t-131K junto al objetivo Q4_K_M con `-md` y `--spec-type draft-dflash2` para pasar de 136 a 307 tok/s en una RTX 4090, reduciendo el coste por token servido.
- Despliegue en una unica GPU de consumo: el conjunto objetivo mas borrador mas cache KV q8_0 a contexto 4096 consume 8.204 MiB de VRAM pico, por lo que cabe en GPUs de 12 GB o mas; el borrador anade 2.626 MiB sobre los 5.578 MiB del objetivo solo.
- Cargas de trabajo con mucho texto generado (writing, roleplay): el borrador mantiene factores de 2,0x a 2,3x en estas categorias, utiles para asistentes conversacionales de respuesta larga.
- Procesamiento por lotes de extraccion de datos: la categoria extraction alcanza 366,13 tok/s (2,679x) con longitud de aceptacion 4,94, adecuada para pipelines que estructuran documentos en JSON.
- Razonamiento y matematicas en produccion: math llega a 430,39 tok/s (3,174x) y reasoning a 322,83 tok/s (2,395x), lo que hace viable servir cadenas de razonamiento largas con latencia contenida.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el autor publica metodologia A/B/B/A con intervalos bootstrap, util como referencia para reproducir experimentos en otras GPUs o builds de llama.cpp.
- Sustitucion de ngram-mod: el borrador supera a ngram-mod por 2,310x en el brazo ganador, por lo que migrar de esa tecnica no requiere cambios en el cliente.

## Benchmarks y rendimiento

Resultados del autor en RTX 4090 con llama.cpp upstream, 80 prompts MT-Bench, greedy, contexto 4096, cache KV q8_0, `--spec-draft-n-max 10`:

| Brazo | tok/s ponderados | vs Plain | vs DFlash v1 | Long. aceptacion | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones en frio) | 136,04 | baseline | — | — | 5578 |
| ngram-mod | 132,91 | 0,977x | — | — | — |
| DFlash v1 Q4_K_M | 294,33 | 2,164x | baseline | 4,33 | — |
| DFlash2 Q8_0 (vocab completo) | 286,10 | 2,103x | 0,972x | 4,38 | 8592 |
| DFlash2 Q4_K_M (vocab completo) | 296,27 | 2,178x | 1,007x | 4,33 | 7918 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 302,33 | 2,222x | 1,027x | 4,08 | 8262 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 307,05 | 2,257x | 1,043x | 4,13 | 8204 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 293,77 | 2,159x | 0,998x | 4,17 | 8742 |
| DFlash2 Q8_0 VocaTrim d2t-131K | 293,64 | 2,159x | 0,998x | 4,18 | 8878 |
| DFlash2 Q8_0 VocaTrim d2t-163K | 293,29 | 2,156x | 0,997x | 4,19 | 9016 |

Desglose por categoria del brazo ganador (Q4_K_M VocaTrim d2t-131K):

| Categoria | tok/s ponderados | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 290,23 | 2,146x | 3,99 |
| extraction | 366,13 | 2,679x | 4,94 |
| humanities | 251,12 | 1,833x | 3,24 |
| math | 430,39 | 3,174x | 6,14 |
| reasoning | 322,83 | 2,395x | 4,46 |
| roleplay | 275,63 | 2,015x | 3,67 |
| stem | 276,91 | 2,022x | 3,56 |
| writing | 314,83 | 2,327x | 4,34 |

La dispersion entre ejecuciones en frio del objetivo fue del 0,88%. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el borrador no se evalua como modelo generativo autonomo.

## Requisitos de hardware

- VRAM del borrador: entre 867 MB (Q4_K_M vocabulario completo) y 1.953 MB (Q8_0 d2t-163K) en disco; el overhead medido en ejecucion es de 2.626 MiB con el brazo ganador y cache KV q8_0 a contexto 4096.
- VRAM total del conjunto: 8.204 MiB pico con objetivo Qwen3.5-9B Q4_K_M, borrador ganador y cache KV q8_0; 5.578 MiB solo con el objetivo.
- GPU recomendadas: RTX 4090 (medida por el autor), A100 y H100 para mayor contexto o concurrencia; cualquier GPU con 10-12 GB o mas puede alojar el conjunto a contexto 4096.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4080/4090 y modelos con 12 GB o mas, siempre que se use cuantizacion Q4 del objetivo y cache KV q8_0.
- Despliegue: llama.cpp build b12377 o superior con `llama-server`, flags `-md`, `-ngl 99 -ngld 99`, `-fa on`, `--cache-type-k q8_0 --cache-type-v q8_0`, `--spec-type draft-dflash2`, `--spec-draft-n-max 10`, `--spec-draft-p-min 0`. No requiere parches de motor.
- Latencia y throughput: 307,05 tok/s ponderados en RTX 4090 con el brazo ganador frente a 136,04 tok/s del objetivo solo; el rendimiento varia por categoria entre 251,12 y 430,39 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 Q4_K_M VocaTrim d2t-131K (este) | 2,01 B | ventana 4096 | 307,05 tok/s; 2,257x vs Plain | Apache 2.0 | GGUF en HF |
| Anbeeld DFlash v1 Q4_K_M | no disponible | no disponible | 294,33 tok/s; 2,164x vs Plain | no disponible | GGUF |
| ngram-mod (llama.cpp) | no aplica | no aplica | 132,91 tok/s; 0,977x vs Plain | incluido en llama.cpp | llama.cpp |
| DFlash2 Q8_0 vocabulario completo | 2,01 B | ventana 4096 | 286,10 tok/s; 2,103x vs Plain | Apache 2.0 | GGUF en HF |

El brazo ganador supera a DFlash v1 por 1,043x y a ngram-mod por 2,310x, con la ventaja adicional de compartir el vocabulario recortado mediante llama.cpp estandar.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen3.5-9B cargado junto a el no produce respuestas utiles.
- Las variantes d2t usan vocabulario recortado; el autor advierte de que el borrador reducido puede degradar la aceptacion en dominios con tokens fuera del vocabulario recortado.
- Requiere llama.cpp b12377 o superior; builds anteriores no reconocen `--spec-type draft-dflash2`.
- Los benchmarks proceden de una unica GPU (RTX 4090), un unico build y 80 prompts MT-Bench; no hay validacion independiente ni resultados en otras GPU.
- El modelo solo declara ingles y japones; el comportamiento en castellano no esta documentado.
- El autor no publica datos de sesgo ni de tasas de alucinacion del conjunto objetivo; la calidad final depende de Qwen3.5-9B, no del borrador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 cubre el borrador, pero el uso comercial del conjunto depende tambien de la licencia del modelo objetivo Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base del borrador: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- GGUF del objetivo citado en la model card: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp (build b12377 o superior): https://github.com/ggml-org/llama.cpp
