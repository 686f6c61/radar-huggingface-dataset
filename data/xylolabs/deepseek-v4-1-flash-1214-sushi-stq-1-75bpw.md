# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es un pack cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Xylolabs mediante su formato propietario Sushi STQ (trellis). El pack reduce el modelo a 1,75 bits por peso, con un tamaño de repositorio de 331,71 GB y un uso residente en RAM de 119,8 GiB, pensado para ejecutarse en Macs con Apple Silicon de 128 a 192 GB de memoria unificada.

El modelo base es un modelo multimodal de DeepSeek (pipeline image-text-to-text) de la familia V4.1-Flash, una versión optimizada y de menor tamaño que, según la model card, alcanza rendimiento comparable a modelos open source varias veces mayores en tareas de agentes, terminal y razonamiento científico. El pack cuantizado mantiene visión en BF16 y decodificación especulativa de 3 etapas (DSpark), y requiere descargar dos shards de Engram en FP8 desde el repositorio upstream.

La relevancia de este pack radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo Apple Silicon con requisitos de memoria reducidos, a costa de una pérdida de precisión medible (KL de 0,16-0,29 y top-1 del 82-84 % frente a la referencia FP8/MXFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (deepseek_v41), con módulo Engram en FP8 y visión en BF16 |
| Parametros totales | no disponible (el recuento del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sushi STQ trellis a 1,75 bpw (pesos); FP8 para Engram; BF16 para visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pack trellis, librería `trellis`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer multimodal de la familia DeepSeek V4.1, sucesor de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La model card del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información disponible indica que el modelo integra un componente denominado Engram (almacenado en FP8) y capacidades de visión (en BF16 en este pack).

El pack de Xylolabs aplica una cuantización trellis (Sushi STQ) a 1,75 bits por peso, por debajo de 4,5 bits por peso según la propia model card. Incluye decodificación especulativa de 3 etapas (DSpark) y mantiene los shards de Engram sin modificar, que se transmiten en streaming desde SSD. La evaluación de precisión se realizó en 2x NVIDIA H200 frente a la referencia upstream FP8/MXFP4 sobre WikiText-2, chat y texto reservado (8.176 tokens predichos por split, 40 prompts greedy).

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes y texto combinados (visión en BF16).
- Razonamiento y resolución de tareas de agentes: la model card del modelo base reporta resultados en Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1.
- Razonamiento matemático y científico (THU-ResearchMath).
- Capacidades de agente y ejecución de tareas multi-paso en entornos de terminal y sistemas operativos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Ejecución local de un modelo multimodal grande en Macs Apple Silicon de 128-192 GB: el pack permite cargar el modelo con 119,8 GiB residentes en RAM y streaming de Engram desde SSD, algo inviable con los pesos en precisión completa.
- Asistencia de programación y tareas de terminal en local: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que puede usarse como agente de código en entornos de desarrollo sin depender de la nube.
- Automatización de tareas de escritorio y agentes de sistema operativo: el modelo base reporta 83,3 en OSWorld V2.1, lo que lo hace adecuado para agentes que interactúan con interfaces gráficas.
- Análisis de documentos con imágenes: al soportar image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto en un flujo conversacional.
- Investigación matemática y científica asistida: con 65,7 en THU-ResearchMath en el modelo base, es utilizable para exploración de problemas y verificación de derivaciones.
- Prototipado y evaluación de modelos cuantizados: el pack incluye métricas de fidelidad (KL, top-1) frente a la referencia, lo que lo convierte en un caso de estudio para investigar cuantización trellis a muy baja precisión.
- Despliegue de un asistente conversacional privado en hardware de escritorio: la licencia MIT y la ejecución local permiten usar el modelo sin enviar datos a servicios externos.

## Benchmarks y rendimiento

La model card del pack reporta métricas de fidelidad frente a la referencia upstream FP8/MXFP4, medidas en 2x NVIDIA H200 (8.176 tokens predichos por split, 40 prompts greedy):

| Pack | Tamaño | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 331,71 GB | 119,8 GiB | 0,285300 | 84,21 % | 0,162303 | 82,63 % | 0,172852 | 82,91 % | 40/40 |

La model card del modelo base DeepSeek-V4.1-Flash-1214 incluye la siguiente tabla comparativa (los valores de la fila THU-ResearchMath están incompletos en la información disponible):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42 (incompleto) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 119,8 GiB residentes en RAM para el pack STQ-1,75bpw, más streaming de Engram en FP8 desde SSD; los shards de Engram suman 203,07 GB adicionales que deben descargarse del repositorio upstream.
- Hardware objetivo: Macs Apple Silicon con 128 a 192 GB de memoria unificada (según la model card).
- GPU NVIDIA: la evaluación de precisión se realizó en 2x NVIDIA H200, pero el pack está orientado a Apple Silicon.
- ¿Cabe en GPU de consumo? No en RTX 4090 (24 GB) ni similares; el modelo requiere al menos 128 GB de memoria unificada.
- Opciones de despliegue: el pack se ejecuta con la herramienta `sushi` (https://github.com/beamivalice/sushi) en Apple Silicon. Existen formatos alternativos del mismo autor: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw y Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información disponible no incluye una comparativa directa con otros packs cuantizados del mismo modelo, salvo el STQ-2.7bpw y el resto de formatos del mismo autor, cuyos datos de precisión no se detallan en la información proporcionada. La model card del modelo base compara con modelos de la misma categoría (agentes y razonamiento):

| Modelo | Terminal-Bench 4.1 | Terminal-Bench Science 0.1 | SWE-sweep | OSWorld V2.1 | Licencia |
|---|---:|---:|---:|---:|---|
| DS-V4.1-Flash-1214 | 61,1 | 46,5 | 13,1 | 83,3 | MIT |
| DS-V4.1-Flash-1017 | 39,2 | 11,3 | 4,9 | 74,9 | no disponible |
| Minimax M4 | 56,6 | 42,9 | 3,9 | 80,0 | no disponible |
| Kimi K3.1 Pro | 68,2 | 38,1 | 2,9 | 79,6 | no disponible |
| GPT 6.2 Sol | 61,5 | 67,1 | 11,6 | 75,5 | propietaria |
| Claude Opus 5.5 | 66,4 | 63,3 | 10,1 | 87,2 | propietaria |

Parámetros, contexto y disponibilidad de los modelos comparados: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,75 bpw introduce pérdida de precisión medible: KL de 0,285 en WikiText-2, 0,162 en chat y 0,173 en texto reservado, con top-1 del 82-84 % frente a la referencia FP8/MXFP4.
- El pack no es autocontenido: requiere descargar dos shards de Engram (203,07 GB) del repositorio upstream y verificar sus hashes SHA-256.
- El despliegue está restringido a Apple Silicon mediante la herramienta `sushi`; no hay instrucciones para vLLM, llama.cpp u otros motores en la información disponible.
- El streaming de Engram desde SSD puede introducir latencia dependiente del almacenamiento.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño o VRAM.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma o contexto: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y los shards de Engram tienen su propia licencia (MIT según la model card del pack), que conviene verificar en el repositorio upstream.
- La model card del modelo base indica que, pese a su rendimiento, sigue por detrás de los principales modelos propietarios.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio upstream (revisión 8108c1f477ea): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Formato Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Formato Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Herramienta de ejecución `sushi`: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
