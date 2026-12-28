# Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete cuantizado de un solo archivo (formato `.basalt`, version v8 STQ) publicado por Xylolabs sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `8108c1f477ea`). Su proposito es hacer viable la inferencia de un modelo multimodal de gran escala (entrada de imagen y texto, salida de texto) en estaciones de trabajo con GPU NVIDIA Blackwell, reduciendo el peso en disco a 271,72 GB o 337,92 GB segun la variante, frente a un repositorio original mucho mayor.

El modelo base es un lanzamiento de DeepSeek AI que, segun su propia model card, rinde de forma comparable a modelos abiertos de varias veces su tamano en los benchmarks evaluados, aunque por detras de los modelos propietarios lideres. La arquitectura combina un tronco transformer con enrutado por expertos (MoE), un cabezal de razonamiento especulativo denominado DSpark, un modulo Engram y vision en BF16.

Es relevante ahora porque demuestra una via practica de cuantizacion mixta por capas (Q8_0 para tronco y cabeza, Q6_K para embeddings, Q5_K para Engram, MXFP8 para el drafter DSpark, BF16 para vision y trellis PAIR1 por experto enrutado) que permite ejecutar un modelo de este volumen en hardware de workstation Blackwell con perdida de fidelidad medida en divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes adicionales (Engram, drafter DSpark, vision BF16); detalles completos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Basalt v8 STQ: Q8_0 (tronco y cabeza), Q6_K (embeddings), Q5_K (Engram), MXFP8 (drafter DSpark), BF16 (vision), PAIR1 trellis (expertos enrutados). Variantes STQ-2.7bpw y STQ-1.75bpw. Existen otras familias: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (basalt v8 STQ); formatos alternativos GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo multimodal image-text-to-text construido sobre un tronco transformer con mezcla de expertos enrutados. El paquete Basalt conserva el tronco y la cabeza de salida en Q8_0, los embeddings en Q6_K, el modulo Engram en Q5_K, el drafter especulativo DSpark en MXFP8 y la torre de vision en BF16, mientras que los expertos enrutados se almacenan en un formato trellis PAIR1 por experto. Es un esquema de cuantizacion heterogeneo que asigna mas bits a las capas mas sensibles y menos a los expertos, donde el error se compensa por el enrutado disperso.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion. La model card del modelo base si menciona un historial de versiones (DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017) enfocado a corregir limitaciones de versiones previas, pero sin detallar el procedimiento de entrenamiento.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada y produce texto como salida (`image-text-to-text`).
- Razonamiento y conversacion multi-turno, segun el uso previsto del modelo base.
- Decodificacion especulativa mediante el drafter DSpark, empaquetado en MXFP8 dentro del archivo Basalt.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado en la ficha de Hugging Face.
- Modulo Engram: presente en el paquete (cuantizado en Q5_K), sin descripcion funcional en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo multimodal grande en workstation Blackwell: `basalt serve` permite cargar directamente el archivo `.basalt` y servir el modelo en una o varias GPU, lo que facilita ejecutar un modelo que de otro modo no cabria en 256 GB de VRAM disponible.
- Analisis de documentos con imagenes en entorno privado: la torre de vision en BF16 conserva la precision original, lo que es adecuado para tareas como extraccion de informacion de capturas, facturas o graficos sin depender de APIs externas.
- Reparto entre dos GPU con `--gpu-mode split`: para equipos con dos aceleradores que en conjunto alcanzan los 188,8 GiB cargados de la variante STQ-2.7bpw, lo que permite servir el modelo completo sin desbordar la memoria.
- Evaluacion de trade-offs de cuantizacion: las variantes STQ-2.7bpw y STQ-1.75bpw permiten medir el impacto en calidad (KL de 0,053625 a 0,162303 en chat) y elegir segun la restriccion de VRAM disponible.
- Integracion en pipelines experimentales de lenguajes con agentes: la model card incluye un prompt para que un agente de codigo descargue y levante el modelo siguiendo las instrucciones del repositorio, util para aprovisionar entornos de pruebas.
- Comparacion frente a formatos alternativos: el repositorio proporciona metricas cruzadas en `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que sirve para seleccionar entre Basalt, GGUF, NVFP4 y MLX segun el hardware objetivo (Blackwell, Apple Silicon, etc.).

## Benchmarks y rendimiento

La model card publica divergencia KL de los expertos enrutados medidos en 2x NVIDIA H200 frente al modelo original, sobre WikiText-2, chat y texto reservado (8.176 tokens por split, 40 prompts greedy). Nota importante: las puntuaciones se midieron sobre los paquetes Sushi, que contienen los mismos expertos, no sobre Basalt.

| Variante | Archivo | Tamano en disco | Cargado en memoria | WikiText-2 KL | Chat KL | Held-out KL |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | `DeepSeek-V4.1-Flash-1214-STQ-2.7bpw.basalt` | 337,92 GB | 188,8 GiB | 0,095238 | 0,053625 | 0,075499 |
| Xylolabs STQ-1.75bpw | `DeepSeek-V4.1-Flash-1214-STQ-1.75bpw.basalt` | 271,72 GB | 127,1 GiB | 0,285300 | 0,162303 | 0,172852 |

No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) de esta variante cuantizada en la informacion disponible. La model card del modelo base menciona una tabla comparativa con DS-V4.1-Flash-1017, Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol y Claude, pero el contenido de esa tabla aparece truncado en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 188,8 GiB cargados para STQ-2.7bpw y 127,1 GiB para STQ-1.75bpw, segun las metricas de la propia model card.
- GPU objetivo: NVIDIA Blackwell para estaciones de trabajo. El autor indica que `basalt serve` funciona en una o varias GPU Blackwell.
- Mediciones de calidad realizadas en 2x NVIDIA H200 (no es necesariamente el hardware de despliegue, pero indica el entorno de evaluacion).
- Cabida en GPU de consumo: no disponible; no se menciona soporte para RTX 4090 ni tarjetas de gama consumer.
- Despliegue: `basalt serve <archivo>.basalt`, con opciones `--gpu 0,1 --gpu-mode split` para repartir entre dos GPU. Existen formatos alternativos del mismo modelo en GGUF, NVFP4 y MLX (4-bit y 3-bit) para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-V4.1-Flash-1214-Basalt (STQ-2.7bpw / 1.75bpw) | No disponible | No disponible | `.basalt` | MIT | 337,92 GB / 271,72 GB en disco; 188,8 / 127,1 GiB cargados; KL chat 0,053625 / 0,162303 |
| Xylolabs DeepSeek-V4.1-Flash-1214-GGUF | No disponible | No disponible | GGUF | MIT | Enlazado como formato alternativo |
| Xylolabs DeepSeek-V4.1-Flash-1214-NVFP4 | No disponible | No disponible | NVFP4 | MIT | Enlazado como formato alternativo |
| Xylolabs DeepSeek-V4.1-Flash-1214-MLX-3bit / 4bit | No disponible | No disponible | MLX | MIT | Pensados para Apple Silicon |
| Xylolabs DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw / 1.75bpw | No disponible | No disponible | Sushi STQ | MIT | Mismos expertos que Basalt; base de las mediciones KL publicadas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | No disponible | No disponible | Safetensors y otros | MIT | Modelo base sin cuantizacion de terceros |

No se dispone en la informacion proporcionada de comparativas numericas con otros modelos de la misma categoria (mismo tamano o misma tarea), salvo la tabla truncada del modelo base con DS-V4.1-Flash-1017, Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol y Claude.

## Limitaciones y advertencias

- La cuantizacion STQ-1.75bpw introduce una divergencia KL notablemente mayor que la STQ-2.7bpw (0,285300 frente a 0,095238 en WikiText-2; 0,162303 frente a 0,053625 en chat). En produccion conviene medir el impacto antes de elegir la variante mas ligera.
- Las metricas KL publicadas se calcularon sobre los paquetes Sushi con los mismos expertos enrutados, no directamente sobre Basalt. Asumen que el tronco y la cabeza Q8_0 de Basalt se comportan igual que en Sushi.
- La evaluacion de calidad se hizo en 2x NVIDIA H200, mientras que el despliegue objetivo es Blackwell; no se publican numeros de rendimiento (latencia, throughput) en el hardware de destino.
- Licencia MIT, la misma que el modelo base, segun el autor; revisense `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- El campo de idiomas no esta poblado en la ficha de Hugging Face: no se puede confirmar cobertura multilingue.
- No se documenta el soporte de tool calling ni de comportamiento agentico en las fichas; si se necesita, hay que verificarlo empiricamente.
- El modelo depende del runtime `basalt` (repositorio externo), por lo que la portabilidad a otros motores de inferencia depende de disponibilidad de conversiones a GGUF, NVFP4 u otros formatos.
- No consta el numero de parametros totales ni activos ni la longitud de contexto; para planificar la longitud de prompts y sesiones multi-turno hay que consultar la ficha del modelo base.
- Es un modelo multimodal: el riesgo de alucinacion en tareas de vision no viene mitigado por la cuantizacion, que afecta a la fidelidad de pesos pero no cambia la naturaleza probabilistica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versiones anteriores del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash y https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio del runtime basalt: https://github.com/jesdga95/basalt
- Guia de despliegue en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-basalt/
- Repositorio de herramientas de cuantizacion (Xylolabs tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Formatos alternativos: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Archivos de benchmarks y CSV de precision: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio del modelo
- Ficha de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Sitio de DeepSeek: https://www.deepseek.com/ y chat: https://chat.deepseek.com/
