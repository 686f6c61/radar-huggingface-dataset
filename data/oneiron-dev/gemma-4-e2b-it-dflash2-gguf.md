# oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF

## Resumen

`oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF` es un modelo borrador (draft model) en formato GGUF para decodificación especulativa sobre `google/gemma-4-E2B-it`, publicado por oneiron-dev. No es un modelo generativo autonomo, sino un componente auxiliar que acelera la inferencia del modelo objetivo de 2B parametros mediante el metodo DFlash2 de `llama.cpp`, que permite redactar hasta 7 tokens en paralelo por paso de verificacion.

El modelo deriva de `rasyosef/gemma-4-E2B-it-dflash2` (con `block_size=8`) y se distribuye en dos cuantizaciones (`Q8_0` y `Q4_K_M`) bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece una mejora medida de hasta 1.398x en velocidad de generacion (de 223.49 a 312.31 tokens/s en RTX 4090) sin requerir parches ni cambios en el cliente, usando unicamente `llama.cpp` en su version `b12377` o superior.

Con 323.042.560 parametros de pesos completos y un tamano de repositorio de 0.6 GB, esta pensado para inferencia local en una sola GPU (RTX 4090 o tarjetas mas pequenas para objetivos de 2B), en cargas de trabajo de un solo usuario: programacion, matematicas, razonamiento y chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa DFlash2 (block_size=8) sobre Gemma-4-E2B-it; arquitectura base no detallada en la informacion disponible |
| Parametros totales | 323.042.560 |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | No disponible para el borrador; el benchmark se ejecuto con `-c 4096` sobre el modelo objetivo |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversion GGUF del borrador `rasyosef/gemma-4-E2B-it-dflash2` con `block_size=8`, disenado para la decodificacion especulativa `draft-dflash2` de `llama.cpp`. Comparte los embeddings y el `lm_head` con el modelo objetivo `google/gemma-4-E2B-it`. La arquitectura interna del borrador (tipo de transformer, numero de capas, atencion) no se detalla en la informacion proporcionada.

No se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el mecanismo DFlash2 de redaccion paralela de hasta 7 tokens por paso, con verificacion en una sola pasada del modelo objetivo, lo que permite acelerar la generacion manteniendo la fidelidad del modelo base.

## Capacidades

- Generacion de texto como modelo borrador auxiliar: acelera la inferencia del modelo objetivo `gemma-4-E2B-it` en tareas de programacion, matematicas, razonamiento y chat.
- Redaccion especulativa paralela de hasta 7 tokens (`--spec-draft-n-max 7`) con verificacion por el modelo objetivo.
- Soporte de muestreo probabilistico para decodificacion no greedy (`--spec-draft-sampling probabilistic`).
- Compatibilidad con `llama.cpp` `b12377` o superior mediante `--spec-type draft-dflash2`, sin necesidad de parches ni cambios en el cliente.
- Uso en un solo usuario y una sola GPU; no esta optimizado para alta concurrencia.
- Capacidades multilingues: no disponible (el modelo declara unicamente ingles).
- No es un modelo autonomo: no genera respuestas por si mismo sin el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local de `gemma-4-E2B-it`: cargando el borrador con `-md` junto a `gemma-4-E2B-it-Q4_K_M.gguf` en `llama-server`, se obtiene hasta 1.398x de velocidad en RTX 4090 con 3000 MiB de VRAM pico, ideal para estaciones de trabajo de un solo usuario.
- Asistentes de programacion en local: en la categoria coding el borrador alcanza 1.484x de aceleracion con longitud de aceptacion de 3.22 tokens, adecuado para autocompletado y generacion de codigo en entornos sin conexion.
- Resolucion de problemas matematicos: la categoria math registra la mayor aceleracion (1.781x, aceptacion de 4.03), util para tutoria o resolucion paso a paso con un modelo de 2B en GPU de consumo.
- Extraccion de informacion estructurada: la categoria extraction logra 1.662x con aceptacion de 3.78, apropiada para pipelines de extraccion de campos en documentos con un solo usuario.
- Razonamiento multi-paso en local: la categoria reasoning obtiene 1.398x con aceptacion de 3.11, util para prototipos de agentes o cadenas de razonamiento en tarjetas de 24 GB o menos.
- Chat y escritura creativa en local: las categorias roleplay (1.190x) y writing (1.242x) muestran aceleraciones mas modestas pero positivas, adecuadas para asistentes conversacionales personales.
- Despliegue en tarjetas de gama media: con el borrador en `Q4_K_M` (203 MB) y el objetivo en `Q4_K_M`, el consumo pico de 3000 MiB permite ejecutar el sistema en GPUs de 8-12 GB para objetivos de 2B.

## Benchmarks y rendimiento

Resultados en `llama.cpp` upstream sobre RTX 4090, run `NE-109-gemma4-e2b-mtbench80-v5`, 80 prompts de `question.jsonl` en 8 categorias balanceadas, decodificacion greedy, un solo usuario, `-c 4096`, cache KV `q8_0`:

| Arm | Tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | Long. aceptacion | Divergencias de margen grande |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 223.49 | baseline | — | — | — |
| `ngram-mod` | 222.91 | 0.997x | baseline | — | — |
| Unsloth MTP | 360.68 | 1.614x | — | 3.14 | — |
| DFlash2 Q4_K_M | 297.63 | 1.332x [1.283, 1.385] | 1.335x | 3.04 | 0 |
| DFlash2 Q8_0 | 312.31 | 1.398x [1.347, 1.453] | 1.401x | 3.08 | 0 |

Desglose por categoria para DFlash2 Q8_0:

| Categoria | vs Plain | Long. aceptacion |
|---|---:|---:|
| coding | 1.484x | 3.22 |
| extraction | 1.662x | 3.78 |
| humanities | 1.295x | 2.79 |
| math | 1.781x | 4.03 |
| reasoning | 1.398x | 3.11 |
| roleplay | 1.190x | 2.66 |
| stem | 1.323x | 2.86 |
| writing | 1.242x | 2.73 |

VRAM pico con objetivo `gemma-4-E2B-it-Q4_K_M`, borrador ganador y cache KV `q8_0` (`-c 4096`): 3000 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: 3000 MiB pico medidos con objetivo `Q4_K_M`, borrador DFlash2 Q8_0 y cache KV `q8_0` a contexto 4096.
- GPU recomendadas: RTX 4090 (24 GB) para las mediciones publicadas; tarjetas mas pequenas son viables para objetivos de 2B segun el autor.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB o superiores con el objetivo en `Q4_K_M`.
- Opciones de despliegue: `llama.cpp` `b12377` o superior mediante `llama-server` con `-md` y `--spec-type draft-dflash2`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 312.31 tok/s ponderados con DFlash2 Q8_0 frente a 223.49 tok/s del objetivo sin borrador en RTX 4090 (1.398x).
- Concurrencia: para 2-4 slots concurrentes usar `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; bajo batching intenso, la decodificacion batched plana es mas rapida.

## Comparativa con modelos similares

| Modelo | Tipo | Tok/s (RTX 4090) | vs Plain | Long. aceptacion | Licencia |
|---|---|---:|---:|---:|---|
| DFlash2 Q8_0 (este) | Borrador DFlash2 | 312.31 | 1.398x | 3.08 | Apache 2.0 |
| DFlash2 Q4_K_M | Borrador DFlash2 | 297.63 | 1.332x | 3.04 | Apache 2.0 |
| Unsloth MTP | Borrador MTP | 360.68 | 1.614x | 3.14 | No disponible |
| `ngram-mod` | Borrador n-grama | 222.91 | 0.997x | — | No disponible |
| Plain target (sin borrador) | Objetivo | 223.49 | baseline | — | — |

## Limitaciones y advertencias

- Alta concurrencia: con batching intenso la decodificacion batched plana supera al borrador; para 2-4 slots hay que ajustar flags (`-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`).
- Empates cercanos en greedy: la verificacion multi-fila puede invertir argmax casi empatados en matmuls cuantizados. En la ejecucion publicada, todos los prompts divergentes se reejecutaron secuencialmente sobre el objetivo plano y se confirmo 0 divergencias con margen de logit superior a 0.50.
- Idioma: solo ingles declarado; no hay soporte multilingue verificado.
- Dependencia de version: requiere `llama.cpp` `b12377` o superior para `--spec-type draft-dflash2`.
- No es un modelo autonomo: sin el modelo objetivo `gemma-4-E2B-it` no genera respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `google/gemma-4-E2B-it` tiene sus propios terminos que deben respetarse.
- Los datos de la sesion de investigacion del agente pueden licenciarse por separado (contacto: contact@oneiron.dev).
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; el comportamiento final depende del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Borrador original: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- GGUF del objetivo: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto: contact@oneiron.dev
