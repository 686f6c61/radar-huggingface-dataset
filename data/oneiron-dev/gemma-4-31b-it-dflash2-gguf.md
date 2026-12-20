# oneiron-dev/gemma-4-31B-it-DFlash2-GGUF

## Resumen

`oneiron-dev/gemma-4-31B-it-DFlash2-GGUF` es un modelo borrador (draft model) en formato GGUF, cuantizado a `Q4_K_M`, diseñado para acelerar la inferencia de `google/gemma-4-31B-it` mediante decodificación especulativa en `llama.cpp`. No es un modelo generativo autonomo: se carga junto al modelo objetivo y propone bloques paralelos de hasta 15 tokens que el modelo de 31B verifica en una sola pasada. El autor es `oneiron-dev` (Oneiron), y deriva del checkpoint `Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16` con `block_size=16`.

Su relevancia reside en que ataca el cuello de botella real de la inferencia local de un modelo de 31B en una GPU de consumo: la decodificacion autoregresiva esta limitada por el ancho de banda de memoria, no por el computo. El borrador DFlash2 permite generar varios tokens por paso y verificar en paralelo, logrando segun el autor un 3,169x de aceleracion media frente a decodificacion plana en una RTX 4090 de 24 GB, con un pico de 20.414 MiB de VRAM.

El artefacto pesa 1,63 GB (1.633.089.088 bytes) y los metadatos del Hub declaran 2.747.321.856 parametros de pesos completos. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa DFlash2 (block drafting paralelo, `block_size=16`) sobre `llama.cpp`; comparte embeddings y `lm_head` del modelo objetivo |
| Parametros totales | 2.747.321.856 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio del borrador; en las pruebas se ejecuta con `-c 4096` (hasta `-c 8192`) sobre el modelo objetivo |
| Tipos de cuantizacion | `Q4_K_M` (unico archivo publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-31B-it-dflash2-Q4_K_M.gguf`, 1.633.089.088 bytes, SHA-256 `aacebc62e12808a676162c2dd3a3e9937ccea7bca69c3576698eaa23cff18e25`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2 (segunda generacion de la familia DFlash), con `block_size=16`, lo que permite proponer bloques paralelos de hasta 15 tokens (`--spec-draft-n-max 15`) que el modelo objetivo verifica de forma simultanea en un unico forward pass. El borrador reutiliza los embeddings de entrada y la cabeza `lm_head` de `google/gemma-4-31B-it`, de modo que no duplica esas matrices y el artefacto cuantizado se queda en 1,63 GB. Se integra en `llama.cpp` upstream mediante `--spec-type draft-dflash2`, sin parches ni cambios en el cliente, y requiere `llama.cpp` `b12377` o superior.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, funcion de perdida del borrador) no estan disponibles en la informacion proporcionada. El autor indica que el checkpoint original es `Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16`, del que esta ficha solo documenta la conversion a `Q4_K_M` y su verificacion y medida.

## Capacidades

- Generacion de texto asistida: el borrador acelera la decodificacion del modelo objetivo `gemma-4-31B-it`, no genera respuestas por si mismo.
- Borrador paralelo de bloques: propone hasta 15 tokens por pasada, con una longitud aceptada media de 3,72 tokens en el benchmark publicado.
- Compatibilidad con `llama-server` y `llama.cpp` upstream mediante `--spec-type draft-dflash2`.
- Integracion con cache KV cuantizada (`q8_0` en K y V) y `flash attention` (`-fa on`).
- Soporte de modo conversacional (tag `conversational`) heredado del modelo objetivo, con plantilla Jinja (`--jinja`).
- Mayor beneficio en tareas estructuradas y de alta predictibilidad: matematicas, extraccion de datos y codigo.
- No incluye vision, audio, tool calling ni modo de razonamiento propios; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Inferencia local de Gemma-4-31B en una RTX 4090: cargar el borrador con `-md` junto al objetivo `Q4_0` permite pasar de 46,04 a 111,57 tokens/s ponderados en MT-Bench, lo que hace viable un modelo de 31B en una GPU de 24 GB.
- Extraccion estructurada de JSON: es la categoria con mayor aceleracion medida (4,854x, 7,58 tokens aceptados), por lo que resulta adecuada para pipelines de extraccion de campos, validacion de esquemas y normalizacion de documentos.
- Generacion y refactorizacion de codigo en local: con 3,816x y 5,53 tokens aceptados por pasada, acelera asistentes de codigo autohospedados donde la latencia por token es critica.
- Resolucion de problemas matematicos paso a paso: la categoria `math` alcanza 5,727x con 8,06 tokens aceptados, el mejor resultado del benchmark, adecuado para tutoria o generacion de soluciones razonadas.
- Servicio de chat con un solo usuario concurrente (`-np 1`): el ajuste recomendado (`-c 4096`, KV `q8_0`) encaja en 20.414 MiB de VRAM y sirve para prototipos, demos y entornos de desarrollo personal.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio documenta un protocolo reproducible (cuatro trimestres intercalados A/B/B/A, dos lineas base en frio, dispersion A/A del 0,00%) util para reproducir o auditar resultados de speedup.
- Despliegue en estaciones de trabajo con una unica GPU: al no requerir parches ni cambios de cliente, se puede adoptar en un `llama-server` existente cambiando solo los flags de linea de comandos.

## Benchmarks y rendimiento

Mediciones del autor en `llama.cpp` upstream, RTX 4090, MT-Bench (80 prompts, 8 categorias equilibradas, decodificacion greedy, `-c 4096`, cache KV `q8_0`), ejecucion `NE-153-gemma4-31b-mtbench80-v7`:

| Brazo | tok/s ponderados | vs Plain (IC bootstrap) | vs Unsloth MTP | vs Anbeeld v1 | Long. aceptada | Divergencias con margen > 0,50 |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 46,04 | linea base | — | — | — | — |
| `ngram-mod` | 45,96 | 0,998x | — | — | — | — |
| Unsloth MTP (`n_max=4`) | 118,55 | 2,575x | linea base | — | 3,26 | — |
| Anbeeld DFlash v1 (`n_max=7`) | 110,81 | 2,407x | — | linea base | 3,17 | — |
| Ashlyn DFlash2 `Q4_K_M` | 111,57 | 3,169x [2,796; 3,570] | 1,092x | 1,065x | 3,72 | 0 |

Desglose por categoria del brazo DFlash2 `Q4_K_M`:

| Categoria | vs Plain | Long. aceptada |
|---|---:|---:|
| coding | 3,816x | 5,53 |
| extraction | 4,854x | 7,58 |
| humanities | 1,952x | 2,94 |
| math | 5,727x | 8,06 |
| reasoning | 2,814x | 3,72 |
| roleplay | 1,744x | 2,65 |
| stem | 2,437x | 3,59 |
| writing | 2,006x | 2,90 |

Nota metodologica del autor: la columna "vs Plain" del brazo DFlash2 (3,169x) no es coherente con el cociente directo 111,57 / 46,04 = 2,42x, por lo que conviene tratar el dato como publicado sin recalcularlo. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el borrador no se evalua como modelo generativo.

## Requisitos de hardware

- VRAM pico medida: 20.414 MiB con objetivo `gemma-4-31B-it-Q4_0`, borrador `Q4_K_M` y cache KV `q8_0` a `-c 4096`.
- GPU de referencia: una RTX 4090 de 24 GB, con `-ngl 99 -ngld 99 -np 1 -fa on`.
- Cabe en GPU de consumo de 24 GB; el autor advierte de que el ajuste es estrecho y recomienda no superar `-c 8192` ni aumentar `-np`.
- GPU de mayor VRAM (A100, H100) no estan medidas en la informacion disponible, aunque permitirian contextos y lotes mayores.
- Despliegue: `llama.cpp` `b12377` o superior, con `llama-server` y los flags `--spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-p-min 0`.
- Rendimiento medido: 111,57 tok/s ponderados con el borrador frente a 46,04 tok/s en decodificacion plana; 3,72 tokens aceptados por pasada de media.
- No se proporcionan datos de latencia por peticion ni de throughput con concurrencia superior a 1.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / cuantizacion | Contexto en pruebas | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-31B-it-DFlash2-GGUF` | Borrador DFlash2, `block_size=16` | 2.747.321.856 parametros, `Q4_K_M`, 1,63 GB | `-c 4096` (hasta 8192) | 3,169x vs plain; 111,57 tok/s; 3,72 aceptados | Apache-2.0 |
| Unsloth MTP (`n_max=4`) | Cabeza MTP | No disponible | `-c 4096` | 2,575x vs plain; 118,55 tok/s; 3,26 aceptados | No disponible |
| Anbeeld DFlash v1 (`n_max=7`) | Borrador DFlash v1 | No disponible | `-c 4096` | 2,407x vs plain; 110,81 tok/s; 3,17 aceptados | No disponible |
| `ngram-mod` | Borrador por n-gramas | No aplica | `-c 4096` | 0,998x vs plain; 45,96 tok/s | No disponible |

El modelo de este repositorio supera a los dos borradores comparables en tokens aceptados por pasada y en speedup publicado, con una ventaja de 1,092x sobre Unsloth MTP y 1,065x sobre Anbeeld DFlash v1 segun el autor.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `gemma-4-31B-it` cargado junto a el no produce respuestas utiles.
- Ajuste muy justo de VRAM en 24 GB: obliga a cache KV `q8_0`, `-c 4096` (maximo recomendado 8192) y `-np 1`.
- El beneficio depende del tipo de tarea: las ganancias caen a 1,744x en roleplay y 1,952x en humanities, donde las anchuras de borrador profundas desperdician computo de verificacion.
- Riesgo de divergencia por empates cercanos: la verificacion multi-fila puede alterar argmax en empates proximos con matmuls cuantizados. El autor comprobo que las diferencias del benchmark tenian 0 divergencias con margen de logit superior a 0,50, pero el fenomeno existe en produccion con decodificacion greedy.
- Idioma: solo se declara ingles; el comportamiento en castellano no esta documentado.
- Licencia Apache-2.0 en el artefacto GGUF, pero el autor indica que el borrador "toma prestados" embeddings y `lm_head` del modelo objetivo, por lo que conviene revisar los terminos de `google/gemma-4-31B-it` antes de un uso comercial.
- Dependencia de version: requiere `llama.cpp` `b12377` o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Los datos de rendimiento proceden de un unico entorno (RTX 4090, un usuario, greedy) y no se han replicado de forma independiente.
- Los datos de sesiones de investigacion del agente se ofrecen bajo licencia aparte, lo que no afecta al uso del modelo pero si a su redistribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-GGUF
- Checkpoint original del borrador: https://huggingface.co/Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16
- Modelo objetivo: https://huggingface.co/google/gemma-4-31B-it
- GGUF del modelo objetivo usado en las pruebas: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto para licencias de datos de sesion: contact@oneiron.dev
