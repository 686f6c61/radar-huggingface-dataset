# staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF es una cuantizacion GGUF de un solo archivo del modelo rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated, que a su vez es una version "abliterated" (con los mecanismos de rechazo suprimidos) del DeepSeek-V4.1-Flash-1017 de DeepSeek. El autor de esta ficha, staccs, no entrena nada: solo recomprime los pesos originales mediante cuantizacion vectorial (VQ) de 11 bits con calibracion por activaciones, aplicada a los expertos enrutados de la arquitectura MoE.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 106.804.403.562 parametros totales segun los safetensors del repositorio, del cual 557.000 millones corresponden a expertos enrutados segun la model card (dato internamente inconsistente con el recuento de safetensors, ver limitaciones). El resultado es un unico archivo de 103,43 GB (96,3 GiB) que, junto con sidecars (torre de vision, drafter especulativo DSpark, esqueleto denso) y las tablas Engram originales de DeepSeek (~203 GB adicionales), permite servir el modelo.

Su relevancia es doble: por un lado demuestra una tecnica de compresion agresiva (1,39 bits por peso en los expertos enrutados, frente a los ~4,5 bpw de un q4_K convencional) con perdida medida de fidelidad respecto al profesor; por otro, su naturaleza abliterated y "uncensored" lo situa en el terreno de los modelos sin alineamiento de seguridad, con las implicaciones que ello conlleva. No es un modelo para produccion generalista: solo funciona con el servidor propietario ds4-server y no con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal en capas gated, torre de vision y tablas Engram n-gram |
| Parametros totales | 106.804.403.562 (safetensors); la model card cita 557B en expertos enrutados (dato no reconciliado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; la evaluacion cubre 2k y 16k tokens; KV fp16 a 8.192 tokens = 0,62 GiB |
| Tipos de cuantizacion | lecore-vq11cal: VQ 11 bits (2048 entradas) en expertos enrutados y compartidos; q4_K en esqueleto denso, embeddings y cabeza de salida; fp8 en engram_wkv |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de 103,43 GB); sidecars en GGUF; tablas Engram en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1017: un transformer MoE con atencion lineal en determinadas capas (el config original expone estado de atencion lineal no contabilizado en el calculo de KV), expertos compartidos mas expertos enrutados, un modulo MTP (multi-token prediction) con proyeccion principal, un indexer de atencion en capas gated y tablas Engram de n-gramas de gran tamano (~203 GB en dos shards de 101,5 GB cada uno) que actuan como memoria asociativa externa. Incorpora ademas una torre de vision para entrada de imagenes y un drafter especulativo DSpark.

El entrenamiento original (no documentado en esta ficha) corresponde a DeepSeek; el proceso de abliteration lo realizo rumplestilzken, y la cuantizacion la realizo staccs. La innovacion tecnica de esta build es la cuantizacion vectorial calibrada por activaciones: k-means ponderado por activacion sobre 65.536 tokens de calibracion, codebooks de 11 bits con 2048 entradas, alcanzando 1,39 bits por peso en los expertos enrutados con un coseno ponderado de 0,909; los expertos compartidos usan VQ11 con coseno 0,910. El esqueleto denso (q_a, q_b, kv, output_a, output_b, FFN de expertos compartidos, indexer.attn_q_b, MTP main_proj y cabeza de salida) se reemite como q4_K para aprovechar la ruta GEMV soportada por AMD. Se realizo comprobacion de paridad de decodificacion contra los pesos fuente y un escaneo de tipos de archivo, ambos superados.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento de multiples pasos y concatenacion de cadenas de pensamiento (hereda la capacidad del modelo base DeepSeek-V4.1-Flash).
- Entrada de imagenes a traves de la torre de vision sidecar (DeepSeek-V4.1-Flash.vision.gguf, 0,90 GiB).
- Decodificacion especulativa mediante el drafter DSpark (5,05 MiB), con tasa de aceptacion dependiente de la coherencia entre drafter y pesos.
- Memoria asociativa de n-gramas via tablas Engram, que actuan como recuperacion externa sin entrenamiento adicional.
- Supresion de rechazos (abliterated): el modelo no aplica las capas de rechazo del modelo original, lo que permite generar contenido que el base rechazaria.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo en, segun la model card.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio reproducible de VQ calibrada por activaciones a 1,39 bpw en un MoE de gran tamano, con metricas de fidelidad (KL, top-1, masa basura) publicadas para comparar tecnicas de compresion.
- Evaluacion de seguridad y red-teaming: al ser abliterated, permite estudiar el comportamiento de un modelo sin capas de rechazo en entornos controlados de investigacion sobre alineamiento y robustez.
- Experimentacion con memoria Engram: las tablas n-gram originales de DeepSeek se usan sin modificar, lo que permite investigar recuperacion asociativa externa en tareas de completado y conocimiento factual.
- Pruebas de decodificacion especulativa: el drafter DSpark y el esqueleto denso sidecar permiten medir tasas de aceptacion y aceleracion en un MoE de este tamano en hardware de gama alta.
- Analisis de fidelidad de cuantizacion en contextos largos: con evaluacion a 2k y 16k tokens, es util para estudiar como degrada la VQ al aumentar la ventana (PPL 2,821 a 2,950).
- Despliegue en hardware de gran memoria (128 GB Strix Halo): segun la model card, el quant encaja en el pool HIP medido de 107,87 GiB con 96,95 GiB totales a 8.192 tokens de contexto, lo que permite ejecucion local en una estacion de trabajo con GPU integrada AMD.
- Vision por computador en local: con la torre de vision sidecar se pueden procesar imagenes en un entorno sin conexion, util para prototipos de analisis documental o descripcion de imagenes.

## Benchmarks y rendimiento

Evaluacion de fidelidad de la cuantizacion frente al modelo profesor (rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated), sobre WikiText-2 test set, con la misma pasada forward oficial:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad | 2,821 | 2,950 |
| KL media vs fuente | 0,592 | 0,591 |
| KL mediana vs fuente | 0,046 | 0,093 |
| Acuerdo top-1 con fuente | 80,5% | 78,4% |
| Masa basura en ids reservados (media) | 1,91e-07 | 2,46e-07 |
| Masa basura en ids reservados (max) | 8,34e-05 | 8,92e-05 |
| Masa de escape fuera del top-50 fuente | 0,0340 | 0,0315 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden fidelidad de cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- VRAM para inferencia: 96,95 GiB totales con el quant lecore-vq11cal a 8.192 tokens de contexto (96,32 GiB de pesos + 0,62 GiB de KV fp16); el estado de atencion lineal no esta contabilizado.
- No cabe en GPU de 24 GB ni de 36 GB (segun la tabla de encaje de la model card).
- Cabe en 128 GB Strix Halo (pool HIP medido de 107,87 GiB).
- GPU recomendadas: no disponibles de forma explicita; por el perfil de memoria se requiere hardware de clase H100/H200/B200 o estaciones con memoria unificada de 128 GB o mas.
- Opciones de despliegue: exclusivamente ds4-server (staccs/ds4-winhip). No funciona con llama.cpp estandar. Los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos (#4, #5, #6) y, segun la model card, ningun checkpoint ha generado tokens todavia.
- Requiere ademas los sidecars de staccs/ds41-sidecars (vision 0,90 GiB, drafter 5,05 MiB, esqueleto denso 605,8 MiB) y los dos shards Engram de DeepSeek (~203 GB) pasados con `--engram-dir`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Este modelo (lecore-vq11cal) | 106,8B (safetensors) | 2k-16k evaluado | VQ 11 bits + q4_K | MIT | ds4-server unicamente |
| rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated (fuente) | 106,8B | no disponible | fp8/fp16 original | MIT | llama.cpp / vLLM / TGI (no confirmado) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 106,8B | no disponible | original | MIT | ecosistema DeepSeek |
| Q4_K_M convencional de un MoE de ~107B | ~107B | depende del runtime | q4_K_M (~4,5 bpw) | depende | llama.cpp, Ollama, vLLM |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada; los unicos puntos de referencia son el modelo fuente y el base, sin datos publicos de rendimiento en tareas.

## Limitaciones y advertencias

- Inconsistencia de parametros: los safetensors declaran 106.804.403.562 parametros totales, mientras la model card cita 557B en expertos enrutados; el dato de parametros activos no esta disponible. Conviene tratar las cifras de tamano con cautela.
- Naturaleza abliterated y "uncensored": el modelo no aplica los mecanismos de rechazo del base, por lo que puede generar contenido danino, sesgado o ilegal. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion introduce ademas una divergencia del 19,5% en top-1 a 2k y del 21,6% a 16k respecto al profesor.
- Solo ingles: la model card declara exclusivamente en; no hay soporte multilingue documentado.
- Dependencia de runtime propietario: solo funciona con ds4-server; no es compatible con llama.cpp estandar, Ollama ni vLLM. Los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos y no han generado tokens.
- Dependencia de sidecars y tablas Engram: el archivo de 103 GB no es autosuficiente; requiere ~203 GB adicionales de tablas Engram y tres sidecars para servir el modelo completo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el usuario.
- Fecha de creacion futura (2026-10-24) y actualizacion (2026-12-09): metadatos anomales que sugieren que el repositorio puede ser experimental o sintetico; verificar la integridad de los pesos antes de usarlo en produccion.
- Solo 1 like y 2.250 descargas: escasa validacion comunitaria; no hay evidencia independiente de calidad mas alla de la evaluacion del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Modelo base (abliterated): https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (vision, drafter, esqueleto denso): https://huggingface.co/staccs/ds41-sidecars
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
