# zenlm/zen7-35b-a3b-mlx-2bit-r1

## Resumen

Zen 7 35B-A3B MLX 2-bit r1 es una build cuantizada en formato MLX, pensada para Apple Silicon, del modelo MoE Zen 7 35B-A3B desarrollado por Zen LM, proyecto conjunto de Hanzo AI y Zoo Labs Foundation. El identificador indica una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos, pero la model card no desglosa el reparto real por tensor, por lo que esos datos deben tratarse como orientativos.

La peculiaridad de esta revision es la asignacion mixta de precision: mantiene los expertos enrutados de las capas 0-14 a 2 bits, sube los expertos de las capas 15-39 a 3 bits y las tablas de n-gramas a 3 bits, con atencion, embeddings, cabeza y capas compartidas a 4 bits y capas densas de alineacion a 8 bits. Todo el peso se mezcla a partir de dos builds ya publicados, sin reentrenamiento ni nueva cuantizacion.

Es relevante porque consigue el mismo tamano que la build de 2 bits (21,72 GiB frente a 21,76 GiB) con una mejora medida de 17,3 puntos en el panel A y 14,6 puntos en el panel B de MMLU-Pro de ciencias, con significancia estadistica frente a la build de 2 bits. Aun asi, el propio autor la marca como pre-release pendiente de certificacion independiente y recomienda la build de 3 bits r1 si hay 1,4 GiB libres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer con capas densas de alineacion; layout mixto de cuantizacion MLX |
| Parametros totales | 35B segun el identificador; recuento no verificado por el autor |
| Parametros activos | 3B segun el identificador (A3B); recuento no verificado |
| Longitud de contexto | No disponible (los paneles de evaluacion usaron topes de 192 y 256 tokens) |
| Tipos de cuantizacion | Mixta: expertos enrutados 2 bits (capas 0-14) y 3 bits (capas 15-39); tablas n-gram 3 bits; atencion/embedding/head/shared 4 bits; capas densas de alineacion 8 bits |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tamano de repo 23,3 GB |

## Arquitectura y entrenamiento

El modelo base Zen 7 35B-A3B es un MoE con expertos enrutados y capas densas de alineacion en el tramo final (capas 24-39 a 8 bits). Esta build no entrena nada: cada tensor se copia sin cambios desde `zenlm/zen7-35b-a3b-mlx-2bit@40e3a165` o desde `zenlm/zen7-35b-a3b-mlx-3bit@5e0b1c6a`, segun el reparto indicado en `recipe.json`, y los digests de todos los ficheros estan en `files.sha256`.

La innovacion es de asignacion de precision: al mover las tablas n-gram de 4 a 3 bits se liberan 2,4 GiB que se gastan en un tercer bit para los expertos de las ultimas 25 capas (15-39). La eleccion del reparto se hizo sobre el panel A y se valido una sola vez sobre el panel B, sin preguntas compartidas. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de tipo instruccion (pipeline `text-generation`).
- Razonamiento en dominio cientifico: fisica, quimica y biologia medidas en MMLU-Pro con opcion multiple.
- Capacidad multilingue declarada para ingles, chino y otros idiomas.
- Modo con razonamiento visible: la model card menciona thinking on/off, aunque las metricas publicadas son con thinking off.
- Compatibilidad con motores MLX y con `hanzo-engine` 1.7.118 (probado) para servido local.
- No hay datos publicados sobre tool calling, function calling, uso de agentes, vision, audio ni codigo.

## Casos de uso

- Ayudante cientifico en local sobre Mac: el modelo cabe en un unico equipo Apple Silicon de 24 GiB o mas y puede responder preguntas de ciencias con material de referencia corto (192-256 tokens en la evaluacion) sin salir del portatil.
- Prototipado de asistentes conversacionales privados: al ejecutarse con un runtime MLX sobre Apple Silicon, los datos no salen de la maquina, lo que encaja en entornos con politica de confidencialidad estricta.
- Resumen y clasificacion de documentos cortos: la ventana usada en las pruebas es reducida, por lo que el caso realista es dividir documentos en fragmentos y clasificarlos o resumirlos de forma iterativa.
- Generacion de contenido en ingles y chino: el modelo declara soporte para ambos idiomas, adecuado para tareas de redaccion y traduccion asistida de baja complejidad.
- Servidor de desarrollo con `hanzo-engine serve`: el flujo documentado (`hf download` + `hanzo-engine serve -m`) permite levantar una API local de inferencia para pruebas de integracion.
- Evaluacion de estrategias de cuantizacion mixta: el repositorio incluye `recipe.json` y `files.sha256`, lo que lo convierte en referencia reproducible para investigar asignaciones de bits por tensor en MoE.

## Benchmarks y rendimiento

MMLU-Pro, preguntas de ciencias con prompt de opcion multiple de leaderboard, letra leida de la respuesta escrita, thinking off, temperatura 0, mismo binario de motor y mismas preguntas para todas las builds.

| Build | GiB | Panel A (150, tope 192) | Panel B (150 nuevas, tope 256) |
|---|---:|---:|---:|
| 2 bits | 21,76 | 48,0% | 54,7% |
| 2 bits r1 (esta build) | 21,72 | 65,3% | 69,3% |
| 3 bits | 22,83 | 42,7% | 60,7% |
| 3 bits r1 | 23,12 | 67,3% | 72,0% |

Comparaciones declaradas por el autor:

| Comparacion | Resultado | Aciertos/fallos | McNemar exacto |
|---|---|---|
| Panel A vs 2 bits | 65,3% vs 48,0% | 36 ganadas, 10 perdidas | p = 0,00016 |
| Panel B vs 2 bits | 69,3% vs 54,7% | 29 ganadas, 7 perdidas | p = 0,00031 |
| Panel B vs 3 bits | 69,3% vs 60,7% | 27 ganadas, 14 perdidas | p = 0,06 |
| Panel B vs 3 bits r1 | 69,3% vs 72,0% | 12 ganadas, 16 perdidas | p = 0,57 |
| Paneles agrupados (300) vs 2 bits | 67,3% vs 51,3% | 65 ganadas, 17 perdidas | p = 9e-8 |
| Paneles agrupados (300) vs 3 bits | 67,3% vs 51,7% | 69 ganadas, 22 perdidas | p = 8e-7 |
| Paneles agrupados (300) vs 3 bits r1 | 67,3% vs 69,7% | 29 ganadas, 36 perdidas | p = 0,46 |

No hay resultados publicados de codigo, matematicas, tareas agenticas ni de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: repositorio de 23,3 GB; la build ocupa 21,72 GiB de pesos en memoria.
- VRAM/unificada: los pesos son de 21,72 GiB, por lo que se necesita memoria unificada de al menos 24 GiB para inferencia en Apple Silicon; con 32 GiB o mas queda margen para KV cache y overhead del runtime.
- No esta pensado para GPU CUDA: el formato es MLX y el runtime probado es `hanzo-engine` 1.7.118.
- Equipos objetivo: Mac con Apple Silicon de 24 GiB o mas (M2/M3/M4 Pro, Max y Ultra). En GPU consumer NVIDIA no hay soporte documentado en esta build.
- Motores: `hanzo-engine` (probado); otros runtimes MLX se esperan compatibles por compartir layout mixto con la build de 2 bits, pero no se han probado.
- Requisito de kernel: servir las capas de expertos a 3 bits requiere un motor cuyos kernels Metal incluyan la reduccion de expertos a 3 bits; los motores compilados sin el compilador de Metal necesitan aplicar el arreglo en la lista de kernels del motor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro ciencias (panel B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen7-35b-a3b-mlx-2bit-r1 | 35B totales / 3B activos (no verificado) | No disponible | 69,3% | Apache-2.0 | MLX, Apple Silicon, 21,72 GiB |
| zen7-35b-a3b-mlx-2bit | 35B totales / 3B activos (no verificado) | No disponible | 54,7% | Apache-2.0 | MLX, Apple Silicon, 21,76 GiB |
| zen7-35b-a3b-mlx-3bit | 35B totales / 3B activos (no verificado) | No disponible | 60,7% | Apache-2.0 | MLX, Apple Silicon, 22,83 GiB |
| zen7-35b-a3b-mlx-3bit-r1 | 35B totales / 3B activos (no verificado) | No disponible | 72,0% | Apache-2.0 | MLX, Apple Silicon, 23,12 GiB |

No hay datos comparativos con modelos de otros proveedores en la informacion disponible; solo se dispone de las cuatro builds del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- Evaluacion muy limitada: dos paneles de 150 preguntas de fisica, quimica y biologia. Codigo, matematicas y tareas agenticas no estan medidos.
- Todas las metricas son con thinking off; con thinking on los resultados y la brecha frente a otras builds pueden variar.
- La build esta en estado pre-release, pendiente de certificacion independiente `hanzo-gate` (12/12 y recibios `eval_receipts/*.json`) entre formatos emparejados.
- El recuento de parametros (35B/3B) proviene del identificador y no esta verificado por el autor; no debe usarse para inferir VRAM a partir de el. Cualquier estimacion debe partir de los 21,72 GiB de pesos.
- Al estar mezclada a partir de dos builds, la reproducibilidad depende de `recipe.json` y `files.sha256`; no hay entrenamiento ni cuantizacion nuevos que respalden el reparto mas alla de los datos publicados.
- Riesgo de alucinacion habitual en modelos generativos: no hay evaluaciones de fidelidad, calibracion ni seguridad en la informacion disponible.
- Sesgos por idioma: el soporte se declara para ingles y chino; el castellano no figura en la lista de idiomas soportados.
- Contexto no documentado: los topes de 192 y 256 tokens usados en la evaluacion son muy reducidos y no garantizan buen comportamiento en ventanas largas.
- Dependencia de kernel Metal: sin los kernels de expertos a 3 bits, el servido de las capas 15-39 puede fallar o no estar soportado.
- Licencia Apache-2.0: uso comercial permitido, pero las atribuciones upstream deben conservarse segun `NOTICE`.
- El autor recomienda la build `zenlm/zen7-35b-a3b-mlx-3bit-r1` cuando haya 1,4 GiB de memoria adicional disponible; esta build es una alternativa de compromiso, no la de maxima calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit-r1
- Build de referencia de 2 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Build de 3 bits: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Build recomendada de 3 bits r1: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit-r1
- Proyecto Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
