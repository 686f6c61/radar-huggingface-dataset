# oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (*draft model*) para decodificacion especulativa sobre `google/gemma-4-26B-A4B-it`, publicado por oneiron-dev en formato GGUF para `llama.cpp`. No es un modelo generativo autonomo: su funcion es proponer hasta 6 tokens en paralelo que el modelo objetivo (Gemma-4-26B-A4B-it) verifica en una sola pasada, acelerando la decodificacion sin modificar la distribucion de salida del modelo base.

El borrador ocupa 953.794.816 parametros en el repositorio (5,2 GB totales en el Hub) y emplea una arquitectura de 5 capas con `block_size=16`, 6 *target taps* y ventana deslizante de 2048. Se inicializa desde `z-lab/gemma-4-26B-A4B-it-DFlash` y anade convoluciones causales agrupadas, escalado de embeddings de Gemma-4 (`sqrt(2816)`), *softcapping* de logits a 30,0 y un selector de candidatos pairwise de bajo rango atado.

Su relevancia practica es directa: en una RTX 4090 con el objetivo cuantizado `UD-Q4_K_M`, eleva el rendimiento de 157,51 a 252,30 tok/s (1,602x) con una longitud de aceptacion en vivo de 2,99 tokens, con un sobrecoste de VRAM de 1560 MiB sobre los 17028 MiB del objetivo en solitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash2 (5 capas, `block_size=16`, 6 target taps, ventana deslizante 2048, convoluciones causales agrupadas) |
| Parametros totales | 953.794.816 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE; el MoE es el modelo objetivo) |
| Longitud de contexto | no disponible de forma independiente; ventana deslizante interna de 2048 tokens y evaluado con `-c 4096` sobre un objetivo de 262.144 tokens |
| Tipos de cuantizacion | Q4_0_D2 (cuerpo con selector y convolucion en F16), Q4_0-mix, Q4_0 y Q8_0 en la cabeza VocaTrim |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con `block_size=16`: genera bloques de hasta 6 tokens candidatos (`--spec-draft-n-max 6`) que el modelo objetivo valida. Consta de 5 capas, 6 *target taps* que extraen representaciones intermedias del modelo objetivo y una ventana de atencion deslizante de 2048 tokens. Sobre la base de `z-lab/gemma-4-26B-A4B-it-DFlash` se injertan convoluciones causales agrupadas, el escalado de embeddings propio de Gemma-4 (`sqrt(2816)`) y un *softcapping* de logits de 30,0.

El entrenamiento parte de ese checkpoint y se realiza sobre trayectorias *on-policy* en BF16 completo, cubriendo los modos de chat estandar y de razonamiento, seguido de una destilacion dispersa top-64 en BF16 ajustada a las profundidades de verificacion del MoE. La variante VocaTrim reduce la cabeza de salida a un subconjunto del vocabulario (`d2t-98K` es la configuracion ganadora) preservando caracteres atomicos, lo que reduce el coste del borrador manteniendo la aceptacion. No se modifica el modelo objetivo: el borrador se carga con `-md` y `--spec-type draft-dflash2` en `llama.cpp` upstream, sin parches de motor ni cambios en el cliente.

## Capacidades

- Decodificacion especulativa: propone hasta 6 tokens en paralelo por paso de verificacion.
- Compatibilidad con el modo de razonamiento del objetivo (entrenado en modos estandar y *thinking*).
- Longitud de aceptacion en vivo de 2,99 tokens en el conjunto de evaluacion (hasta 4,87 en matematicas y 4,43 en extraccion).
- Funciona con decodificacion voraz y con muestreo no voraz (`--spec-draft-sampling probabilistic`, 1,469x frente a 1,553x).
- No genera texto de forma autonoma ni soporta tool calling, vision o audio por si mismo; hereda esas capacidades del modelo objetivo.
- Cobertura linguistica limitada a ingles y japones segun los metadatos del repositorio.

## Casos de uso

- Servicio de chat de baja latencia: combinado con `gemma-4-26B-A4B-it-UD-Q4_K_M` en `llama-server`, reduce el tiempo por token en produccion con un sobrecoste de 1560 MiB de VRAM, sin tocar el codigo del cliente.
- Generacion de codigo asistida: en la categoria `coding` el borrador alcanza 313,69 tok/s (1,984x) con aceptacion de 3,77 tokens, adecuado para autocompletado en IDE donde la latencia percibida es critica.
- Extraccion estructurada de datos: 370,81 tok/s (2,391x) y aceptacion de 4,43 en `extraction`, util para pipelines de parsing de documentos con salida JSON repetitiva.
- Razonamiento matematico por lotes: 396,25 tok/s (2,553x) y aceptacion de 4,87 en `math`, el mejor caso del borrador, apropiado para evaluacion de soluciones y generacion de trazas paso a paso.
- Despliegue en una unica RTX 4090: el par objetivo mas borrador cabe en 24 GB con `-c 4096` y cache KV `q8_0` (18588 MiB pico), habilitando un endpoint de 26B MoE a 252 tok/s en hardware de consumo.
- Agentes conversacionales multi-turno: el modo *thinking* esta cubierto en el entrenamiento y el borrador mantiene la distribucion del objetivo, por lo que es seguro en flujos con verificacion de herramientas del modelo base.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como brazo de referencia frente a `ngram-mod`, MTP de Unsloth y DFlash v1 en experimentos reproducibles con `question.jsonl`.

## Benchmarks y rendimiento

Evaluacion retenida en RTX 4090 con `llama.cpp` upstream, `question.jsonl` (80 prompts MT-Bench, 8 categorias, decodificacion voraz, `-c 4096`, cache KV `q8_0`), orden simetrico A/B/B/A y dos ejecuciones en frio de la linea base (dispersion A/A del 2,62%).

| Brazo | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | vs Unsloth MTP | vs DFlash v1 | Acept. en vivo | Div. especifica del borrador |
|---|---:|---:|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones) | 157,51 | base | — | — | — | — | — |
| `ngram-mod` | 158,82 | 1,008x | base | — | — | — | — |
| Unsloth MTP `Q8_0` | 259,87 | 1,650x | — | base | — | 3,22 | — |
| Anbeeld DFlash v1 `Q4_K_M` | 166,99 | 1,060x | — | — | base | 2,65 | — |
| DFlash2 Q4_0_D2 (262K completo) | 244,06 | 1,550x [1,472; 1,636] | 1,537x | 0,939x | 1,462x | 2,83 | 0 |
| DFlash2 Q4_0-mix (262K completo) | 243,89 | 1,549x [1,470; 1,636] | 1,536x | 0,939x | 1,460x | 2,83 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K | 248,41 | 1,577x [1,481; 1,688] | 1,564x | 0,956x | 1,488x | 2,93 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K | 252,30 | 1,602x [1,503; 1,714] | 1,589x | 0,971x | 1,511x | 2,99 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-131K | 249,41 | 1,584x [1,483; 1,698] | 1,570x | 0,960x | 1,494x | 3,02 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q8_0 | 249,60 | 1,585x [1,486; 1,696] | 1,572x | 0,961x | 1,495x | 2,99 | 0 |
| DFlash2 Q4_0-mix + VocaTrim d2t-98K | 244,35 | 1,552x [1,456; 1,660] | 1,538x | 0,940x | 1,463x | 2,99 | 0 |
| DFlash2 Q4_0-mix + VocaTrim d2t-131K | 245,47 | 1,559x [1,460; 1,670] | 1,546x | 0,945x | 1,470x | 3,02 | 0 |

Desglose por categoria de la configuracion ganadora (`DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0`):

| Categoria | tok/s ponderados | vs Plain | Acept. en vivo |
|---|---:|---:|---:|
| coding | 313,69 | 1,984x | 3,77 |
| extraction | 370,81 | 2,391x | 4,43 |
| humanities | 204,69 | 1,283x | 2,40 |
| math | 396,25 | 2,553x | 4,87 |
| reasoning | 271,93 | 1,706x | 3,26 |
| roleplay | 193,67 | 1,245x | 2,27 |
| stem | 238,73 | 1,498x | 2,81 |
| writing | 205,15 | 1,311x | 2,39 |

Muestreo no voraz (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts MT-Bench balanceados):

| Modo | tok/s ponderados | vs Plain | Acept. en vivo |
|---|---:|---:|---:|
| Objetivo solo (`T=1.0`) | 158,90 | base | — |
| Borrador ganador (`--spec-draft-sampling greedy`) | 246,81 | 1,553x | 2,92 |
| Borrador ganador (`--spec-draft-sampling probabilistic`) | 233,42 | 1,469x | 2,78 |

VRAM pico con objetivo `UD-Q4_K_M`, borrador ganador y cache KV `q8_0` (`-c 4096`): 18588 MiB (objetivo solo: 17028 MiB; sobrecoste del borrador: 1560 MiB).

## Requisitos de hardware

- VRAM estimada: 18588 MiB pico para el par objetivo `UD-Q4_K_M` mas borrador ganador con `-c 4096` y cache KV `q8_0`; el borrador por si solo anade 1560 MiB.
- GPU recomendadas: RTX 4090 (24 GB) es la plataforma medida y la minima practica para el par completo; A100 40/80 GB y H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion Q4_K_M del objetivo y contexto de 4096. En GPUs de 16 GB no cabe el par con esa configuracion.
- Opciones de despliegue: `llama.cpp` upstream (`llama-server` con `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 6`) y `llama-cli`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 252,30 tok/s ponderados en RTX 4090 (1,602x sobre 157,51 tok/s en solitario); 246,81 tok/s con muestreo no voraz en modo voraz del borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (tok/s, RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K (este) | Borrador especulativo DFlash2 | 953,8 M | ventana 2048; objetivo 262.144 | 252,30 (1,602x) | apache-2.0 | GGUF en Hugging Face |
| Anbeeld DFlash v1 `Q4_K_M` | Borrador especulativo DFlash v1 | no disponible | no disponible | 166,99 (1,060x) | no disponible | GGUF |
| Unsloth MTP `Q8_0` | Cabeza MTP | no disponible | no disponible | 259,87 (1,650x) | no disponible | GGUF |
| `ngram-mod` | Borrador basado en n-gramas | 0 (sin pesos) | no aplica | 158,82 (1,008x) | integrado en llama.cpp | llama.cpp |

DFlash2 supera a DFlash v1 en 1,511x y a `ngram-mod` en 1,589x, y queda un 2,9% por debajo de Unsloth MTP (0,971x) con una aceptacion en vivo inferior (2,99 frente a 3,22).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere `google/gemma-4-26B-A4B-it` como objetivo y `llama.cpp` upstream con `--spec-type draft-dflash2`; no funciona en versiones sin ese soporte.
- El rendimiento depende del objetivo y de la cuantizacion: las cifras de 252,30 tok/s corresponden a `UD-Q4_K_M` con `-c 4096` y cache KV `q8_0` en RTX 4090; otros objetivos o contextos mayores reducen la aceptacion.
- La ganancia es desigual por dominio: 1,245x en roleplay y 1,283x en humanities frente a 2,553x en matematicas.
- El muestreo probabilistico del borrador reduce la aceleracion a 1,469x; para maxima velocidad con muestreo no voraz se usa `--spec-draft-sampling greedy`.
- La ventana deslizante interna de 2048 tokens limita la propuesta en contextos muy largos, aunque el objetivo mantenga 262.144 tokens.
- Idiomas declarados: solo ingles y japones; el comportamiento en castellano no esta evaluado en la informacion disponible.
- Licencia apache-2.0 en el borrador, pero el uso en produccion queda sujeto a los terminos del modelo objetivo Gemma-4, que deben verificarse por separado.
- El conjunto de evaluacion son 80 prompts MT-Bench con un unico usuario y `-c 4096`; no hay datos publicados de concurrencia, lotes grandes ni contextos superiores.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, no caracterizados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint DFlash previo: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- GGUF del objetivo citado en el ejemplo: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
