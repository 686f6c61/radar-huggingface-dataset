# NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw

## Resumen

Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por NeoAiLabs. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, orientado a tareas de imagen-texto-a-texto y generacion de lenguaje. Esta version cuantizada reduce el peso del modelo a 4,139 bits por parametro en almacenamiento lineal, con `lm_head` y torre de vision a 6 bits y MTP a 4 bits, lo que permite ejecutarlo en GPU de consumo con un consumo de VRAM en torno a 18,1 GiB.

La relevancia de esta ficha radica en que ofrece un compromiso medido entre calidad y eficiencia: frente a la referencia BF16 (PPL 1,5385), esta cuantizacion alcanza una perplejidad de 1,6289 y un KL medio de 0,0798 sobre una traza de validacion de 54.089 tokens, con una velocidad de decodificacion de 58,6 tok/s a concurrencia 1 y 195,9 tok/s agregados a concurrencia 8 en una NVIDIA GB10 (DGX Spark). El repositorio incluye una tabla de embeddings n-grama (`ngram_embedding.safetensors`) de entre 8,0 y 15,7 GB que ExLlamaV3 transmite desde disco por defecto, de modo que el tamano de descarga (31,2 GB) no se corresponde con la VRAM necesaria.

El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en safetensors con la libreria exllamav3. Esta pensado para desarrolladores que quieran desplegar un MoE multimodal de gran tamano en hardware de gama alta de consumo o estaciones de trabajo con una sola GPU, sacrificando una cantidad moderada de calidad respecto al BF16 a cambio de una huella de memoria mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de vision y MTP |
| Parametros totales | 10.265.124.480 segun safetensors del repo cuantizado; el modelo base se denomina 35B-A3B (no disponible el desglose oficial de parametros totales y activos del base) |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | hasta 1M segun notas del autor (no benchmarkeado a 1M); prefill validado hasta 128k |
| Tipos de cuantizacion | EXL3 v1.7.0, politica `-hq`, 4,139 bpw lineal, `lm_head` 6 bits, vision 6 bits, MTP 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (pipeline image-text-to-text), segun los tags del repositorio. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos deben consultarse en la model card del modelo base. El repositorio cuantizado incluye ademas un modulo MTP (multi-token prediction), lo que sugiere soporte de decodificacion especulativa o prediccion multi-token en el base, aunque el autor indica que las mediciones de velocidad se hicieron sin modelo draft.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion NeoQuant: calibracion autocontenida sobre una traza canonica BF16 de 493.000 tokens generada por el propio modelo base, con politica `-hq` de ExLlamaV3 v1.7.0. El autor valida la calidad sobre una traza retenida de 54.089 tokens (referencia BF16 con PPL 1,5385 y suelo de ruido PPL/KL de 1,5411 / 0,0264) y documenta la procedencia y las mediciones en `manifest.json` y `benchmark.json`. La validacion es solo de texto: 8/8 comprobaciones de humo, PPL/KL retenidos y prefill hasta 128k; vision y contexto de 1M no se benchmarkearon por separado.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano, con modo thinking (segun la tabla de mediciones, "thinking off" en los tests de velocidad).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision cuantizada a 6 bits.
- Prediccion multi-token (MTP) integrada en el modelo base, cuantizada a 4 bits en esta version.
- Contexto largo: prefill validado hasta 128k tokens y soporte declarado de hasta 1M (no benchmarkeado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en una sola GPU de consumo: con ~18,1 GiB de VRAM en inferencia de texto y `ngram_stream_from_disk=True`, cabe en tarjetas de 24 GB como la RTX 4090, lo que permite ejecutar un modelo de escala 35B-A3B en estacion de trabajo.
- Asistentes de documentacion tecnica con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto para generar resumenes y explicaciones, usando la torre de vision a 6 bits.
- Analisis de documentos largos: el prefill validado a 128k tokens (3.518 tok/s en GB10) permite ingerir informes extensos y mantener conversaciones multi-turno sobre ellos, anadiendo ~2,5 GB de KV cache a 128k.
- Servicio de inferencia por lotes con alta concurrencia: los 195,9 tok/s agregados a concurrencia 8 en GB10 lo hacen adecuado para backends de generacion con varias peticiones simultaneas.
- Prototipado e investigacion en eficiencia de cuantizacion: la familia NeoQuant EXL3 (3.140, 4.139, 5.137 y 6.136 bpw) permite comparar curvas calidad-memoria-velocidad sobre el mismo modelo base con trazas y metricas documentadas.
- Generacion de codigo y texto tecnico en local: el modelo base Qwen4 esta orientado a generacion de lenguaje; esta cuantizacion permite integrarlo en flujos de desarrollo sin depender de APIs externas, siempre que se valide la calidad en la tarea concreta.
- Evaluacion de pipelines multimodales sin GPU de datacenter: al reducir la huella a ~18 GiB, equipos con una sola GPU pueden ejecutar pruebas de vision-lenguaje antes de escalar a A100/H100.

## Benchmarks y rendimiento

Datos publicados por el autor sobre una traza retenida de 54.089 tokens (referencia BF16: PPL 1,5385; suelo de ruido PPL/KL 1,5411 / 0,0264). Velocidad medida en NVIDIA GB10 (DGX Spark) con ExLlamaV3 v1.7.0, temperatura 0, thinking off y sin modelo draft.

| Repo | BPW | Tamano en disco | VRAM GPU | Smoke | PPL | KL medio | Decode C=1 | Decode C=8 (agg) | Prefill 32k / 128k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3.140bpw | 3,140 | 24,4 GB | ~14,2 GiB | 8/8 | 1,7815 | 0,1653 | 63,4 tok/s | 207,0 tok/s | 3.685 / 3.666 tok/s |
| **4.139bpw (esta ficha)** | **4,139** | **31,2 GB** | **~18,1 GiB** | **8/8** | **1,6289** | **0,0798** | **58,6 tok/s** | **195,9 tok/s** | **3.518 / 3.507 tok/s** |
| 5.137bpw | 5,137 | 37,9 GB | ~21,9 GiB | 8/8 | 1,5789 | 0,0486 | 52,6 tok/s | 176,9 tok/s | 3.420 / 3.415 tok/s |
| 6.136bpw | 6,136 | 44,7 GB | ~25,9 GiB | 8/8 | 1,5568 | 0,0344 | 49,8 tok/s | 189,0 tok/s | 3.406 / 3.418 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Vision y contexto de 1M no se benchmarkearon.

## Requisitos de hardware

- VRAM estimada: ~18,1 GiB de memoria pico asignada en PyTorch durante inferencia de texto con `ngram_stream_from_disk=True`; anadir ~2,5 GB de KV cache para 128k de contexto.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma medida por el autor; por huella de memoria, tarjetas de 24 GB o mas (RTX 4090, RTX 5090, A100 40 GB, H100) son candidatas razonables, aunque no se han publicado mediciones en ellas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, siempre que se mantenga la transmision de la tabla n-grama desde disco.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: 58,6 tok/s en decodificacion a concurrencia 1 y 195,9 tok/s agregados a concurrencia 8; prefill de 3.518 tok/s a 32k y 3.507 tok/s a 128k en NVIDIA GB10.
- Almacenamiento: el repo ocupa 31,2 GB, incluyendo la tabla `ngram_embedding.safetensors` de 8,0 a 15,7 GB que se lee desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL traza) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw | 10,27B en safetensors del repo; base 35B-A3B | hasta 1M declarado, 128k validado | 1,6289 | Apache 2.0 | Hugging Face (NeoAiLabs) |
| Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw | mismo base | idem | 1,5789 | Apache 2.0 | Hugging Face (NeoAiLabs) |
| Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw | mismo base | idem | 1,5568 | Apache 2.0 | Hugging Face (NeoAiLabs) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (segun denominacion) | idem | 1,5385 (referencia) | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks estandar ni de modelos de otros autores para una comparativa cruzada; la comparacion disponible es interna a la familia NeoQuant EXL3 y frente al base BF16.

## Limitaciones y advertencias

- Perdida de calidad respecto al BF16: PPL 1,6289 frente a 1,5385 de referencia y KL medio de 0,0798; aceptable para muchas tareas, pero conviene validar en el caso de uso concreto.
- Validacion limitada: solo se probo texto (8/8 smoke, PPL/KL y prefill hasta 128k); vision y contexto de 1M no se benchmarkearon, por lo que su comportamiento real es desconocido.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben evaluarse en la model card del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; inherente a los modelos generativos de gran escala.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los terminos del modelo base Qwen/Qwen4-35B-A3B.
- Dependencia de ExLlamaV3 v1.7.0: el formato EXL3 no es portable a otros runtimes sin conversion; usar el tokenizer canonico de Qwen4 con `trust_remote_code=True` en lugar de un fallback Jinja generico.
- Gestion de memoria: la tabla n-grama debe transmitirse desde disco (`ngram_stream_from_disk=True`); desactivar esa opcion dispara la VRAM muy por encima de los ~18,1 GiB indicados.
- Contexto de 1M: declarado pero no validado; el KV cache a 128k ya anade ~2,5 GB.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.140bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw
- Variante 5.137bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw
- Variante 6.136bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
