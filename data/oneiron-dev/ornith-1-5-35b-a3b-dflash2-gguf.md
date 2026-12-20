# oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF

## Resumen

Ornith-1.5-35B-A3B-DFlash2-GGUF es un modelo borrador (draft model) cuantizado en formato GGUF para decodificacion especulativa sobre el modelo base `ornith-ai/Ornith-1.5-35B-A3B`. Lo publica el usuario `oneiron-dev` y esta pensado para usarse junto al modelo objetivo en `llama.cpp` mediante el tipo de especulacion `draft-dflash2`, acelerando la generacion sin modificar el motor ni el cliente.

El borrador emplea la arquitectura DFlash2: `block_size=16`, 6 capas de ventana deslizante y 8 taps sobre capas del modelo objetivo. Se ha convertido desde `jzinno/Ornith-1.5-35B-A3B-DFlash2` con `convert_hf_to_gguf.py` y se distribuye con recorte de vocabulario (VocaTrim, `d2t`) para reducir el coste del cabezal de prediccion. El repo ocupa 4,4 GB y los metadatos del Hub indican 660.534.784 parametros en los pesos.

Su relevancia practica es directa: en una RTX 4090 con el objetivo `Ornith-1.5-35B-A3B-IQ4_XS`, la variante `d2t98k-Q4_0` pasa de 216,15 tok/s en modo normal a 339,30 tok/s (1,570x) con 3,25 tokens aceptados por paso y 20.148 MiB de VRAM pico. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (borrador especulativo con ventana deslizante; `block_size=16`, 6 capas, 8 target taps) |
| Parametros totales | 660.534.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0 (cuerpo `Q4_0_D2` con selector y convolucion causal en F16; cabezal VocaTrim Q4_0); tambien Q8_0 y Q4_K_M en variantes full vocab |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 4,4 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B (relacion: drafter) |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo no es un generador autonomo, sino un borrador especulativo DFlash2 disenado para proponer bloques de tokens que el modelo objetivo `Ornith-1.5-35B-A3B` verifica en una sola pasada. La configuracion indicada es `block_size=16`, 6 capas de ventana deslizante y 8 taps sobre capas concretas del objetivo (mapeo 1-based), con secciones de dimension M-RoPE y metadatos de tokenizer copiados literalmente del objetivo. La conversion se hizo con `convert_hf_to_gguf.py` de `llama.cpp` a partir de `jzinno/Ornith-1.5-35B-A3B-DFlash2`.

La innovacion principal es el recorte de vocabulario VocaTrim (`d2t`), que reduce el cabezal de prediccion a 65.536 o 98.304 tokens en lugar del vocabulario completo, bajando el coste de memoria y de computo del borrador. El cuerpo `Q4_0_D2` mantiene en F16 el selector y las proyecciones de convolucion causal. No se han publicado detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO para el borrador.

## Capacidades

- Generacion de texto especulativa como borrador de `Ornith-1.5-35B-A3B` en `llama.cpp` con `--spec-type draft-dflash2`.
- Propuesta de hasta 4 tokens en paralelo (`--spec-draft-n-max 4`), verificados en una pasada por el objetivo.
- Compatible con decodificacion greedy y con muestreo no greedy (`--spec-draft-sampling probabilistic`).
- Sin dependencias de parches en el motor ni cambios en el cliente.
- Uso con cualquier GGUF compatible de `Ornith-1.5-35B-A3B` (el ejemplo usa `IQ4_XS`).
- Soporte de cache KV cuantizada (`q8_0`) y `flash attention` (`-fa on`).
- No es un modelo conversacional por si mismo: no genera respuestas finales, solo candidatos para el objetivo.

## Casos de uso

- Servidores de inferencia en produccion: desplegar `llama-server` con el objetivo `Ornith-1.5-35B-A3B-IQ4_XS` y este borrador con `-md` para subir el throughput de 216 a 339 tok/s en una RTX 4090, con un sobrecoste de 1.740 MiB de VRAM sobre el objetivo.
- Generacion de codigo asistida: la categoria `coding` alcanza 376,95 tok/s (1,743x) con 3,67 tokens aceptados por paso, lo que reduce la latencia percibida en autocompletado y edicion de codigo.
- Extraccion estructurada de datos: la categoria `extraction` llega a 395,45 tok/s (1,834x) con 3,85 tokens aceptados, adecuada para pipelines que procesan muchos documentos cortos.
- Razonamiento matematico por lotes: la categoria `math` alcanza 422,87 tok/s (1,957x) con 4,14 tokens aceptados, el mejor caso del benchmark, util en evaluaciones y generacion de soluciones paso a paso.
- Chat conversacional de baja latencia: en `roleplay` y `writing` la ganancia es menor (1,320x y 1,453x) pero sigue siendo positiva, por lo que sirve para reducir el tiempo hasta el primer token en aplicaciones interactivas.
- Evaluacion comparativa de motores: usar este borrador como referencia reproducible para medir el impacto de la decodificacion especulativa DFlash2 frente a `ngram-mod` o DFlash v1 en un mismo hardware.
- Despliegue en GPU de consumo: con 20.148 MiB de VRAM pico en una RTX 4090 (24 GB), cabe en una unica GPU consumer de gama alta sin necesidad de A100 o H100.

## Benchmarks y rendimiento

Resultados en `question.jsonl` (80 prompts de MT-Bench, 8 categorias equilibradas, decodificacion greedy, un usuario, cache KV `q8_0`, RTX 4090, `llama.cpp` upstream, `--spec-draft-n-max 4`):

| Brazo | tok/s ponderado | vs Plain | vs ngram-mod | vs DFlash v1 Q8_0 | Long. aceptada | VRAM pico (MiB) | Divergencias |
|---|---:|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 216,15 | baseline | — | — | — | — | — |
| `ngram-mod` | 215,06 | 0,995x | baseline | — | — | — | — |
| DFlash v1 `Q8_0` | 319,70 | 1,479x | — | baseline | 3,07 | — | — |
| DFlash2 externo `F16` | 311,19 | 1,440x | — | — | 3,22 | — | — |
| DFlash2 Q8_0 (vocab completo) | 325,56 | 1,506x | 1,514x | 1,018x | 3,27 | 19.904 | 0 |
| DFlash2 Q4_K_M (vocab completo) | 330,50 | 1,529x | 1,537x | 1,034x | 3,26 | 19.660 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 333,21 | 1,542x | 1,549x | 1,042x | 3,19 | 20.112 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q8_0 | 335,87 | 1,554x | 1,562x | 1,051x | 3,24 | 20.244 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 339,30 | 1,570x | 1,578x | 1,061x | 3,25 | 20.148 | 0 |

Desglose por categoria de la variante ganadora (`d2t-98K Q4_0`):

| Categoria | tok/s ponderado | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| coding | 376,95 | 1,743x | 3,67 |
| extraction | 395,45 | 1,834x | 3,85 |
| humanities | 294,90 | 1,363x | 2,79 |
| math | 422,87 | 1,957x | 4,14 |
| reasoning | 354,98 | 1,641x | 3,42 |
| roleplay | 285,34 | 1,320x | 2,68 |
| stem | 318,82 | 1,476x | 3,04 |
| writing | 314,20 | 1,453x | 2,97 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo normal 215,86 tok/s; borrador greedy 311,80 tok/s (1,444x, 2,98 tokens aceptados); borrador probabilistico 305,03 tok/s (1,413x, 2,91 tokens aceptados).

No se han publicado resultados de benchmarks de calidad del modelo base en la informacion disponible; las cifras anteriores miden exclusivamente la aceleracion de la decodificacion especulativa.

## Requisitos de hardware

- VRAM pico medida: 20.148 MiB con objetivo `IQ4_XS`, borrador ganador y cache KV `q8_0`; el objetivo solo consume 18.408 MiB, por lo que el borrador anade 1.740 MiB.
- GPU recomendada: RTX 4090 (24 GB) es el hardware de referencia del benchmark; no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU consumer de gama alta con al menos 21 GB libres; no cabe en GPU consumer de 16 GB o menos con esta configuracion de cache.
- Despliegue: `llama.cpp` (binario `llama-server`) con soporte de `--spec-type draft-dflash2`; requiere `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput estimado: 339,30 tok/s de media ponderada en MT-Bench 80; rango de 285,34 tok/s (roleplay) a 422,87 tok/s (math).
- Latencia: no disponible de forma explicita; el throughput y la longitud aceptada de 3,25 tokens por paso implican una reduccion de aproximadamente 36% en el tiempo de generacion respecto al objetivo sin borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-DFlash2-GGUF (este) | Borrador DFlash2 GGUF | 660.534.784 parametros, repo 4,4 GB | no disponible | 339,30 (1,570x) | apache-2.0 | Hugging Face, `oneiron-dev` |
| Ornith-1.5-35B-A3B-DFlash-GGUF (DFlash v1 Q8_0) | Borrador DFlash v1 | no disponible | no disponible | 319,70 (1,479x) | no disponible | Hugging Face, `na0x2c6` |
| Ornith-1.5-35B-A3B-DFlash2-draft-GGUF (F16) | Borrador DFlash2 sin cuantizar | no disponible | no disponible | 311,19 (1,440x) | no disponible | Hugging Face, `Cobra91310` |
| `ngram-mod` (integrado en llama.cpp) | Borrador basado en n-gramas | — | — | 215,06 (0,995x) | — | Incluido en llama.cpp |

La variante de este repositorio supera a DFlash v1 Q8_0 en un 6,1% y al DFlash2 F16 externo en un 9,0%, con 0 divergencias especificas del borrador en todos los brazos medidos.

## Limitaciones y advertencias

- Es un borrador especulativo, no un modelo autonomo: no puede usarse para generar respuestas sin el modelo objetivo `Ornith-1.5-35B-A3B`.
- Requiere una version de `llama.cpp` que soporte `--spec-type draft-dflash2`; versiones anteriores no cargaran el borrador.
- El unico idioma declarado es ingles; el comportamiento en otros idiomas no esta documentado.
- Las ganancias dependen de la categoria: en roleplay (1,320x) y humanities (1,363x) la aceleracion es notablemente menor que en math (1,957x) o extraction (1,834x).
- Con muestreo no greedy la ganancia baja de 1,570x a 1,413x-1,444x segun el modo de muestreo del borrador.
- El benchmark se ha medido unicamente en una RTX 4090 con objetivo `IQ4_XS` y cache KV `q8_0`; el rendimiento en otros objetivos, cuantizaciones o GPU no esta verificado.
- No se han publicado datos sobre sesgos, tasa de alucinacion ni calidad del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo objetivo `ornith-ai/Ornith-1.5-35B-A3B` antes de desplegar en produccion.
- El repo tiene 0 likes y 2.331 descargas en el momento de la consulta; es un artefacto reciente (creado el 13 de diciembre de 2026) sin historial extenso de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-35B-A3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Borrador DFlash2 de origen: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Objetivo GGUF de referencia: https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- DFlash v1 GGUF: https://huggingface.co/na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF
- DFlash2 F16 externo: https://huggingface.co/Cobra91310/Ornith-1.5-35B-A3B-DFlash2-draft-GGUF
