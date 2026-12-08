# oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF

## Resumen

Qwen3.8-27B-DFlash2-RedHatAI-GGUF es una conversion a formato GGUF del modelo borrador (draft model) `RedHatAI/Qwen3.8-27B-speculator.dflash2`, disenado para decodificacion especulativa sobre el modelo objetivo `Qwen/Qwen3.8-27B` en `llama.cpp` upstream. No es un modelo generativo autonomo: es un acelerador que predice varios tokens por paso para que el modelo grande los verifique en paralelo, reduciendo la latencia de decodificacion sin alterar la distribucion de salida del modelo objetivo.

El artefacto lo publica el usuario `oneiron-dev` (Oneiron) bajo licencia Apache 2.0, con dos cuantizaciones (Q4_K_M y Q8_0) que comparten embeddings y `lm_head` con el modelo objetivo. El borrador tiene 5 capas, todas con ventana deslizante de 2048 tokens, lo que acota la memoria KV del draft en prompts largos. El dato de parametros reportado en safetensors es de 1.976.834.560, aunque la model card describe el borrador como "1.7B" en su orientacion a GPUs de consumo.

Su relevancia es practica: en la medicion publicada por el autor sobre una RTX 4090 con `llama.cpp` upstream, el borrador DFlash2 de RedHatAI alcanza 126,66 tok/s ponderados frente a 47,62 tok/s del objetivo en modo plano, un multiplicador de 2,651x con intervalo de confianza bootstrap de [2,543, 2,771]. Eso convierte un 27B cuantizado a Q4_K_M en una opcion viable para inferencia local interactiva de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft model) para decodificacion especulativa DFlash2, 5 capas con sliding window de 2048 tokens |
| Parametros totales | 1.976.834.560 (dato de safetensors del repo); la model card lo describe como "1.7B" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens por capa en el borrador; el contexto efectivo lo fija el modelo objetivo (pruebas con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (1.172.501.376 bytes) y Q8_0 (2.112.123.776 bytes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con `block_size=8`, lo que significa que propone hasta 8 tokens por paso de verificacion. Consta de 5 capas, todas con atencion de ventana deslizante de 2048 tokens, un diseno que mantiene acotada la memoria KV del borrador incluso con prompts largos. Comparte los embeddings de entrada y la cabeza `lm_head` con el modelo objetivo `Qwen/Qwen3.8-27B`, de modo que el borrador no duplica esos tensores y el coste de memoria adicional es reducido.

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. El autor si documenta el proceso de conversion y verificacion: las dos cuantizaciones se generaron a partir de `RedHatAI/Qwen3.8-27B-speculator.dflash2` y se validaron con hashes SHA-256 publicados. La innovacion tecnica central es la integracion nativa en `llama.cpp` mediante `--spec-type draft-dflash2`, que no requiere parches ni cambios en el cliente, y el soporte de muestreo probabilistico (`--spec-draft-sampling probabilistic`) para decodificacion no greedy.

## Capacidades

- Aceleracion de decodificacion especulativa: propone bloques de hasta 8 tokens que el modelo objetivo verifica en paralelo, con multiplicadores medidos de 2,4x a 3,3x segun categoria.
- Compatibilidad directa con `llama.cpp` upstream a partir de la build `b12377`, mediante el flag `--spec-type draft-dflash2`.
- Verificacion multi-fila con tolerancia configurable (`--spec-draft-p-min`, `--spec-draft-n-max`).
- Soporte de decodificacion greedy y de muestreo probabilistico.
- Memoria KV del borrador acotada por la ventana deslizante de 2048 tokens, lo que permite prompts largos sin crecimiento lineal del estado del draft.
- No genera texto de forma autonoma: hereda las capacidades del modelo objetivo Qwen3.8-27B (chat, codigo, matematicas, razonamiento) en la medida en que la verificacion las preserve.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repo, aunque el comportamiento efectivo depende del modelo objetivo.

## Casos de uso

- Asistencia de codigo en local: con un 27B a Q4_K_M y este borrador en una RTX 4090, la decodificacion pasa de 47,62 a 126,66 tok/s ponderados, lo que hace viable autocompletado y generacion de funciones en un flujo de trabajo interactivo de un solo usuario.
- Razonamiento matematico interactivo: la categoria math es la que mas se beneficia (3,276x frente a plano, longitud de aceptacion 5,11), adecuada para resolucion paso a paso de problemas con verificacion inmediata.
- Extraccion de datos estructurados: la categoria extraction alcanza 3,247x con longitud de aceptacion 5,02, lo que la hace idonea para pipelines de parseo de documentos a JSON o tablas con latencia ajustada.
- Chat y roleplay de un solo usuario: multiplicadores de 2,525x en roleplay y 2,692x en writing permiten conversaciones multi-turno fluidas con el modelo objetivo sin infraestructura de servidor dedicada.
- Despliegue en estaciones de trabajo con GPU de consumo: el pico de VRAM medido con objetivo Q4_K_M, borrador ganador y KV cache q8_0 a `-c 4096` es de 18.624 MiB, por debajo de los 24 GB de una RTX 4090.
- Evaluacion comparativa de tecnicas de especulacion: el borrador sirve como brazo de referencia frente a `ngram-mod` (1,040x) y Unsloth MTP (2,112x) en el mismo servidor y build, util para decidir la estrategia de aceleracion en produccion.
- Servicio ligero con concurrencia baja (2-4 slots): con los ajustes recomendados (`-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`) se mantiene el beneficio en escenarios de pocos usuarios simultaneos.

## Benchmarks y rendimiento

Medicion del autor en run `NE-084-qwen38-27b-redhatai-mtbench80-v3`, RTX 4090, `llama.cpp` upstream, 80 prompts, greedy, `-c 4096`, KV cache `q8_0`, orden A/B/B/A balanceado por categoria, spread de baseline A/A del 2,12%.

| Brazo | tok/s ponderados | vs plano (IC bootstrap) | vs `ngram-mod` | Longitud de aceptacion | Divergencias de margen amplio |
|---|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frio) | 47,62 | baseline | — | — | — |
| `ngram-mod` | 49,51 | 1,040x | baseline | — | — |
| Unsloth MTP | 100,59 | 2,112x | — | 3,11 | — |
| IncoAI DFlash2 | 125,62 | 2,638x | — | 3,99 | — |
| RedHatAI DFlash2 Q4_K_M | 126,66 | 2,651x [2,543, 2,771] | 2,550x | 4,09 | 0 |
| RedHatAI DFlash2 Q8_0 | 122,00 | 2,554x [2,445, 2,676] | 2,456x | 4,09 | 0 |

Desglose por categoria para RedHatAI DFlash2 Q4_K_M:

| Categoria | vs plano | Longitud de aceptacion |
|---|---:|---:|
| coding | 2,426x | 3,71 |
| extraction | 3,247x | 5,02 |
| humanities | 2,197x | 3,36 |
| math | 3,276x | 5,11 |
| reasoning | 2,899x | 4,68 |
| roleplay | 2,525x | 3,88 |
| stem | 2,377x | 3,62 |
| writing | 2,692x | 4,12 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para el modelo objetivo ni para el borrador; los datos anteriores miden exclusivamente velocidad de decodificacion.

## Requisitos de hardware

- VRAM del borrador: Q4_K_M ocupa 1,17 GB en disco y Q8_0 2,11 GB; el coste en VRAM es similar mas la cache KV del draft, acotada por la ventana deslizante de 2048 tokens.
- Pico de VRAM medido con el sistema completo: 18.624 MiB con objetivo `Qwen3.8-27B-UD-Q4_K_M`, borrador ganador y KV cache `q8_0` a `-c 4096`.
- GPU recomendadas: RTX 4090 (24 GB) para el conjunto objetivo Q4_K_M mas borrador; el autor indica que el borrador de 1,7B puede caber en tarjetas mas pequenas, aunque el objetivo de 27B condiciona el requisito total.
- Cabe en GPU de consumo: si, en RTX 4090 con el objetivo a Q4_K_M y contexto de 4096; no se documenta viabilidad en tarjetas de 16 GB o menos con el objetivo completo.
- Despliegue: `llama.cpp` upstream build `b12377` o superior, con `llama-server` y los flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`, `-ngl 99 -ngld 99 -fa on`.
- Throughput medido: 126,66 tok/s ponderados (Q4_K_M) y 122,00 tok/s (Q8_0) frente a 47,62 tok/s en plano, en un solo usuario y decodificacion greedy.
- Concurrencia: para 2-4 slots se recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificacion plana por lotes es mas rapida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento medido (vs plano) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| RedHatAI DFlash2 Q4_K_M (este) | Draft DFlash2, 5 capas, block_size 8 | 1,98 B (safetensors) | ventana 2048 por capa | 2,651x, aceptacion 4,09 | apache-2.0 | GGUF en HF |
| IncoAI DFlash2 | Draft DFlash2 | no disponible | no disponible | 2,638x, aceptacion 3,99 | no disponible | mencionado en la model card |
| Unsloth MTP | Draft multi-token prediction | no disponible | no disponible | 2,112x, aceptacion 3,11 | no disponible | mencionado en la model card |
| `ngram-mod` | Especulacion por n-gramas (integrada en llama.cpp) | n/a | n/a | 1,040x | n/a | incluida en llama.cpp |

La comparativa se limita a los brazos medidos por el autor en el mismo servidor y build; no hay datos publicados de otros borradores DFlash2 para Qwen3.8-27B fuera de esta medicion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre el modelo objetivo `Qwen/Qwen3.8-27B` (o su cuantizacion) y `llama.cpp` build `b12377` o superior; no funciona en otros runtimes sin conversion.
- Alta concurrencia: con batching intenso la decodificacion plana por lotes supera al borrador; el beneficio se limita a uno o pocos usuarios simultaneos.
- Empates cercanos en greedy: la verificacion multi-fila puede invertir argmax en empates proximos dentro de matmuls cuantizados. El autor reporta 0 divergencias con margen de logit superior a 0,50 en las replicas secuenciales, pero el riesgo existe en prompts con margenes muy ajustados.
- Idiomas: el campo `language` del repo solo declara ingles; el comportamiento multilingue depende del modelo objetivo y no esta validado para el borrador.
- Sesgos y alucinacion: no documentados para el borrador; hereda los del modelo objetivo Qwen3.8-27B, sobre los que la model card no aporta informacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de desplegar en produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes; conviene reproducir la medicion antes de adoptarlo.
- El dato de parametros de safetensors (1.976.834.560) no coincide con la descripcion "1,7B" de la model card; conviene tratarlo como referencia aproximada del tamano del borrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF
- Modelo base (objetivo): https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base (borrador): https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- Cuantizacion del objetivo usada en las pruebas: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Sitio del autor: https://oneiron.dev
