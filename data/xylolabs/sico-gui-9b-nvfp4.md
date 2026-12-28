# Xylolabs/Sico-GUI-9B-NVFP4

## Resumen

Sico-GUI-9B-NVFP4 es la versión cuantizada en NVFP4 (4 bits) de Sico-GUI-9B, un agente multimodal de interfaz gráfica para Android desarrollado por Microsoft Sico. El modelo base parte de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de un ciclo de «co-evolución datos-modelo», en el que las interacciones del agente alimentan la siguiente iteración de datos de entrenamiento. La tarea principal es observar la pantalla del teléfono mediante capturas y ejecutar acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Esta ficha corresponde a la conversión cuantizada publicada por Xylolabs, que reduce el peso de los pesos a 8,88 GB (frente a los ~18 GB de BF16) con una divergencia KL media de 0,03392 y una coincidencia top-1 del 92,26 % respecto al modelo en BF16 sobre ventanas de 512 tokens. La relevancia práctica es que permite servir un agente GUI de 9B con 262.144 tokens de contexto en una GPU de 16 GB, por ejemplo una NVIDIA DGX Spark, usando vLLM con el backend `modelopt_fp4`.

Arquitectura decoder-only multimodal (imagen + texto → texto), 9.000 millones de parámetros, contexto de 262.144 tokens y licencia MIT, la misma que el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basada en Qwen3.5 |
| Parametros totales | 9B (aproximado, según el nombre del modelo y la model card) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (el ejemplo de despliegue en vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits con escalas de bloque, activaciones en 16 bits) mediante NVIDIA ModelOpt; el repositorio se etiqueta como 8-bit y cuantizado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (dos shards, 8,88 GB; repositorio de 8,9 GB) |
| Modelo base | microsoft/Sico-GUI-9B (commit 8c59be4780) |
| Biblioteca | transformers (safetensors, tags: qwen3_5, image-text-to-text, nvfp4, quantized, conversational, endpoints_compatible) |
| Entradas | Tarea del usuario en texto, captura de pantalla actual, resúmenes de pasos previos |
| Salidas | Bloque de razonamiento + resumen del paso, seguido de un bloque de tool call con una acción JSON etiquetada en XML |
| Fecha de publicación | 2026-12-21 (actualizado 2026-12-28) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa texto e imágenes (capturas de pantalla de Android) y emite texto estructurado. Se ha obtenido por ajuste fino de Qwen3.5-9B durante siete rondas de co-evolución datos-modelo, un bucle cerrado en el que las trazas de interacción del agente se convierten en datos de entrenamiento para la siguiente ronda. La ventana de entrenamiento es de octubre a noviembre de 2026, con un cómputo total de 8 × NVIDIA H20 durante 4,5 días (la model card está truncada en ese punto, por lo que no se detallan más cifras de tokens de entrenamiento ni si hubo RLHF o DPO).

La cuantización NVFP4 de Xylolabs se aplica como W4A16 (pesos en 4 bits, activaciones en 16 bits) usando NVIDIA ModelOpt y se sirve en vLLM con la opción `--quantization modelopt_fp4`. Las láminas de pesos que vLLM fusiona comparten una escala común. Existe una variante que también cuantiza las activaciones a 4 bits, pero empeora la perplejidad en la DGX Spark (13,3 y 16,2 frente a 12,9 y 15,7 de la versión de solo pesos).

## Capacidades

- Comprensión de imágenes: interpretación de capturas de pantalla de Android como entrada visual junto con la instrucción del usuario.
- Generación de acciones accionables en formato JSON etiquetado en XML: tap, type, scroll, navigate y answer.
- Emisión de un bloque de razonamiento y resumen del paso antes de cada tool call, lo que facilita la trazabilidad de la decisión.
- Ejecución de tareas de extremo a extremo en un flujo multi-paso, manteniendo un resumen del historial de pasos.
- Tool calling / function calling estructurado, orientado a agentes de automatización de interfaz.
- Contexto largo de hasta 262.144 tokens, suficiente para trazas largas de interacción con resúmenes de pasos previos.
- Conversación multi-turno (el pipeline es image-text-to-text y el repositorio se etiqueta como conversational).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas E2E en Android: el modelo recibe una captura y una instrucción y emite la acción siguiente, de modo que puede integrarse en un harness de pruebas que ejecute las acciones y reenvíe la nueva captura hasta completar el flujo.
- Asistente personal en dispositivo: un agente local que lee notificaciones, ajustes o formularios en pantalla y ejecuta la acción solicitada por el usuario, con inferencia en una GPU de 16 GB.
- Accesibilidad: convertir una instrucción en lenguaje natural en una secuencia de acciones sobre la interfaz, útil para usuarios con dificultades motoras.
- Recolección y etiquetado de datos de interacción: el agente genera trazas (pantalla → razonamiento → acción) que alimentan nuevas rondas de fine-tuning dentro del propio bucle de co-evolución.
- Automatización de tareas repetitivas en apps: rellenado de formularios, navegación entre pantallas y extracción de respuestas mediante la acción `answer`.
- Despliegue con API compatible con endpoints de Hugging Face: el tag `endpoints_compatible` permite servirlo en infraestructura gestionada o en vLLM propio (`vllm serve Xylolabs/Sico-GUI-9B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`).
- Investigación sobre cuantización de agentes multimodales: los datos de KL por ventana y tamaño permiten comparar la degradación de la cuantización NVFP4 frente a BF16 en tareas de agente.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización NVFP4 frente a BF16 (ventanas de 512 tokens: 80 de WikiText-2, 39 de chat, 40 held-out), con las escalas que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,88 GB | 0,03164 | 0,03456 | 0,03555 | 0,03392 | 92,26 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 12,9 | 15,7 |
| BF16, NVIDIA DGX Spark | - | 12,6 | 15,5 |

No se han publicado resultados de benchmarks de tareas de agente (tipo GUI grounding o tasa de éxito por tarea) en la información disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan 8,9 GB y la caché para un contexto de 32K, 1,1 GB; sumando los buffers de vLLM, el autor recomienda planificar para una GPU de 16 GB.
- GPU recomendadas: NVIDIA DGX Spark (donde se ha validado el comando de arranque); cualquier GPU Blackwell que soporte NVFP4 de forma nativa es el perfil previsto.
- Grado consumidor: cabe en una GPU de 16 GB como RTX 4090 o RTX 5080, siempre que el runtime admita NVFP4; no se dispone de datos de validación en esas tarjetas.
- Despliegue: vLLM 0.35.0rc1.dev499 o posterior con `--quantization modelopt_fp4` y `--gpu-memory-utilization 0.8` cuando la memoria compartida con la CPU (DGX Spark).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-NVFP4 (este) | 9B | 262.144 | NVFP4 (W4A16), 8,88 GB | MIT | Hugging Face, 181 descargas |
| microsoft/Sico-GUI-9B | 9B | 262.144 | BF16 (sin cuantizar) | MIT | Hugging Face (modelo base) |
| microsoft/Sico-GUI-4B | 4B | no disponible | no disponible | MIT (según familia Sico-GUI) | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | no disponible | no disponible | MIT (según familia Sico-GUI) | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | no disponible | MIT (según familia Sico-GUI) | Hugging Face |

No se dispone de resultados de benchmarks de tareas para establecer la comparativa de rendimiento entre los cuatro tamaños.

## Limitaciones y advertencias

- El alcance está acotado a Android: el modelo está entrenado para interpretar capturas de pantalla de Android y emitir acciones de ese dominio.
- Riesgo de alucinación en la identificación de elementos de la interfaz; conviene validar cada acción antes de ejecutarla en producción.
- El servicio requiere un runtime con soporte NVFP4 (vLLM reciente y GPU Blackwell para rendimiento nativo); no se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Cualquier cuantización a 4 bits introduce pérdida: 92,26 % de coincidencia top-1 y KL media de 0,03392 frente a BF16; la variante con activaciones también en 4 bits degrada más (perplejidad 13,3 y 16,2 en DGX Spark).
- Los archivos del 23 de diciembre de 2026 reemplazaron los shards previos y comparten escala en las capas que vLLM fusiona; descargas anteriores deben renovarse.
- No se detalla la composición del dataset de entrenamiento ni los sesgos conocidos; el idioma soportado no está declarado.
- Licencia MIT, que permite uso comercial sin restricciones particulares de atribución más allá del aviso de copyright, igual que el modelo base.
- El recuento de parámetros del repositorio está sin verificar por la plataforma; las cifras de VRAM proceden de la model card del autor, no de mediciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Guía de despliegue en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-9b-nvfp4/
- Repositorio de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Paper de posición del proyecto Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4/blob/main/accuracy-by-size.csv
