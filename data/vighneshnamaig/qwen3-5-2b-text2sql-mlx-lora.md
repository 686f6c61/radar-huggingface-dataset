# vighneshnamaig/qwen3.5-2b-text2sql-mlx-lora

## Resumen

El modelo `vighneshnamaig/qwen3.5-2b-text2sql-mlx-lora` es un adaptador LoRA publicado por el usuario vighneshnamaig que especializa el modelo base cuantizado `mlx-community/Qwen3.5-2B-OptiQ-4bit` en la generacion de consultas SQL a partir de esquemas y preguntas en lenguaje natural. Se distribuye en formato nativo de MLX, la libreria de Apple Silicon, y esta disenado para ejecutarse en portatiles Mac con GPU integrada. El adaptador no modifica los pesos base: se carga en tiempo de inferencia sobre la version 4-bit del modelo Qwen3.5 de 2.000 millones de parametros.

El entrenamiento se realizo sobre 5.000 ejemplos verificados contra SQLite extraidos de `gretelai/synthetic_text_to_sql`, con una particion de validacion de 500 ejemplos y seis niveles de complejidad. La evaluacion se efectua en un conjunto estandar de 130 preguntas y en un benchmark duro de 200 preguntas publicadas por el mismo autor (`vighneshnamaig/text2sql-sqlite-hard-200`). Segun la model card, el adaptador alcanza un 76,2 % de coincidencia exacta de ejecucion en el conjunto estandar y un 48,5 % en el benchmark duro, frente al 59,2 % y el 31,5 % del modelo upstream de 0,8B.

La relevancia de este trabajo radica en dos detalles tecnicos documentados por el autor: la regla estricta de terminar el prompt con `\nA:` sin espacio final (evita errores de formato `pred_not_select`, que caen de 18/130 a 0/130) y la decision de no fusionar el adaptador en los pesos 4-bit, que preserva 6,2 puntos porcentuales de precision frente a la version fusionada y recuantizada. El autor tambien publica el codigo de entrenamiento en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-2B; adaptador LoRA sobre pesos MLX 4-bit |
| Parametros totales | 2.000 millones en el modelo base; 5,606 M entrenables en el LoRA (0,298 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima usada en entrenamiento); contexto del base no disponible |
| Tipos de cuantizacion | 4-bit (OptiQ-4bit en el modelo base); pesos LoRA en precision MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA); compatible con `mlx-lm`. No incluye safetensors ni GGUF |

Datos adicionales del adaptador LoRA: rango `r=8`, escala `20.0`, dropout `0.0`, 16 capas entrenables. El repositorio ocupa 0,0 GB segun Hugging Face (adaptador de pequeno tamano).

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rank 8, alpha 20, sin dropout) entrenado sobre las 16 capas del transformer Qwen3.5-2B que el modelo base expone. El entrenamiento se ejecuto con `mlx-lm 0.30.7` sobre un MacBook Pro con Apple M3 Pro y 36 GB de memoria unificada, con `transformers 5.2.0`. La configuracion fue `iters=600`, `batch_size=2`, `learning_rate=1e-5`, `max_seq_length=512`, gradient checkpointing activado y semilla 0. El pico de memoria durante el entrenamiento fue de 11,67 GB.

Los datos de entrenamiento proceden de `gretelai/synthetic_text_to_sql` y fueron curados especificamente para SQLite: 5.000 ejemplos de entrenamiento y 500 de validacion, verificados mediante ejecucion en SQLite, sin fugas entre particiones y repartidos en seis niveles de complejidad, todos con longitud inferior a 512 tokens y sin truncamientos. La evaluacion se realiza en memoria con SQLite (timeout de 0,5 s), sanitizacion del modificador DDL de MySQL y comparacion multiconjunto salvo cuando la consulta incluye `ORDER BY`.

La innovacion tecnica mas destacada de la model card es el analisis del tokenizador: Qwen3.5 fusiona el espacio inicial en las palabras clave SQL (por ejemplo `' SELECT'`) pero emite el token 220 (`' '`) aislado antes de digitos pelados. Por eso, terminar el prompt con `"\nA: "` fuerza el token 220 y desvia al modelo hacia respuestas numericas. Con `"\nA:"` estricto, el adaptador pasa de 64,6 % a 76,2 % en el conjunto estandar.

## Capacidades

- Generacion de consultas SQL de dialecto SQLite a partir de un esquema DDL y una pregunta en lenguaje natural.
- Produccion de consultas `SELECT` y `WITH` (CTEs), con joins, agregaciones y subconsultas.
- Razonamiento de ejecucion: el autor valida las salidas ejecutandolas contra SQLite en memoria.
- Salida determinista con `temp=0.0` mediante `mlx_lm.sample_utils.make_sampler`.
- Capacidad de procesar esquemas con sentencias `CREATE TABLE` de una o varias tablas.
- Soporte para preguntas de complejidad variable: el entrenamiento cubre seis niveles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de pensamiento en la model card. Si el modelo base las posee, no estan verificadas para el adaptador.

## Casos de uso

- Asistente de consultas sobre bases de datos locales: un portatil Mac con una base SQLite (aplicaciones de notas, finanzas personales, catalogos) puede generar consultas a partir de preguntas del usuario sin salida a la nube. El adaptador esta pensado para Apple Silicon y no requiere GPU externa.
- Analitica de negocio autoservicio en entornos de desarrollo: integracion en un notebook o CLI que traduce una pregunta escrita en lenguaje natural a SQL ejecutable sobre el esquema de la base de datos, con el modelo cargado en la GPU integrada del Mac.
- Generacion de plantillas de consulta para APIs internas: el modelo puede producir `SELECT` y `WITH` parametrizables a partir de un esquema dado, utiles para autocompletar en un editor SQL o en una consola de administracion.
- Prototipado de agentes de datos: el adaptador sirve como componente text-to-SQL de un pipeline mayor que decide que base consultar y luego valida la consulta contra SQLite, aprovechando la naturaleza determinista de la salida con `temp=0.0`.
- Educacion y formacion en SQL: dada una pregunta y un esquema didactico, el modelo genera la consulta correspondiente, util como ejemplo en cursos o entornos de practica con SQLite como motor local.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye una comparativa explicita entre inferencia con adaptador separado y adaptador fusionado en 4-bit, util como referencia metodologica para otros equipos que entrenan LoRA sobre modelos cuantizados en MLX.
- Procesamiento por lotes de benchmarks sinteticos: al operar a 0,86 s por ejemplo en un M3 Pro, permite ejecutar conjuntos de cientos de preguntas en pocos minutos en un portatil.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card:

| Configuracion | Bench-Std ejec. (todos, n=130) | Bench-Std ejec. (no vacuos, n=111) | Bench-Std ejecuciones SQLite validas | Bench-Hard (n=200) |
|---|---:|---:|---:|---:|
| Upstream v0 (0,8B, `\nA: `) | 77/130 (59,2 %) | 62/111 (55,9 %) | 110/130 (84,6 %) | 63/200 (31,5 %) |
| Upstream v0 (0,8B, `\nA:`) | 90/130 (69,2 %) | 75/111 (67,6 %) | 123/130 (94,6 %) | 63/200 (31,5 %) |
| v5 (2B, `\nA:`) | 99/130 (76,2 %) | 85/111 (76,6 %) | 128/130 (98,5 %) | 97/200 (48,5 %) |
| v5 fusionado 4-bit (`1,4 G`) | 91/130 (70,0 %) | 80/111 (72,1 %) | no disponible | no disponible |

Desglose del benchmark duro (`Bench-Hard`, n=200) para `v5` (2B): coincidencia exacta de ejecucion 97/200 (48,5 %) y ejecuciones SQLite validas 175/200 (87,5 %). Por tipo de consulta: `aggregation` 65,0 %, `subqueries` 51,7 %, `multiple_joins` 48,0 % y `window functions` 10,0 % (3/30).

Latencia medida: 0,86 s por ejemplo con el adaptador separado; 0,64 s por ejemplo con la version fusionada 4-bit.

## Requisitos de hardware

- El entrenamiento se realizo en un MacBook Pro con Apple M3 Pro y 36 GB de memoria unificada, con pico de 11,67 GB de RAM durante el entrenamiento.
- Inferencia: el modelo base 4-bit ocupa alrededor de 1,4 GB en disco cuando se fusiona con el adaptador; el adaptador LoRA es de muy pocos megabytes. El autor no publica una cifra de VRAM exigida para inferencia, pero por tamano cabe con holgura en cualquier Mac con Apple Silicon (M1 y posteriores) con 8 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max). MLX no esta pensado para GPU NVIDIA, por lo que no aplica en A100, H100 o RTX 4090 sin otra implementacion del modelo base (por ejemplo, la version GGUF de Qwen3.5-2B, no disponible en este repositorio).
- Opciones de despliegue: `mlx-lm` (unica libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,86 s por ejemplo en M3 Pro con el adaptador separado y 0,64 s por ejemplo con el fusionado 4-bit. No se publica throughput agregado en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bench-Std ejec. | Bench-Hard | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| vighneshnamaig/qwen3.5-2b-text2sql-mlx-lora (v5) | 2B (5,606 M entrenables) | 512 en entrenamiento | 76,2 % | 48,5 % | Apache-2.0 | Hugging Face, MLX |
| Upstream v0 (0,8B, `\nA:`) | 0,8B | no disponible | 69,2 % | 31,5 % | no disponible | Hugging Face |
| v5 fusionado 4-bit | 2B | igual | 70,0 % | no disponible | Apache-2.0 | artefacto de fusion |
| Otros modelos text-to-SQL de 2B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria con evaluacion reproducible en SQLite.

## Limitaciones y advertencias

- Funciones ventana: 10,0 % (3/30) en `Bench-Hard`; el modelo tiende a sustituir `RANK() OVER (...)` por `ORDER BY ... DESC`. Es el punto mas debil documentado.
- Evaluacion en una sola base de datos: los esquemas sinteticos suelen tener solo 1-3 filas de ejemplo, por lo que consultas poco restringidas pueden pasar por coincidencia en una unica ejecucion. El autor senala que una fuzzing con varias bases daria cobertura semantica mas estricta.
- Dialecto limitado a SQLite: entrenamiento y evaluacion cubren `SELECT`/`WITH` compatibles con SQLite. Dialectos no SQLite como `ILIKE` o `DATE_SUB` quedan fuera de alcance.
- Regla estricta del prompt: es obligatorio terminar con `\nA:` sin espacio final. El tokenizador BPE de Qwen3.5 interpreta `\nA: ` como un espacio aislado antes del siguiente token, lo que desvia la salida hacia respuestas numericas en lugar de SQL.
- No se declares compatibilidad con otros formatos (GGUF, safetensors). Si se usa fuera de Apple Silicon, hay que disponer del modelo base en MLX o adaptar el LoRA a otra herramienta, lo cual no esta documentado.
- Idiomas: no disponibles. El entrenamiento se hizo con datos sinteticos en ingles; no se garantiza correcto funcionamiento en castellano u otros idiomas.
- Sesgos y alucinaciones: no se documentan sesgos especificos. Las consultas con esquemas ambiguos pueden ser semanticamente erroneas aunque pasen la ejecucion de ejemplo.
- Licencia Apache-2.0 declarada en el repositorio. El modelo base `mlx-community/Qwen3.5-2B-OptiQ-4bit` no tiene licencia propia publicada en la informacion disponible; conviene verificar sus terminos antes de uso comercial.
- Repositorio recien creado (24 de diciembre de 2026) con 0 descargas y 0 likes: el modelo carece de validacion de terceros.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/vighneshnamaig/qwen3.5-2b-text2sql-mlx-lora
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-2B-OptiQ-4bit
- Codigo de entrenamiento: https://github.com/iworkforpurpose/mlx-lora-text2sql
- Benchmark duro: https://huggingface.co/datasets/vighneshnamaig/text2sql-sqlite-hard-200
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
