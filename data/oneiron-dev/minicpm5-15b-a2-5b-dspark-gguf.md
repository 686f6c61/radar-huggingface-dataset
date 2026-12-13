# oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF

## Resumen

MiniCPM5-15B-A2.5B DSpark (GGUF, cuantizado) es un modelo borrador (draft model) para decodificacion especulativa, derivado del modelo DSpark oficial de OpenBMB asociado a MiniCPM5-15B-A2.5B. No es un modelo de chat autonomo: es un componente de aceleracion que se carga junto al modelo objetivo en llama.cpp para proponer tokens candidatos que el modelo grande verifica en paralelo, incrementando el throughput de generacion sin alterar la distribucion de salida en modo greedy.

Lo publica el usuario oneiron-dev como cuantizacion y recorte de vocabulario del DSpark BF16 original. La innovacion principal es el tratamiento asimetrico de precision: mantiene sin cuantizar la tabla de consulta `markov_w1` (F16) y la cabeza de confianza `conf_proj` (F32), mientras cuantiza el backbone transformer de 5 capas y la GEMV secuencial de Markov de 130.560 filas (`markov_w2.weight`) a Q4_0, Q4_K o Q8_0. Ademas anade cabezas reducidas `d2t` compatibles con llama.cpp de 65K, 98K, 114K y 130K tokens.

El resultado medido en una RTX 4090 con llama.cpp upstream es de 437,35 tok/s sobre 80 prompts de MT-Bench, un 1,507x respecto al modelo objetivo sin borrador y un 1,090x respecto al DSpark BF16 oficial, con 3,39 tokens aceptados por paso y cero divergencias greedy atribuibles al borrador. La licencia es Apache 2.0 y el formato es GGUF listo para `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con GEMV secuencial de Markov (`markov_w2`), tabla de consulta `markov_w1` y cabeza de confianza `conf_proj`; modelo borrador para decodificacion especulativa |
| Parametros totales | 659.566.081 (dato del repo safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_0, Q4_K, Q8_0 en el backbone y `markov_w2`; `markov_w1` en F16 y `conf_proj` en F32 sin cuantizar; variantes `Q4_0_DS2`, `Q4_K_M_DS2`, `Q4_0_MW2Q8`, `Q8_0_DS2` y cabezas `d2t` a 65K/98K/114K/130K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DSpark con `block_size=7` y 5 capas transformer. Su mecanismo central es una GEMV secuencial de Markov sobre una matriz `markov_w2` de 130.560 filas, apoyada en una tabla de consulta `markov_w1` y una cabeza de confianza `conf_proj` que estima la probabilidad de aceptacion de cada token propuesto. Esta estructura permite generar borradores multi-token por paso que el modelo objetivo valida en una sola pasada.

La cuantizacion de oneiron-dev preserva la precision de los componentes sensibles (`markov_w1` en F16, `conf_proj` en F32) y solo comprime el backbone y `markov_w2`. Las variantes con sufijo `d2t` incorporan cabezas de borrador reducidas nativas de llama.cpp, que emparejan una LM head Q4_0 con una porcion recortada de `markov_w2`, reduciendo el coste de la proyeccion sobre el vocabulario. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa sobre MiniCPM5-15B-A2.5B en llama.cpp upstream, con `--spec-type draft-dspark`.
- Generacion de borradores multi-token (hasta 5 tokens por paso con `--spec-draft-n-max 5`).
- Estimacion de confianza por token mediante `conf_proj` para filtrar propuestas poco probables.
- Compatibilidad con decodificacion greedy y con muestreo no greedy (T=1.0, top_p=0.95, top_k=20).
- Soporte de cabezas de vocabulario reducido (`d2t` 65K/98K/114K/130K) para menor uso de VRAM.
- Idiomas: ingles y chino (heredados del modelo objetivo).
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo candidatos para el modelo objetivo.

## Casos de uso

- Servicio de inferencia de MiniCPM5-15B-A2.5B con mayor throughput: cargar el borrador con `-md` y `--spec-type draft-dspark` eleva la generacion de 290 a 437 tok/s en RTX 4090, util para APIs con muchos usuarios concurrentes.
- Despliegue en una sola GPU consumer: el par objetivo Q4_K_M mas borrador Q4_0_MW2Q8 ocupa 10.118 MiB de VRAM pico, por lo que cabe en una RTX 4090 de 24 GB con margen para cache KV q8_0.
- Cargas de trabajo de matematicas y extraccion de datos: son las categorias con mayor ganancia medida (530,41 tok/s y 508,70 tok/s, 1,827x y 1,756x respectivamente), ideales para pipelines de parsing y resolucion de problemas.
- Generacion de codigo en produccion: 453,57 tok/s (1,561x) en la categoria coding, adecuado para asistentes de autocompletado o generacion de tests en CI/CD.
- Reduccion de coste en batch offline: al multiplicar por 1,5 el throughput del mismo hardware, disminuye el tiempo de procesos de sintesis, resumen o clasificacion a gran escala.
- Experimentacion con decodificacion especulativa: sirve como referencia para medir el impacto de cuantizar `markov_w2` frente a mantenerlo en BF16, con variantes Q4_0, Q4_K y Q8_0 ya empaquetadas.

## Benchmarks y rendimiento

Resultados medidos en RTX 4090 con llama.cpp upstream, 80 prompts de MT-Bench, decodificacion greedy, cache KV q8_0, orden A/B/B/A con dos baselines en frio (dispersion A/A del 0,04%).

| Armazon | tok/s ponderados | vs plano | vs BF16 oficial | Long. aceptada | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones) | 290,30 | baseline | — | — | — |
| `ngram-mod` | 319,18 | 1,099x | — | — | — |
| DSpark BF16 oficial | 401,15 | 1,382x | baseline | 3,41 | 10.656 |
| Q8_0 publico (dbstraffin) | 426,38 | 1,469x | — | 3,40 | 10.262 |
| Q4_K_M publico (dbstraffin) | 429,20 | 1,478x | — | 3,37 | 10.066 |
| Q4_0_DS2 | 434,56 | 1,497x | 1,083x | 3,38 | 10.102 |
| Q4_K_M_DS2 | 431,22 | 1,485x | 1,075x | 3,38 | 10.112 |
| Q4_0_MW2Q8 | 437,35 | 1,507x | 1,090x | 3,39 | 10.118 |
| Q4_0_DS2 + d2t-65K | 429,43 | 1,479x | 1,071x | 3,41 | 10.166 |
| Q4_0_DS2 + d2t-98K | 435,93 | 1,502x | 1,087x | 3,49 | 10.208 |
| Q4_0_DS2 + d2t-114K | 436,35 | 1,503x | 1,088x | 3,51 | 10.228 |
| Q4_0_DS2 + d2t-130K | 436,28 | 1,503x | 1,088x | 3,52 | 10.246 |
| Q4_K_M_DS2 + d2t-98K | 434,21 | 1,496x | 1,082x | 3,49 | 10.216 |
| Q4_0_MW2Q8 + d2t-98K | 435,84 | 1,501x | 1,087x | 3,49 | 10.220 |
| Q8_0_DS2 + d2t-98K | 428,26 | 1,475x | 1,068x | 3,56 | 10.488 |

Desglose por categoria del ganador (Q4_0_MW2Q8):

| Categoria | tok/s ponderados | vs plano | Long. aceptada |
|---|---:|---:|---:|
| coding | 453,57 | 1,561x | 3,54 |
| extraction | 508,70 | 1,756x | 4,01 |
| humanities | 378,69 | 1,304x | 2,90 |
| math | 530,41 | 1,827x | 4,20 |
| reasoning | 451,58 | 1,556x | 3,51 |
| roleplay | 396,59 | 1,367x | 3,04 |
| stem | 378,51 | 1,303x | 2,90 |
| writing | 450,93 | 1,553x | 3,49 |

Con muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): 373,80 tok/s frente a 290,40 del objetivo plano (1,287x, 2,93 tokens aceptados).

## Requisitos de hardware

- VRAM del borrador: aproximadamente 880 MiB de sobrecoste sobre el objetivo (10.118 MiB pico con objetivo Q4_K_M y cache KV q8_0, frente a 9.238 MiB del objetivo solo).
- GPU recomendada: RTX 4090 (medicion oficial); cualquier GPU con al menos 12 GB libres tras cargar el objetivo.
- Cabe en GPU consumer: si, en RTX 4090 y en tarjetas de 16 GB o mas con objetivo cuantizado y contexto moderado.
- Despliegue: llama.cpp upstream con soporte `minicpm5_moe` y `--spec-type draft-dspark`; se usa `llama-server` con `-md` para el borrador. No se indica soporte para vLLM, TGI u Ollama.
- Throughput medido: 437,35 tok/s en greedy y 373,80 tok/s con muestreo; latencia no reportada.
- Flags relevantes: `-ngl 99 -ngld 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --spec-draft-n-max 5 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | tok/s (RTX 4090) | Licencia | Formato |
|---|---|---|---:|---:|---|---|
| oneiron-dev DSpark Q4_0_MW2Q8 | Borrador DSpark cuantizado | 659,6 M | no disponible | 437,35 | Apache 2.0 | GGUF |
| DSpark BF16 oficial (openbmb) | Borrador DSpark | no disponible | no disponible | 401,15 | Apache 2.0 | GGUF/safetensors |
| dbstraffin Q4_K_M | Borrador DSpark cuantizado | no disponible | no disponible | 429,20 | Apache 2.0 | GGUF |
| `ngram-mod` | Borrador n-gramas de llama.cpp | no aplica | no aplica | 319,18 | MIT (llama.cpp) | integrado |

La ventaja del modelo de oneiron-dev es de entre el 1,9% y el 9% sobre los borradores DSpark alternativos, con menor divergencia greedy (cero casos) y precision selectiva por componente.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere MiniCPM5-15B-A2.5B como objetivo y llama.cpp upstream con soporte `minicpm5_moe` y `draft-dspark`; no funciona en versiones sin esos parches.
- Solo soporta ingles y chino, heredado del modelo objetivo.
- Sesgos y alucinaciones del modelo objetivo no se corrigen con el borrador; la verificacion del objetivo mantiene la distribucion en greedy, pero el muestreo no greedy reduce la ganancia a 1,287x.
- El recorte de vocabulario `d2t` puede degradar la aceptacion en dominios con tokens fuera del subconjunto recortado; las variantes completas (sin `d2t`) rinden mejor en el benchmark.
- Los resultados se han medido en una unica GPU (RTX 4090) y un unico conjunto (MT-Bench 80); el rendimiento en otras GPU o contextos largos no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base y del propio llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Borrador DSpark oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- GGUF oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- GGUF del objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Cuantizaciones publicas alternativas: https://huggingface.co/dbstraffin/MiniCPM5-DSpark-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
