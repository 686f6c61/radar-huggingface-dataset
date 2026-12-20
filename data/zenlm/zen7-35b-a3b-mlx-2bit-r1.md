# zenlm/zen7-35b-a3b-mlx-2bit-r1

## Resumen

Zen 7 35B-A3B MLX 2-bit r1 es una reconstruccion de cuantizacion mixta del modelo Zen 7 35B-A3B en formato MLX, orientada a ejecucion en Apple Silicon. Lo publica la organizacion zenlm (con etiquetas que apuntan a hanzo-ai y zoo-labs) y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura identificada como `qwen4_moe`, disenado para generacion de texto conversacional en ingles y chino.

La particularidad de esta variante no es un reentrenamiento, sino una reasignacion de bits entre tensores: parte del build de 2 bits y del build de 3 bits ya publicados y recompone un checkpoint hibrido de 21,72 GiB en el que los expertos enrutados de las capas 0-14 se quedan en 2 bits, los de las capas 15-39 suben a 3 bits, las tablas n-gram pasan a 3 bits y la atencion, embeddings, cabeza y capas compartidas se mantienen en 4 bits, con las capas de alineacion densas de 24-39 en 8 bits. El resultado es un checkpoint del mismo tamano que el build de 2 bits pero con una mejora sustancial en preguntas de ciencia medidas con thinking desactivado.

Es relevante ahora porque demuestra una via practica de mejorar modelos cuantizados sin reentrenar: reasignar presupuesto de bits hacia las capas que mas contribuyen a la calidad, manteniendo el peso en disco practicamente identico (21,72 GiB frente a 21,76 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen4_moe`), con capas de alineacion densas |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 2 bits (expertos enrutados capas 0-14), 3 bits (expertos capas 15-39 y tablas n-gram), 4 bits (atencion, embedding, cabeza, capas compartidas), 8 bits (capas densas de alineacion 24-39) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamano de repo 23,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de tipo `qwen4_moe`, con expertos enrutados por capa y un conjunto de capas densas de alineacion en el tramo final (capas 24-39). El checkpoint distribuido no introduce entrenamiento nuevo: cada tensor se toma sin modificar de uno de dos builds previamente publicados, `zenlm/zen7-35b-a3b-mlx-2bit@40e3a165` y `zenlm/zen7-35b-a3b-mlx-3bit@5e0b1c6a`, segun se detalla en el fichero `recipe.json` del repositorio. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo fases de RLHF o DPO.

La innovacion tecnica es la asignacion heterogenea de bits. Las tablas n-gram se mantienen a 3 bits porque, segun la model card, no pierden nada respecto a 4 bits, lo que libera 2,4 GiB; ese presupuesto se reinvierte en un tercer bit para los expertos de las ultimas 25 capas. La seleccion de la asignacion se hizo sobre el panel A y se evaluo una sola vez sobre el panel B, que no comparte preguntas con el primero. El repositorio incluye `files.sha256` con el digest de cada fichero para verificar la integridad de la mezcla.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue declarado en las etiquetas.
- Razonamiento de tipo multiple-choice en dominios cientificos (fisica, quimica y biologia), medido en los paneles de evaluacion del autor.
- Modo de razonamiento con thinking, con etiquetas think; las mediciones publicadas se hicieron con thinking desactivado.
- Arquitectura MoE con aproximadamente 3B de parametros activos sobre 35B totales, lo que reduce el coste computacional por token.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni generacion de codigo en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el checkpoint ocupa 21,72 GiB y se sirve con `hanzo-engine`, lo que permite ejecutar un modelo de 35B totales en un equipo de sobremesa con memoria unificada suficiente, sin GPU dedicada.
- Razonamiento cientifico en el dispositivo: para preguntas de fisica, quimica y biologia en formato de opcion multiple, donde el modelo alcanza un 67,3% agregado en los 300 items de los paneles del autor, frente al 51,3% del build de 2 bits.
- Prototipado y evaluacion de tecnicas de cuantizacion: el repositorio sirve como caso de estudio reproducible de asignacion heterogenea de bits, con `recipe.json` y `files.sha256` para auditar la mezcla.
- Despliegue en entornos con memoria unificada limitada: al mantener el mismo tamano que el build de 2 bits (21,72 frente a 21,76 GiB) pero con mejor calidad, es la opcion preferible cuando no hay 1,4 GiB libres para el build de 3 bits r1.
- Procesamiento de texto bilingue ingles-chino en local: util para traduccion, resumen o generacion en ambos idiomas sin enviar datos a servicios externos.
- Experimentacion academica con modelos MoE cuantizados: permite comparar el efecto de la profundidad de cuantizacion por capa sobre la calidad, usando los cuatro builds publicados como linea base.

## Benchmarks y rendimiento

Los unicos datos publicados son sobre MMLU-Pro de ciencia, con prompt de opcion multiple, lectura de la letra de la respuesta escrita, thinking desactivado, temperatura 0 y el mismo binario de motor para todos los builds.

| Build | GiB | Panel A (150 preguntas, cap 192) | Panel B (150 nuevas, cap 256) |
|---|---:|---:|---:|
| 2-bit | 21,76 | 48,0% | 54,7% |
| 2-bit r1 (este build) | 21,72 | 65,3% | 69,3% |
| 3-bit | 22,83 | 42,7% | 60,7% |
| 3-bit r1 | 23,12 | 67,3% | 72,0% |

Contrastes estadisticos reportados por el autor:

| Comparacion | Panel | Resultado | Gana/Pierde | p (McNemar exacto) |
|---|---|---|---|---|
| 2-bit r1 vs 2-bit | A | 65,3% vs 48,0% | 36 / 10 | 0,00016 |
| 2-bit r1 vs 2-bit | B | 69,3% vs 54,7% | 29 / 7 | 0,00031 |
| 2-bit r1 vs 3-bit | B | 69,3% vs 60,7% | 27 / 14 | 0,06 |
| 2-bit r1 vs 3-bit r1 | B | 69,3% vs 72,0% | 12 / 16 | 0,57 |
| 2-bit r1 vs 2-bit | A+B (300) | 67,3% vs 51,3% | 65 / 17 | 9e-8 |
| 2-bit r1 vs 3-bit | A+B (300) | 67,3% vs 51,7% | 69 / 22 | 8e-7 |
| 2-bit r1 vs 3-bit r1 | A+B (300) | 67,3% vs 69,7% | 29 / 36 | 0,46 |

No hay resultados publicados de MMLU completo, HumanEval, GSM8K ni otras tareas; la model card indica explicitamente que codigo, matematicas y tareas agenticas no se han medido.

## Requisitos de hardware

- El checkpoint ocupa 21,72 GiB en disco; el repo completo pesa 23,3 GB. La inferencia requiere memoria unificada de al menos ese orden mas el overhead del runtime, por lo que en la practica hace falta un Mac con 32 GB de memoria unificada o superior.
- Orientado a Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA ni AMD.
- Motor de referencia: `hanzo-engine` 1.7.118, con el que se hicieron las mediciones. La model card indica que otros runtimes MLX deberian cargarlo igual que el build de 2 bits (misma disposicion mixta), pero no se ha probado.
- Las capas de expertos a 3 bits requieren un motor cuyos kernels Metal incluyan el reduce de expertos a 3 bits; los motores compilados sin el compilador de Metal necesitan el parche indicado en la lista de fuentes de kernels del motor.
- Latencia y throughput: no disponibles.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el formato MLX no es directamente compatible con esos motores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (panel A+B, 300 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen7-35b-a3b-mlx-2bit-r1 (este) | 35B, ~3B activos | no disponible | 67,3% | Apache 2.0 | HF, MLX |
| zen7-35b-a3b-mlx-2bit | 35B, ~3B activos | no disponible | 51,3% | Apache 2.0 | HF, MLX |
| zen7-35b-a3b-mlx-3bit | 35B, ~3B activos | no disponible | 51,7% | Apache 2.0 | HF, MLX |
| zen7-35b-a3b-mlx-3bit-r1 | 35B, ~3B activos | no disponible | 69,7% | Apache 2.0 | HF, MLX |

La diferencia entre este build y el 3-bit r1 (67,3% frente a 69,7%) no es resoluble con la muestra de 300 preguntas (p = 0,46), y el 3-bit r1 ocupa 1,4 GiB mas. No se dispone de datos para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La evaluacion se limita a dos paneles de 150 preguntas de fisica, quimica y biologia; codigo, matematicas y tareas agenticas no estan medidos.
- Todos los resultados son con thinking desactivado; con thinking activado las puntuaciones y la brecha frente a otros builds pueden cambiar.
- La asignacion de bits se eligio sobre el panel A y se valido en un unico panel B de 150 preguntas; el tamano de muestra no permite resolver diferencias por debajo de aproximadamente 2-3 puntos porcentuales.
- El recuento de parametros del nombre (35B totales, A3B activos) no esta verificado en la informacion disponible.
- No hay datos publicados de longitud de contexto, sesgos, tasas de alucinacion ni comportamiento fuera de ingles y chino.
- El modelo esta pensado para MLX en Apple Silicon; desplegarlo en otro hardware no esta soportado por la documentacion.
- Las capas de expertos a 3 bits exigen kernels Metal con soporte de reduce a 3 bits; motores sin el compilador de Metal requieren el parche mencionado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo y actualizo el mismo dia (19 de diciembre de 2026), por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit-r1
- Build de 2 bits de origen: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Build de 3 bits de origen: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Build recomendado con 1,4 GiB libres: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit-r1
- Ficheros de trazabilidad en el repo: `recipe.json` y `files.sha256`
