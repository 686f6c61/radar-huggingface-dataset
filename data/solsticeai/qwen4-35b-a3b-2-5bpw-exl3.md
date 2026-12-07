# SolsticeAI/Qwen4-35B-A3B-2.5bpw-EXL3

## Resumen

Qwen4-35B-A3B-2.5bpw-EXL3 es una cuantizacion EXL3 de 2,5 bits por peso del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por SolsticeAI. El objetivo es permitir la ejecucion de un modelo MoE de gran tamano en hardware con memoria limitada, reduciendo el peso a aproximadamente 35 GB en disco. Esta pensado para desarrolladores que quieren servir el modelo base con exllamav3 o TabbyAPI sin necesidad de GPUs de 80 GB.

El modelo base es un MoE multimodal (pipeline image-text-to-text) de la familia Qwen4, con arquitectura qwen4_moe. La cuantizacion emplea exllamav3 v1.7.0 con la opcion `-hq` y `-ngb 8`, e incluye la tabla de embeddings n-grama (`ngram_embedding.safetensors`) junto con los tensores cuantizados y el tokenizer/procesador de Qwen4.

Es relevante porque demuestra la viabilidad de cuantizar modelos MoE multimodales grandes a bitrates muy bajos (2,56 bits efectivos sin la cabeza, 2,62 incluyendo la cabeza de 6 bits) manteniendo una perplejidad razonable en wikitext-2 (7,6051 ± 0,0535). No hay descargas ni likes registrados, lo que sugiere que es una publicacion reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) |
| Parametros totales | 7.067.950.720 (según safetensors del repo cuantizado); el nombre del modelo base indica 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,5 bpw (bitrate final 2,56 sin cabeza, 2,62 incluyendo cabeza de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exllamav3, EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), segun los tags del repositorio. La cuantizacion no modifica la arquitectura: convierte los pesos a formato EXL3 con exllamav3 v1.7.0 mediante el comando `convert.py -b 2.5 -hq -ngb 8`, que aplica cuantizacion de 2,5 bits por peso con agrupacion de 8 y modo de alta calidad (`-hq`).

El repositorio incluye una tabla de embeddings n-grama (`ngram_embedding.safetensors`), los tensores cuantizados (`model-0000x-of-0000y.safetensors`) y los ficheros de tokenizer/procesador de Qwen4, que requieren `trust_remote_code`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (thinking mode, vision, audio): vision confirmada por el pipeline; otras no disponibles.

## Casos de uso

- Servicio de chat multimodal en produccion: el modelo puede gestionar conversaciones que combinan imagenes y texto, adecuado para asistentes que interpretan capturas o documentos escaneados. Se desplegaria con TabbyAPI (servidor compatible con OpenAI) cargando la carpeta descargada.
- Inferencia en GPUs de consumo: al ocupar aproximadamente 35 GB en disco y 2,5 bpw, puede ejecutarse en GPUs con 24-48 GB de VRAM, permitiendo prototipado local de un MoE multimodal sin infraestructura de centro de datos.
- Evaluacion de calidad de cuantizaciones: util para investigadores que comparan el impacto de EXL3 a 2,5 bpw frente a otros anchos (el repo multi-quant permite contrastar), usando la perplejidad de wikitext-2 como referencia.
- Despliegue en entornos con memoria restringida: integrable en pipelines de inferencia que usan exllamav3 como backend, reduciendo el coste de VRAM frente al modelo base sin cuantizar.
- Generacion de codigo asistida: si el modelo base conserva sus capacidades de codigo, podria usarse en asistentes de IDE; requeriria validacion previa porque no hay benchmarks publicados en esta ficha.
- Investigacion en cuantizacion de MoE: el repo incluye scripts de reproduccion y logs de perplejidad, lo que facilita replicar el proceso y estudiar el efecto de `-hq` y `-ngb 8`.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad wikitext-2 | 7,6051 ± 0,0535 |
| Bitrate final (sin cabeza) | 2,56 bpw |
| Bitrate final (con cabeza de 6 bits) | 2,62 bpw |
| Comprobacion de completitud | OK |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35 GB para los pesos en EXL3 2,5 bpw, mas overhead de contexto y cache KV; el total puede superar los 40 GB en funcion de la longitud de contexto.
- GPU recomendadas: A100 80 GB, H100, o GPUs consumer de 48 GB (RTX 6000 Ada). En GPUs de 24 GB probablemente no quepa completa.
- Cabe en consumer GPU: solo en modelos con 48 GB o mas; en 24 GB requeriria offloading o reducir contexto.
- Opciones de despliegue: exllamav3 (ejemplo `examples/chat.py -m ... -mode qwen4`) y TabbyAPI como servidor compatible con OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-2.5bpw-EXL3 (este) | 7.067.950.720 en safetensors (base 35B) | no disponible | EXL3 2,5 bpw | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (segun nombre) | no disponible | sin cuantizar | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | 35B (segun nombre) | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3 (multi-quant) | 35B (segun nombre) | no disponible | EXL3 varios anchos | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce perdida de calidad respecto al modelo base; la perplejidad de 7,6051 en wikitext-2 es la unica referencia objetiva disponible.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible; los idiomas no estan especificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y el cumplimiento de `trust_remote_code`.
- Requiere exllamav3 v1.7.0 o superior con soporte para Qwen4; versiones anteriores no cargaran el modelo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su funcionamiento en produccion.
- El numero de parametros del safetensors (7.067.950.720) no coincide con el "35B" del nombre; conviene verificar el conteo real de parametros del modelo base antes de planificar recursos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-2.5bpw-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- GGUF (llama.cpp): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3: https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
