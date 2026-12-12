# robrrrrt/Inkling-2-Mini-oQ2h-v2-mtp

## Resumen

Inkling-2-Mini-oQ2h-v2-mtp es una cuantizacion mixta de precision del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario robrrrrt. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que reduce los pesos originales en bfloat16 a una representacion trellis-coded de baja precision (efectivamente 3,040 bits por peso de media) mediante la herramienta oQ de oMLX v0.8.6rc1. El resultado ocupa 10,1 GB en disco frente a los aproximadamente 7 GB de pesos logicos en bfloat16 que representaria el modelo original, lo que indica que el checkpoint incluye metadatos de cuantizacion y el cabezal MTP.

El modelo base Inkling-2-Mini es un transformer de tipo MoE (mezcla de expertos) con 3.503.093.952 parametros totales segun los safetensors del repositorio, aunque el reparto entre parametros activos y expertos enrutados no se detalla en la informacion disponible. Incluye un cabezal MTP (multi-token prediction) denominado DSpark, que actua como drafter para decodificacion especulativa. La ventana de contexto declarada del modelo base es de 1024K tokens, si bien el limite practico depende de la memoria disponible en el hardware de destino.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de cuantizacion extrema (2 a 3 bits) sobre un MoE con expertos en formato NVFP4, un escenario cada vez mas comun en despliegue local; por otro, expone las dependencias no triviales que introduce (formato oQh v2, runtime oMLX especifico, backend CUDA standalone) y que lo alejan de un uso directo con mlx-lm o llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabezal MTP/DSpark para decodificacion especulativa; pesos en formato oQh v2 trellis |
| Parametros totales | 3.503.093.952 |
| Parametros activos | no disponible |
| Longitud de contexto | 1024K tokens (limite del modelo base); limite practico segun memoria del dispositivo |
| Tipos de cuantizacion | Mixta: oQh v2 trellis a 2, 2,5 y 3 bits; media efectiva de 3,040 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, requiere runtime oMLX compatible; no cargable con mlx-lm ni mlx-vlm estandar) |

## Arquitectura y entrenamiento

El checkpoint deriva de thinkingmachines/Inkling-2-Mini en su revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`, con pesos originales en bfloat16 y expertos enrutados almacenados en NVFP4 (modelopt). La cuantizacion se realizo con oMLX v0.8.6rc1, en la rama `feat/standalone-cuda-oqh` del fork de robrrrrt, sobre una NVIDIA H200 con 140 GiB y driver 580.196.07. El proceso uso 128 muestras de calibracion de 512 tokens, con `MLX_ENABLE_TF32=0` para forzar precision float32 completa en las matmuls, lo que lo diferencia de una conversion hecha en Mac (donde se usa TF32 en GPUs de clase M5).

La novedad tecnica principal es el uso del escritor oQh v2, que almacena los expertos enrutados como codigos trellis (`tq_words`, signos de rotacion y escalas de fila por experto) en lugar del layout v1. Como los expertos originales estan en NVFP4 y la cuantizacion a 2 bits queda por debajo de esa precision, se desquantizan y recodifican con el trellis oQh. El cabezal MTP (`mtp.safetensors`) se copia sin cambios junto con su `mtp_config`, lo que permite decodificacion especulativa nativa. La torre de vision del modelo base se ha omitido: este checkpoint es solo texto. El autor advierte que es una version beta, construida con un conversor standalone Linux/CUDA que no forma parte de una release oficial de oMLX, y que no hay benchmarks de calidad publicados.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y codigo: en la prueba del autor genero un parser funcional de duraciones ISO-8601 cuyos cinco tests pasaron, aunque se trata de una verificacion anecdótica, no de un benchmark.
- Decodificacion especulativa mediante el drafter DSpark/MTP incluido: en la prueba en M5 Max se aceptaron aproximadamente el 77 % de los tokens propuestos.
- Contexto largo: el modelo base soporta hasta 1024K tokens; el limite efectivo depende de la memoria del dispositivo (ver tabla de encaje).
- Capacidades multilingues: no disponible (no se declaran idiomas en la model card ni en los tags).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Vision y audio: no soportados (torre de vision omitida deliberadamente).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Apple silicon: el checkpoint esta pensado para ejecutarse con oMLX en Macs de 24 GB o mas; con 10,34 GB de tamano cargado y 110-120 tokens/s en un M5 Max de 48 GB, sirve para iterar rapido en local sin depender de la nube.
- Procesamiento de documentos largos: con hasta 725K tokens de contexto en un Mac de 48 GB (bajo el guard de memoria equilibrado), permite resumir o consultar corpus extensos en una sola pasada, algo inviable en modelos de contexto corto.
- Generacion de codigo asistida en local: el modelo produce codigo funcional en pruebas basicas y, al ejecutarse en el dispositivo, evita enviar codigo propietario a servicios externos.
- Experimentacion con cuantizacion extrema: util para investigadores que quieran evaluar el impacto de 2-3 bits por peso en un MoE con expertos NVFP4 y comparar con el modelo base en bfloat16.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido permite medir tasas de aceptacion y ganancias de throughput en distintos hardware y configuraciones de sampling.
- Chat conversacional de baja latencia en hardware de consumo: con 110-120 tokens/s en un M5 Max, es adecuado para asistentes interactivos locales donde la privacidad prima sobre la calidad maxima.
- Docencia y divulgacion: sirve como ejemplo practico de pipeline de cuantizacion oQh v2 con backend CUDA y de las dependencias de runtime que introduce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor lo indica explicitamente ("No quality benchmarks yet"). Los unicos datos de rendimiento son los de la prueba de carga y generacion en Apple M5 Max (48 GB, macOS 27.2.1), que no constituyen una evaluacion de calidad:

| Metrica | Valor | Entorno |
|---|---|---|
| Tamano cargado | 10,34 GB | M5 Max 48 GB, oMLX `5872dbca` |
| Velocidad de decodificacion | ~110-120 tokens/s | batch 1, guard de memoria equilibrado |
| Aceptacion del drafter MTP | ~77 % de tokens propuestos | misma prueba |
| KV cache | ~4,0 GiB por 128K tokens (fp16) | estimacion del autor |
| Prueba funcional | Parser ISO-8601 con 5 tests superados | sampling temperature 1.0 |

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint ocupa 10,0 GB en disco y 10,34 GB cargado. La KV cache consume aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- GPU recomendadas: el autor valido el modelo en Apple M5 Max (48 GB). El proceso de cuantizacion se ejecuto en NVIDIA H200 (140 GiB), pero no se documenta inferencia en CUDA. No hay datos de inferencia en A100, H100 ni RTX 4090.
- Encaje en consumer GPU: no confirmado. El runtime oMLX esta orientado a Apple silicon; no se ha verificado su funcionamiento en GPUs de consumo NVIDIA o AMD.
- Encaje en Apple silicon (guard de memoria equilibrado de oMLX, contexto maximo en tokens totales entre peticiones concurrentes):

| Memoria del Mac | Contexto |
|---|---|
| 24 GB | 136K (limite 2/3) / 195K (limite 75 %) |
| 36 GB | 371K (limite 2/3) / 460K (limite 75 %) |
| 48 GB | 725K |
| 64 GB | 1024K (completo) |
| 96 GB | 1024K (completo) |
| 128 GB | 1024K (completo) |

- Opciones de despliegue: exclusivamente oMLX con soporte de oQh v2. Stock mlx-lm y mlx-vlm no pueden cargarlo. No hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado.
- Latencia y throughput: ~110-120 tokens/s en M5 Max con batch 1. No hay datos para otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ2h-v2-mtp (este) | 3,50B totales | 1024K (base) | oQh v2 trellis 2-3 bits (3,04 bits/peso medio) | Apache 2.0 | oMLX (oQh v2) |
| thinkingmachines/Inkling-2-Mini (base) | 3,50B totales | 1024K | bfloat16 + expertos NVFP4 | Apache 2.0 | mlx-lm / mlx-vlm |
| Otros checkpoints oQ del mismo autor | no disponible | no disponible | oQ / oQh v1/v2 | Apache 2.0 | oMLX |

No se dispone de informacion sobre alternativas de otros autores con el mismo tamano y contexto en la documentacion proporcionada, por lo que la comparativa se limita al modelo base y a otros checkpoints del mismo autor. No hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Estado beta: el autor lo etiqueta explicitamente como beta y advierte que el conversor CUDA standalone no forma parte de una release oficial de oMLX.
- Sin benchmarks de calidad: no hay evaluaciones publicadas de MMLU, HumanEval, GSM8K ni similares; la unica prueba es un parser ISO-8601 con cinco tests.
- Dependencia de runtime: requiere una build de oMLX que lea oQh v2; mlx-lm y mlx-vlm estandar fallan al cargarlo. Esto limita la portabilidad y complica el despliegue en produccion.
- Solo texto: la torre de vision del modelo base se ha omitido, por lo que no procesa imagenes.
- Riesgo de repeticion: en una ejecucion greedy (temperature 0) el autor observo un bucle de repeticion. Recomienda usar el sampling de `generation_config.json` (temperature 1.0).
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni sobre sesgos linguisticos.
- Sesgos y alucinacion: no documentados por el autor; al ser una cuantizacion de un modelo base sin evaluacion, el riesgo de degradacion respecto al original es desconocido.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el runtime oMLX pueden tener sus propias condiciones que conviene verificar.
- Precision efectiva baja: 3,04 bits/peso de media puede degradar tareas sensibles a precision numerica (matematicas, codigo complejo) en comparacion con el bfloat16 original; no cuantificado.
- Contexto practico limitado por hardware: aunque el modelo base declara 1024K, en Macs de 24 GB el limite baja a 136K-195K tokens segun el guard de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ2h-v2-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Fork con el trabajo de cuantizacion CUDA standalone: https://github.com/robrrrrt/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
- Imagen de contenedor del helper CUDA: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
