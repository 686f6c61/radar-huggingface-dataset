# oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (*draft model*) para decodificación especulativa, diseñado específicamente para acelerar la inferencia de `google/gemma-4-26B-A4B-it` en `llama.cpp`. Lo publica el usuario `oneiron-dev` como pesos GGUF listos para usar con el flag `--spec-type draft-dflash2`. No es un modelo conversacional autónomo: es un componente de aceleración que propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado.

El borrador parte de `z-lab/gemma-4-26B-A4B-it-DFlash` (DFlash v1) y se entrena con *warm start* sobre trayectorias on-policy en BF16, incorporando convoluciones causales agrupadas, escalado de embeddings de Gemma-4 (`sqrt(2816)`), softcapping de logits a `30.0` y un selector de candidatos pairwise de bajo rango con pesos atados. La arquitectura del borrador es deliberadamente pequeña (5 capas, `block_size=16`, ventana deslizante de 2048, 6 *target taps*), con unos 953,8 millones de parámetros según los safetensors del repo, lo que permite cargarlo junto al modelo objetivo con una sobrecarga de VRAM de aproximadamente 1,5 GB.

Su relevancia es práctica: en las pruebas del autor sobre una RTX 4090 con el objetivo en `UD-Q4_K_M`, el borrador ganador alcanza 252,30 tok/s frente a 157,51 tok/s del objetivo en solitario (1,602x), con una longitud de aceptación en vivo de 2,99. En categorías como matemáticas y extracción el factor sube a 2,55x y 2,39x respectivamente. La licencia es Apache 2.0 y no requiere parches en el motor ni cambios en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (5 capas, `block_size=16`, ventana deslizante 2048, 6 target taps, convoluciones causales agrupadas, selector pairwise de bajo rango con pesos atados) |
| Parametros totales | 953.794.816 |
| Parametros activos | no disponible (no es MoE; el modelo objetivo sí lo es) |
| Longitud de contexto | no disponible para el borrador; el objetivo se ejecuta con `-c 4096` en los benchmarks del autor |
| Tipos de cuantizacion | Q4_0, Q4_0_D2 (cuerpo con selector y convoluciones en F16), Q4_0-mix, Q8_0 (cabeza y variantes d2t) |
| Idiomas soportados | en, ja (heredados del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de 5 capas con atención de ventana deslizante de 2048 tokens y `block_size=16`, pensado para proponer bloques de tokens que el objetivo verifica en una sola pasada. Incorpora 6 *target taps* que conectan el borrador con estados intermedios del modelo objetivo, convoluciones causales agrupadas injertadas sobre el checkpoint de DFlash v1 y un selector de candidatos pairwise de bajo rango con pesos atados. El escalado de embeddings replica el de Gemma-4 (`sqrt(2816)`) y los logits pasan por un softcapping de `30.0`.

El entrenamiento se hizo sobre trayectorias on-policy en BF16 completo, cubriendo los modos de chat estándar y de razonamiento (etiquetas think), seguido de una fase de destilación dispersa top-64 en BF16 ajustada a las profundidades de verificación del MoE. La variante VocaTrim recorta el vocabulario del borrador a 65K, 98K o 131K entradas preservando caracteres atómicos, lo que reduce el tamaño del archivo y mejora ligeramente la tasa de aceptación. No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa sobre `gemma-4-26B-A4B-it` en `llama.cpp`.
- Soporte de los dos modos de chat del objetivo: estándar y razonamiento (etiquetas think).
- Funcionamiento con decodificación greedy y con muestreo no greedy (`--spec-draft-sampling greedy` o `probabilistic`).
- Compatibilidad con caché KV cuantizada (`q8_0`) y con `--jinja` para plantillas de chat.
- No realiza tool calling, agentes ni visión por sí mismo: esas capacidades pertenecen al modelo objetivo.
- Multilingüe únicamente en la medida en que el objetivo lo es (en, ja declarados).

## Casos de uso

- Servicio de chat de baja latencia: cargar el borrador junto al objetivo con `-md` y `--spec-type draft-dflash2` reduce el tiempo por token en torno a un 60% en greedy, lo que se traduce directamente en respuestas más rápidas para un asistente conversacional.
- Generación de código en producción: en la categoría coding el borrador alcanza 313,69 tok/s (1,984x) con longitud de aceptación 3,77, adecuado para autocompletado e integración en pipelines de CI/CD donde el coste por token es crítico.
- Extracción de datos estructurados: con 370,81 tok/s (2,391x) y aceptación 4,43, es la segunda categoría con mejor factor; útil para procesar lotes de documentos y devolver JSON.
- Razonamiento matemático y STEM: 396,25 tok/s (2,553x) en math y 238,73 tok/s (1,498x) en stem, escenario donde el borrador acierta más tokens por bloque y el ahorro es máximo.
- Despliegue en una única RTX 4090: el conjunto objetivo más borrador más caché KV q8_0 a `-c 4096` ocupa 18.588 MiB, por lo que cabe en una GPU de 24 GB y permite servir un modelo de 26B-A4B en hardware de consumo.
- Servicio con muestreo no greedy: con `T=1.0`, `top_p=0.95` y `top_k=64` el borrador mantiene 1,553x con muestreo greedy interno y 1,469x con probabilístico, útil para aplicaciones creativas o de roleplay.
- Evaluación comparativa de infraestructura: sirve como referencia reproducible para medir el impacto de la decodificación especulativa frente a `ngram-mod`, MTP de Unsloth o DFlash v1 en un mismo servidor.

## Benchmarks y rendimiento

Resultados del autor en RTX 4090 con `llama.cpp` upstream, 80 prompts MT-Bench, greedy, `-c 4096`, caché KV `q8_0`, `--spec-draft-n-max 6`:

| Arm | tok/s ponderados | vs Plain | vs ngram-mod | vs Unsloth MTP | vs DFlash v1 | Aceptación en vivo |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 157,51 | baseline | — | — | — | — |
| `ngram-mod` | 158,82 | 1,008x | baseline | — | — | — |
| Unsloth MTP `Q8_0` | 259,87 | 1,650x | — | baseline | — | 3,22 |
| Anbeeld DFlash v1 `Q4_K_M` | 166,99 | 1,060x | — | — | baseline | 2,65 |
| DFlash2 Q4_0_D2 (262K full) | 244,06 | 1,550x | 1,537x | 0,939x | 1,462x | 2,83 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 252,30 | 1,602x | 1,589x | 0,971x | 1,511x | 2,99 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-131K Q4_0 | 249,41 | 1,584x | 1,570x | 0,960x | 1,494x | 3,02 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q8_0 | 249,60 | 1,585x | 1,572x | 0,961x | 1,495x | 2,99 |

Desglose por categoría del borrador ganador (DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0):

| Categoría | tok/s ponderados | vs Plain | Aceptación en vivo |
|---|---:|---:|---:|
| coding | 313,69 | 1,984x | 3,77 |
| extraction | 370,81 | 2,391x | 4,43 |
| humanities | 204,69 | 1,283x | 2,40 |
| math | 396,25 | 2,553x | 4,87 |
| reasoning | 271,93 | 1,706x | 3,26 |
| roleplay | 193,67 | 1,245x | 2,27 |
| stem | 238,73 | 1,498x | 2,81 |
| writing | 205,15 | 1,311x | 2,39 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts MT-Bench): objetivo en solitario 158,90 tok/s; borrador ganador con `--spec-draft-sampling greedy` 246,81 tok/s (1,553x, aceptación 2,92); con `probabilistic` 233,42 tok/s (1,469x, aceptación 2,78).

## Requisitos de hardware

- Sobrecarga de VRAM del borrador: 1.560 MiB adicionales sobre el objetivo; pico total de 18.588 MiB con objetivo `UD-Q4_K_M`, borrador ganador y caché KV `q8_0` a `-c 4096`.
- Objetivo en solitario: 17.028 MiB en el mismo escenario.
- GPU recomendadas: RTX 4090 (probado), A100 y H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) con el objetivo cuantizado a Q4_K_M; en 16 GB no cabe el conjunto.
- Despliegue: `llama.cpp` upstream con `llama-server` y soporte de `--spec-type draft-dflash2`; requiere `-ngl 99 -ngld 99 -fa on` y `--cache-type-k q8_0 --cache-type-v q8_0`.
- Throughput medido: 252,30 tok/s ponderados con el borrador ganador frente a 157,51 tok/s sin él en RTX 4090.
- No se documentan requisitos para vLLM, TGI u Ollama; el formato GGUF y el flag específico lo atan a `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Aceleración vs Plain | Disponibilidad |
|---|---|---:|---|---:|---|
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K (este) | Borrador especulativo | 953,8 M | Apache 2.0 | 1,602x | GGUF, `llama.cpp` |
| Anbeeld DFlash v1 `Q4_K_M` | Borrador especulativo | no disponible | no disponible | 1,060x | GGUF, `llama.cpp` |
| Unsloth MTP `Q8_0` | Borrador MTP | no disponible | no disponible | 1,650x | GGUF, `llama.cpp` |
| `ngram-mod` | Propuesta n-grama | no aplica | integrado en `llama.cpp` | 1,008x | `llama.cpp` |

El MTP de Unsloth supera ligeramente a DFlash2 en bruto (1,650x frente a 1,602x), pero DFlash2 gana en aceptación por bloque y en categorías específicas como math y extraction. La ventaja sobre DFlash v1 es clara (1,51x relativo) y sobre `ngram-mod` también (1,589x). No se dispone de datos de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo `gemma-4-26B-A4B-it` cargado no genera respuestas útiles.
- Requiere `llama.cpp` upstream con `--spec-type draft-dflash2`; versiones antiguas o forks sin ese flag no lo cargarán.
- Solo se ha validado con el objetivo en `UD-Q4_K_M` y caché KV `q8_0`; otros objetivos o cuantizaciones pueden degradar la tasa de aceptación.
- La ventana deslizante del borrador es de 2048 tokens; con contextos muy largos la aceptación puede caer y el beneficio disminuir.
- En muestreo no greedy la aceleración baja a 1,469x–1,553x, inferior al modo greedy.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria independiente.
- Los benchmarks son del propio autor, con una sola GPU y 80 prompts; no hay replicación externa.
- Idiomas declarados solo en y ja; el comportamiento en castellano depende del objetivo y no está medido.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no evaluados específicamente para este borrador.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base del borrador: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Objetivo GGUF usado en los benchmarks: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
