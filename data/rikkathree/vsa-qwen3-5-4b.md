# rikkathree/vsa-qwen3.5-4b

## Resumen

VSA-Qwen3-4B v2 es un modelo de lenguaje de 4.000 millones de parametros obtenido mediante retrofitting del modelo base Qwen/Qwen3-4B. Lo desarrolla el autor independiente rikkathree y sustituye parte de las capas de atencion softmax originales por un esquema hibrido de "Bolt Attention" basado en atencion lineal con memoria asociativa de tipo Vector Symbolic Architecture (VSA). El objetivo es reducir drasticamente el coste de memoria de estado y KV durante la decodificacion en contextos largos, manteniendo al mismo tiempo la calidad del modelo donante.

La arquitectura resultante combina 26 capas Bolt-VSA con 10 capas de ancla softmax (la capa 0 y cada cuarta capa), ventana de atencion deslizante de 256 tokens y mecanismos de Page-Slots abelianos y desvinculacion holografica centrada. El autor reporta que 6 de 7 benchmarks de UK AISI Inspect quedan estadisticamente empatados con el modelo donante, con una reduccion del 71,3 % en RAM de estado y KV a 65.536 tokens de contexto y una velocidad de decodificacion 1,57 veces superior en ese mismo regimen.

El modelo es relevante para escenarios de streaming infinito con memoria constante, recuperacion exacta de claves hasta 32.768 tokens y edicion/olvido algebraico de memoria, capacidades poco habituales en modelos de este tamano. La licencia es Apache-2.0 y los pesos se distribuyen en formato PyTorch (.pth) dentro de un repositorio de 76 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Bolt Attention: 26 capas Bolt-VSA (atencion lineal con memoria asociativa) + 10 capas softmax de ancla (capa 0 y cada cuarta), ventana deslizante de 256 tokens |
| Parametros totales | Aproximadamente 4.000 millones (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con curacion KD a T=2048; evaluado hasta 65.536 tokens; passkey exacto hasta 32.768; streaming con ventana de 8.192 |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth) con diccionario que contiene config y state_dict; tokenizer de Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen/Qwen3-4B y los reconfigura en una arquitectura hibrida denominada Bolt Attention. De las 36 capas resultantes, 26 son capas Bolt-VSA que implementan atencion lineal con estado recurrente de tipo Vector Symbolic Architecture, y 10 son capas softmax que actuan como anclas (la capa 0 y cada cuarta capa). Se emplea una ventana de atencion deslizante de 256 tokens, Page-Slots abelianos para la gestion de memoria y desvinculacion holografica centrada para la recuperacion de asociaciones. El proceso de adaptacion se denomina "KD healing" con T=2048 y MLPs descongelados, es decir, una fase de destilacion de conocimiento sobre el modelo donante para recuperar capacidad tras el cambio de mecanismo de atencion.

El toolkit de referencia es Rikka3/vsa-lm (MIT), que se apoya en ideas de RetNet, Lightning Attention-2 / MiniMax-01 y Tensor Product Representations / VSA. El autor no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset de curacion; solo se indica la ventana T=2048 y que los MLPs permanecieron descongelados durante esa fase. La innovacion principal es la sustitucion de la KV cache clasica por un estado recurrente de tamano acotado, lo que permite decodificacion con memoria constante en modo streaming y edicion algebraica de memoria (insercion y borrado exacto de asociaciones).

## Capacidades

- Generacion de texto en ingles y capacidades de razonamiento heredadas de Qwen3-4B, con modo de pensamiento (etiquetas think) preservado: el autor reporta cierre simetrico de la etiqueta think a 1.984 tokens en GSM8K.
- Razonamiento matematico: 82,50 % en GSM8K (n=200), estadisticamente empatado con el donante.
- Generacion de codigo: 72,56 % en HumanEval (n=164) y 51,50 % en MBPP (n=200); HumanEval muestra una caida significativa de 6,71 puntos respecto al donante.
- Seguimiento de instrucciones: 85,00 % en IFEval (n=200), empatado con el donante.
- Recuperacion exacta de claves (passkey) hasta 32.768 tokens en modo exacto, con un pico de VRAM adicional de 8,5 GB frente a 42,5 GB del donante.
- Streaming infinito con memoria constante mediante `--stream-window 8192`: estado total de 398,3 MB sin crecimiento sobre 32.768 tokens y perplejidad WikiText-103 de 0,938x la del donante dentro de la ventana.
- Edicion y olvido de memoria algebraico exacto: 4/4 de recall y 0,0 de residuo de borrado, con cartuchos en disco en formato `.vsa`.
- No se documenta soporte explicito de tool calling, function calling ni capacidades multimodales (vision o audio) en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos con presupuesto de VRAM ajustado: a 65.536 tokens el modelo consume 2.645,22 MB de estado y KV frente a 9.216 MB del donante, lo que permite analizar contratos, informes o expedientes extensos en GPUs donde Qwen3-4B no cabria con esa longitud de contexto.
- Streaming continuo de eventos o logs: con `--stream-window 8192` el estado se mantiene en 398,3 MB sin crecimiento sobre 32.768 tokens, adecuado para monitorizacion en tiempo real y resumen incremental de flujos indefinidos.
- Recuperacion exacta de informacion en pipelines RAG de contexto largo: el passkey recall del 100 % hasta 32.768 tokens permite usar el modelo como extractor fiable de datos concretos embebidos en contextos muy extensos.
- Edicion de conocimiento en produccion: los cartuchos `.vsa` y el olvido algebraico con residuo 0,0 permiten actualizar o eliminar asociaciones concretas sin reentrenar, util para cumplimiento normativo y retirada de datos.
- Generacion de codigo en herramientas de desarrollo: con 72,56 % en HumanEval y 51,50 % en MBPP puede asistir en autocompletado y generacion de funciones, aunque conviene validar la salida por la caida significativa en HumanEval.
- Razonamiento matematico y tutoria automatizada: el 82,50 % en GSM8K y el modo de pensamiento con cierre simetrico lo hacen apto para resolver problemas paso a paso en entornos educativos.
- Despliegue en GPUs de consumo para prototipos: al reducir el estado a 166,1 MB a 2.048 tokens y mantener velocidades de 51-55 tok/s en la mayoria de regimenes, es viable en tarjetas consumer con suficiente VRAM para los pesos en bfloat16.

## Benchmarks y rendimiento

Resultados de UK AISI Inspect con N=200 y prueba exacta de McNemar emparejada, comparados con el modelo donante Qwen/Qwen3-4B:

| Benchmark | Qwen/Qwen3-4B | VSA-Qwen3-4B v2 | McNemar p | Veredicto |
|---|---:|---:|---:|---|
| MMLU (n=200) | 69,50 % | 65,50 % | 0,0768 | Sin diferencia significativa (empate) |
| ARC-Challenge (n=200) | 54,50 % | 55,50 % | 0,8145 | Sin diferencia significativa (empate) |
| HellaSwag (n=200) | 52,50 % | 54,00 % | 0,5811 | Sin diferencia significativa (empate) |
| GSM8K (n=200) | 85,00 % | 82,50 % | 0,5424 | Sin diferencia significativa (empate) |
| HumanEval (n=164) | 79,27 % | 72,56 % | 0,0433 | Caida significativa de 6,71 puntos |
| MBPP (n=200) | 55,00 % | 51,50 % | 0,1671 | Sin diferencia significativa (empate) |
| IFEval (n=200) | 86,00 % | 85,00 % | 0,7744 | Sin diferencia significativa (empate) |

Escalado de velocidad y RAM de estado y KV:

| Contexto | Velocidad donante | Velocidad VSA | Aceleracion | KV RAM donante | Estado + KV VSA | RAM ahorrada |
|---:|---:|---:|---:|---:|---:|---:|
| 2.048 | 58,5 tok/s | 54,8 tok/s | 0,94x | 288,0 MB | 166,1 MB | -42,3 % |
| 8.192 | 53,8 tok/s | 54,7 tok/s | 1,02x | 1.152,0 MB | 405,28 MB | -64,8 % |
| 16.384 | 58,3 tok/s | 53,6 tok/s | 0,92x | 2.304,0 MB | 725,73 MB | -68,5 % |
| 32.768 | 48,8 tok/s | 51,4 tok/s | 1,05x | 4.608,0 MB | 1.366,29 MB | -70,3 % |
| 65.536 | 30,4 tok/s | 47,8 tok/s | 1,57x | 9.216,0 MB | 2.645,22 MB | -71,3 % |

## Requisitos de hardware

- VRAM para pesos: aproximadamente 8 GB en bfloat16, dado el tamano de 4.000 millones de parametros; el repositorio completo ocupa 76 GB, por lo que conviene descargar solo el fichero `vsa_qwen3_4b_v2.pth`.
- VRAM adicional de estado y KV: desde 166,1 MB a 2.048 tokens hasta 2.645,22 MB a 65.536 tokens. El modo passkey exacto a 32.768 tokens anade 8,5 GB de pico.
- GPU recomendadas: A100 o H100 para contextos de 65.536 tokens y modo exacto; RTX 4090 (24 GB) suficiente para pesos en bfloat16 mas estado en contextos medios; GPUs consumer de 12-16 GB viables para contextos cortos.
- Cabe en GPU consumer: si, en tarjetas con al menos 12 GB de VRAM para pesos y contexto moderado; el modo streaming con ventana de 8.192 mantiene el estado en 398,3 MB.
- Opciones de despliegue: el autor proporciona el toolkit `vsa-lm` con `UniversalVSALM`, `VSARecurrentDecoder` y un servidor (`vsa_lm.server`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propietario (.pth) y la atencion hibrida no estandar.
- Latencia y throughput: 51-55 tok/s en contextos de 2.048 a 32.768 tokens y 47,8 tok/s a 65.536 tokens, medidos con Split-KV CUDA Graph y paso Triton fusionado. El modo streaming alcanza 53,6 tok/s con estado constante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| VSA-Qwen3-4B v2 | ~4.000 M | Hasta 65.536 (evaluado) | 65,50 % | 72,56 % | Apache-2.0 | PyTorch (.pth) |
| Qwen/Qwen3-4B (donante) | ~4.000 M | 32.768 (tipico en Qwen3) | 69,50 % | 79,27 % | Apache-2.0 | safetensors |
| Alternativas de ~4B | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion mas directa y con datos verificables es contra el propio modelo donante Qwen/Qwen3-4B: VSA pierde 4 puntos en MMLU (no significativo) y 6,71 puntos en HumanEval (significativo), a cambio de reducir el estado en mas del 70 % y acelerar la decodificacion 1,57x a 65.536 tokens. No se dispone de datos de otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Caida significativa de 6,71 puntos en HumanEval (p=0,0433), lo que desaconseja su uso como generador de codigo en produccion sin validacion adicional.
- MMLU cae 4 puntos (69,50 % a 65,50 %), aunque la prueba no alcanza significacion estadistica con n=200; el tamano muestral es pequeno en todos los benchmarks.
- El modelo solo ha sido evaluado en ingles segun los benchmarks reportados; no se documentan idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Los pesos se distribuyen en formato PyTorch propietario (.pth) y requieren el toolkit `vsa-lm`; no hay conversion a GGUF, safetensors ni integracion con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- El repositorio ocupa 76 GB, lo que puede implicar descargas largas y requisitos de almacenamiento considerables.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros; no se documentan evaluaciones de veracidad ni de sesgo.
- La edicion y el olvido de memoria algebraico, aunque reportados como exactos, no cuentan con evaluacion independiente; conviene validar en el dominio de produccion antes de confiar en ellos para cumplimiento normativo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validacion externa de la comunidad.
- Proyecto de un autor independiente: no hay garantias de mantenimiento a largo plazo del toolkit ni de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikkathree/vsa-qwen3-4b
- Modelo donante: https://huggingface.co/Qwen/Qwen3-4B
- Toolkit y arquitectura: https://github.com/Rikka3/vsa-lm
- Imagen de benchmarks: vsa_qwen3_4b_v2_benchmarks_benchmark.png (incluida en el repositorio del modelo)
