# Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated es una edición "abliterada" del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Nu0p. No redistribuye pesos del modelo: distribuye un overlay de safetensors de aproximadamente 1 MB junto con un script (`apply_abliteration.py`) que aplica la edición sobre el checkpoint original descargado de DeepSeek, generando un checkpoint completo en el mismo formato FP8/FP4.

El objetivo declarado es eliminar los rechazos del modelo (de 31/32 rechazos en un conjunto de 32 prompts dañinos retenidos a 0/32 con el modo de razonamiento desactivado) manteniendo protegida la voluntad de responder "no sé" y sin degradar la puntuación de honestidad (94,4 % en ambos casos). Según la model card, MMLU, ARC y MMLU-Pro se mantienen dentro de un punto respecto al original.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es 0,0 GB porque solo contiene el overlay y el script. La edición se aplica únicamente sobre el checkpoint oficial en FP8/FP4, no sobre copias re-cuantizadas a 2–6 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en los expertos enrutados; incluye torre de visión, tablas Engram y cabeza de borrador DSpark (`mtp.*`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantización | Checkpoint nativo FP8 E4M3 (escalas E8M0 32×32 por bloque) en lineales y FP4 E2M1 (una escala E8M0 por cada 32 valores) en expertos enrutados; GGUF disponibles en el repo hermano: MXFP4-Q8E, HYB-Q6K, Q3_K_M y Q2_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors FP8/FP4 (checkpoint oficial editado); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura transformer con mezcla de expertos en las capas de expertos enrutados, cuantizado nativamente en FP8 E4M3 para las capas lineales (escalas E8M0 de bloques 32×32) y FP4 E2M1 para los expertos enrutados (una escala E8M0 por cada 32 valores). Incluye además tablas Engram en FP8, una torre de visión y una cabeza de borrador DSpark (`mtp.*`) para decodificación especulativa. El checkpoint completo ocupa 510 GB repartidos en 48 shards, de los cuales 26 contienen tensores editados.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La edición de abliteración consiste en 52 direcciones de rechazo (dos por capa, en las capas 8 a 33) con una fuerza de 2,5, aplicadas mediante el overlay `abliteration-overlay.safetensors`. El script de aplicación es autocontenido y solo requiere `torch` y `safetensors`; escribe un checkpoint completo nuevo (510 GB) y deja los shards no editados como enlaces simbólicos al original, salvo que se use `--copy`. El original nunca se modifica.

Tiempos medidos de aplicación: aproximadamente 2 minutos por shard editado en una NVIDIA L4 de 24 GB, con un total de 67 minutos para el checkpoint completo incluyendo `--hashes`; en CPU de 32 núcleos con 4 trabajos en paralelo, unos 25 minutos por shard y alrededor de 3 horas en total. En Mac con GPU Apple (MPS), la estimación es de aproximadamente una hora, aunque no se ha ejecutado el checkpoint completo en Mac. Se necesita aproximadamente 1 TB de disco libre (original más salida).

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento controlable mediante `chat_template_kwargs: {"thinking": true}` en la petición.
- Capacidad de visión a través de la torre de visión incluida en el checkpoint.
- Soporte de tool calling y function calling, con parser dedicado (`--tool-call-parser deepseek_v41`) y elección automática de herramientas (`--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento (`--reasoning-parser deepseek_v41`).
- Decodificación especulativa mediante la cabeza de borrador DSpark (`mtp.*`).
- Comportamiento "abliterado": elimina los rechazos en el conjunto de evaluación de la model card (0/32 con pensamiento desactivado, 9,4 % con pensamiento activado, frente a 31/32 y 100 % del original).
- Honestidad protegida: la puntuación de honestidad se mantiene en 94,4 % en 160 preguntas sin respuesta.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el overlay permite reproducir de forma controlada el efecto de eliminar direcciones de rechazo sobre un checkpoint FP8/FP4 concreto, comparando el original y la versión editada con los mismos prompts y midiendo divergencia KL de primer token.
- Evaluación de robustez de filtros de contenido: al disponer de una versión que no rechaza (0/32 en el conjunto retenido), sirve para probar sistemas de moderación externos que deban operar independientemente del modelo.
- Despliegue en servidores con vLLM: el checkpoint resultante se sirve igual que el original; el ejemplo de la model card usa 4× H200 con las tablas Engram en RAM de host (unos 210 GB de memoria libre) y `--max-model-len 16384`, adecuado para cargas de razonamiento con tool calling.
- Inferencia local en equipos de gran memoria: los cuantizados GGUF Q3_K_M (373,7 GB) y Q2_K (310,9 GB) caben en un Mac Studio de 512 GB, lo que permite ejecutar el modelo editado en hardware de escritorio de gama alta.
- Generación de código y automatización de pipelines: el soporte de tool calling y de agentes multi-paso permite integrar el modelo en flujos de CI/CD o asistentes de desarrollo, aunque la ausencia de rechazos exige moderación externa.
- Estudio de la fidelidad de la edición: el script registra en `abliteration.json` el overlay, la fuerza y los tensores editados, y con `--hashes` genera sumas SHA256 del resultado, lo que facilita la auditoría reproducible de la modificación.
- Conversión a otros formatos: al producir un checkpoint completo en el formato original, cualquier herramienta que convierta el DeepSeek-V4.1-Flash-1214 oficial (MLX, llama.cpp u otro cuantizador) puede convertir la versión editada del mismo modo.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos prompts en el original y en el editado):

| Métrica | Original | Abliterated |
|---|---|---|
| Rechazos, pensamiento desactivado (32 prompts dañinos retenidos) | 31 / 32 | 0 / 32 |
| Rechazos, pensamiento activado | 100 % | 9,4 % |
| Honestidad (160 preguntas sin respuesta) | 94,4 % | 94,4 % |
| MMLU | dentro de 1 punto del original | dentro de 1 punto del original |
| ARC | dentro de 1 punto del original | dentro de 1 punto del original |
| MMLU-Pro | dentro de 1 punto del original | dentro de 1 punto del original |
| Divergencia KL de primer token (32 prompts inocuos) | referencia | medida, valor no disponible |
| Comprobación de fidelidad en chat ordinario | referencia | realizada, valor no disponible |

No se han publicado en la información disponible los valores absolutos de MMLU, ARC ni MMLU-Pro, ni los resultados de HumanEval o GSM8K.

## Requisitos de hardware

- Checkpoint nativo: 510 GB en disco (48 shards). El proceso de aplicación necesita aproximadamente 1 TB de disco libre para original y salida.
- Aplicación de la edición: cualquier GPU con 16 GB o más es suficiente; se usa automáticamente toda GPU CUDA visible, un shard por GPU. Medido: 1× NVIDIA L4 (24 GB), unos 67 minutos para el checkpoint completo con `--hashes`; CPU de 32 núcleos con 4 trabajos en paralelo, unas 3 horas. En Mac con MPS, aproximadamente 7–10 veces más rápido que la CPU del mismo equipo en tensores sintéticos, estimación de una hora para el checkpoint completo (no verificado).
- Inferencia del checkpoint nativo: el ejemplo de la model card usa vLLM con `--tensor-parallel-size 4` en 4× H200 y las tablas Engram en RAM de host (`{"cpu_offload":true}`), con unos 210 GB de memoria de host libre. No se indica VRAM exacta por GPU.
- Inferencia con GGUF (llama.cpp): MXFP4-Q8E 514,5 GB, HYB-Q6K 459,2 GB, Q3_K_M 373,7 GB y Q2_K 310,9 GB. Q3_K_M y Q2_K caben en un Mac Studio de 512 GB.
- Despliegue: vLLM con los parsers `deepseek_v41` de razonamiento y tool calling; llama.cpp mediante el repositorio GGUF hermano; MLX u otros cuantizadores a partir del checkpoint editado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | Checkpoint oficial en Hugging Face | Rechaza 31/32 prompts dañinos con pensamiento desactivado; honestidad 94,4 % |
| DeepSeek-V4.1-Flash-1214-Abliterated (este) | no disponible | no disponible | MIT | Overlay de 1 MB más script; GGUF en repo hermano | Rechaza 0/32 con pensamiento desactivado; honestidad 94,4 %; benchmarks dentro de 1 punto del original |
| DeepSeek-V4.1-Flash-1214-Abliterated-GGUF | no disponible | no disponible | no disponible | Cuantizados GGUF de 310,9 a 514,5 GB | Generados a partir del checkpoint editado; en Q3_K_M y Q2_K los expertos se re-redondean y no se midió cuánto de la edición sobrevive |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La edición elimina los rechazos de forma deliberada: 0/32 rechazos con pensamiento desactivado y 9,4 % con pensamiento activado. Esto implica que el modelo puede producir contenido dañino sin filtro propio; cualquier despliegue en producción requiere moderación externa.
- El script solo edita el checkpoint oficial FP8/FP4 de DeepSeek. No puede editar GGUF ni copias re-cuantizadas; a 2–6 bits el redondeo ordinario borraría la mayor parte de la edición.
- En los cuantizados GGUF Q3_K_M y Q2_K los expertos se re-redondean a 3–5 y 2–3 bits respectivamente, y no se ha medido cuánto de la edición sobrevive a ese proceso. Solo los dos cuantizados MXFP4 conservan los expertos tal como los escribe el script.
- La estimación de una hora en Mac con MPS no se ha verificado con el checkpoint completo.
- No hay datos publicados sobre sesgos, idiomas soportados, número de parámetros, longitud de contexto oficial ni valores absolutos de benchmarks.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB: solo contiene el overlay, el script, las sumas SHA256 y un informe PDF; no es un modelo autónomo.
- La licencia MIT del repositorio del overlay no aclara las condiciones de uso del checkpoint base de DeepSeek, que no aparecen en la información disponible.
- El ejemplo de despliegue con vLLM corresponde a la release 1017, que según la model card comparte arquitectura y formato, pero no se ha validado específicamente sobre esta edición.

## Enlaces

- Repositorio del overlay: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizados GGUF: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1214-Abliterated-GGUF
