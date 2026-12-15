# PYTHAI/Bonsai-8B-gguf-fork

## Resumen

Bonsai-8B-gguf-fork es un fork del repositorio prism-ml/Bonsai-8B-gguf mantenido por PYTHAI, que distribuye un modelo de lenguaje de 8.188.548.096 parametros (aproximadamente 6.95B no-embedding) cuantizado a 1 bit extremo en formato GGUF Q1_0. El modelo original lo desarrolla Prism ML y se basa en la arquitectura densa de Qwen3-8B (GQA con 32 cabezas de consulta y 8 de clave/valor, MLP SwiGLU, RoPE y RMSNorm, 36 bloques decodificadores). El fork conserva pesos, licencia Apache 2.0 y NOTICE.txt sin cambios respecto al commit `48516770dd04643643e9f9019a2a349cf26c5dbd` del repositorio upstream.

La propuesta tecnica de Bonsai es llevar la cuantizacion a 1 bit de extremo a extremo: embeddings, proyecciones de atencion, proyecciones MLP y LM head usan pesos de 1 bit con un factor de escala FP16 compartido cada 128 pesos (1.125 bits efectivos por peso). El resultado es un peso en memoria de 1.15 GB frente a 16.38 GB en FP16, una reduccion del 93,0 % (14,2x), con kernels de descompresion inline en llama.cpp que evitan materializar FP16. Segun la model card, rinde 6,2x mas rapido en una RTX 4090 y consume 4-5x menos energia por token, con una puntuacion media de 70,5 en seis categorias de benchmark.

Es relevante ahora porque demuestra que un modelo de 8B puede ejecutarse en dispositivos con GPU muy limitada (moviles Android, iPhone via Locally AI, Mac con Metal o CPU) manteniendo calidad cercana a modelos de 8B en precision completa. El fork de PYTHAI anade trazabilidad de procedencia (FORK.json, checksums SHA-256) y documenta su uso como unico cerebro del proyecto mindX sobre el motor Rust bankML, con 4.096 tokens de contexto y un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3-8B: GQA (32 cabezas query / 8 KV), MLP SwiGLU, RoPE, RMSNorm, 36 bloques decodificadores |
| Parametros totales | 8.188.548.096 (8.19B; ~6.95B no-embedding) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | GGUF Q1_0 (g128, 1 bit por peso + escala FP16 cada 128 pesos; 1.125 bits efectivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q1_0); existe variante MLX 1-bit g128 en el repo upstream |
| Tamano en memoria | 1.15 GB (14,2x menor que FP16 de 16.38 GB) |
| Tamano del repo | 1.2 GB |
| Vocabulario | 151.936 tokens |
| Libreria | llama.cpp |
| Modelo base | prism-ml/Bonsai-8B-unpacked |

## Arquitectura y entrenamiento

Bonsai-8B emplea la arquitectura densa de Qwen3-8B con 36 bloques decodificadores, atencion con GQA (32 cabezas de consulta y 8 de clave/valor), MLP SwiGLU, RoPE y RMSNorm, con un vocabulario de 151.936 tokens. La innovacion principal es la cuantizacion end-to-end a 1 bit: cada peso se representa con un bit de signo (`0` mapea a `-scale`, `1` mapea a `+scale`) y una escala FP16 compartida por grupo de 128 pesos, lo que da 1.125 bits efectivos por parametro. La cobertura 1-bit alcanza embeddings, proyecciones de atencion, proyecciones MLP y LM head.

El formato GGUF Q1_0 incluye kernels de descompresion inline para CUDA y Metal, de modo que la inferencia no necesita materializar los pesos en FP16. El fork de PYTHAI mantiene los pesos y la licencia sin modificar respecto al repositorio upstream y carga en llama.cpp mainline mediante el tipo ggml Q1_0. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y resolucion de tareas de conocimiento general, con una puntuacion media de 70,5 en seis categorias de benchmark segun la model card.
- Ejecucion en dispositivo (on-device) en CUDA, Metal, Android y CPU.
- Compatibilidad con llama.cpp mainline (tipo ggml Q1_0) y con el ecosistema GGUF.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Uso como motor de un agente conversacional multi-turno en el proyecto mindX, con 4.096 tokens de contexto en ese despliegue concreto.
- Soporte de plantilla de chat embebida en el GGUF.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en movil y dispositivos de borde: con 1.15 GB de pesos en memoria, el modelo cabe en telefonos Android e iPhone (via Locally AI) y en Mac con Metal, permitiendo asistentes locales sin conexion a la nube.
- Asistente conversacional en el proyecto mindX: el fork se usa como unico modelo del sistema, servido por el motor Rust bankML con un hilo de CPU y 4.096 tokens de contexto; es adecuado porque el consumo de memoria es minimo y la latencia es aceptable para consultas no interactivas (2,5 tokens/s en prompts cortos).
- Prototipado rapido en portatiles sin GPU dedicada: al cargar en llama.cpp mainline con Q1_0, cualquier equipo con 2 GB de RAM libre puede ejecutar el modelo, lo que facilita pruebas de prompts y evaluaciones cualitativas.
- Servicio de generacion de texto de bajo coste energetico: la model card reporta 4-5x menos energia por token que FP16, lo que lo hace adecuado para despliegues con restricciones termicas o de bateria.
- Evaluacion comparativa de cuantizacion 1-bit: investigadores que quieran medir la degradacion de calidad frente a FP16 pueden usar este GGUF como referencia reproducible (checksums SHA-256 documentados en FORK.json).
- Integracion en pipelines de CI/CD ligeros: el repo de 1.2 GB y la compatibilidad con llama.cpp permiten incluir el modelo en contenedores pequenos para tareas de generacion de texto, resumen o clasificacion sin acceso a GPU de datacenter.
- Despliegue en entornos air-gapped: al ser un unico archivo GGUF con tokenizer y plantilla de chat embebidos, se puede distribuir y verificar por hash en redes aisladas.

## Benchmarks y rendimiento

La model card indica una puntuacion media de 70,5 en seis categorias de benchmark, comparable a modelos de 8B en precision completa, pero no desglosa los resultados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. Tampoco se publican tablas comparativas con modelos similares.

Datos de rendimiento medidos en el nodo de mindX (2026-12-15, bankML 0.4.4, un hilo de CPU, sin GPU, 4.096 tokens de contexto):

| Metrica | Valor |
|---|---|
| Prompt | 781 tokens |
| Respuesta generada | 287 tokens |
| Tiempo total | 506 s |
| Velocidad de lectura | 2,1 tokens/s |
| Velocidad de escritura | 2,0 tokens/s (2,5 tokens/s en prompts cortos) |

La model card tambien reporta 6,2x mas rapido en RTX 4090 frente a FP16, sin cifras absolutas de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.15 GB de pesos en memoria (Q1_0) mas overhead de contexto y KV cache; el archivo en disco ocupa 1.16 GB.
- GPU recomendadas: RTX 4090 (6,2x mas rapida que FP16 segun la model card), GPUs CUDA de datacenter (RTX/A100/H100 mencionadas generically como "RTX/datacenter"), Apple Silicon con Metal.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 2 GB o mas de VRAM; tambien en Android, iPhone (Locally AI) y Mac.
- Opciones de despliegue: llama.cpp mainline (tipo ggml Q1_0), fork de llama.cpp de PrismML con kernels CUDA y Metal, fork de MLX para Apple Silicon, mlx-swift para iOS/macOS, y el motor Rust bankML usado por mindX.
- Latencia y throughput: en CPU de un solo hilo con bankML, 2,0-2,5 tokens/s de escritura; en RTX 4090, 6,2x mas rapido que FP16 (sin cifra absoluta disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Bonsai-8B-gguf-fork (este) | 8.19B | 65.536 | GGUF Q1_0 (1 bit) | Apache 2.0 | 1.15 GB en memoria, 70,5 de media en 6 categorias |
| Bonsai-8B-gguf (upstream) | 8.19B | 65.536 | GGUF Q1_0 | Apache 2.0 | Mismo modelo sin el fork de PYTHAI |
| Bonsai-8B-mlx-1bit | 8.19B | 65.536 | MLX 1-bit g128 | Apache 2.0 | 1.28 GB, inferencia nativa en Apple Silicon |
| Qwen3-8B (FP16) | ~8.19B | 65.536 | FP16 | Apache 2.0 | 16.38 GB en memoria, referencia de precision completa |

No se dispone de comparativas con otros modelos de 8B cuantizados a 1 bit en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1 bit introduce degradacion de calidad frente a FP16; la model card solo reporta una media agregada de 70,5 sin desglose por tarea.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de fidelidad factual.
- Idiomas soportados no disponibles; el vocabulario de 151.936 tokens sugiere cobertura multilingue, pero no se documenta cuales.
- El despliegue en mindX usa solo 4.096 tokens de contexto, muy por debajo de los 65.536 nominales, por limitaciones del motor bankML.
- El throughput en CPU de un hilo es muy bajo (2,0-2,5 tokens/s), lo que limita su uso interactivo en ese escenario.
- Aunque la licencia es Apache 2.0, el fork debe conservar LICENSE y NOTICE.txt y documentar procedencia (FORK.json, checksums SHA-256).
- El modelo depende de kernels especificos (ggml Q1_0 en llama.cpp mainline o forks de PrismML); versiones antiguas de llama.cpp pueden no cargarlo.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento explicito, por lo que no es adecuado para pipelines que las requieran sin verificacion previa.
- El fork tiene 142 descargas y 0 likes en el momento de la consulta; el soporte comunitario es limitado.

## Enlaces

- Repositorio Hugging Face del fork: https://huggingface.co/PYTHAI/Bonsai-8B-gguf-fork
- Repositorio upstream: https://huggingface.co/prism-ml/Bonsai-8B-gguf
- Modelo base sin cuantizar: https://huggingface.co/prism-ml/Bonsai-8B-unpacked
- Variante MLX 1-bit: https://huggingface.co/prism-ml/Bonsai-8B-mlx-1bit
- Web de Prism ML: https://prismml.com
- Whitepaper: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/1-bit-bonsai-8b-whitepaper.pdf
- Repositorio de demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Notebook de Colab: https://colab.research.google.com/drive/1EzyAaQ2nwDv_1X0jaC5XiVC3ZREg9bdG?usp=sharing
- Discord de PrismML: https://discord.gg/prismml
- Fork de llama.cpp con kernels 1-bit: https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift: https://github.com/PrismML-Eng/mlx-swift
- Locally AI (soporte iPhone): https://locallyai.app/
- Proyecto mindX en Hugging Face Spaces: https://huggingface.co/spaces/PYTHAI/mindX
- Sitio de mindX: https://mindx.pythai.net
- Motor bankML: https://github.com/cryptoAGI/bankml
