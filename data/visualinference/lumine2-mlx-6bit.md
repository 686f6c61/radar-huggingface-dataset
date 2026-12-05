# VisualInference/Lumine2-MLX-6bit

## Resumen

Lumine2-MLX-6bit es una cuantizacion de 6 bits del modelo Lumine2, un agente generalista para videojuegos desarrollado por LumineResearch. Lumine2 es un fine-tune de Qwen3.5-9B (9.700 millones de parametros, licencia Apache 2.0) que observa la pantalla del juego y emite acciones de teclado y raton, con la capacidad de razonar antes de actuar cuando la situacion lo requiere. Esta version, publicada por VisualInference, esta empaquetada en formato MLX para su ejecucion en Apple Silicon a traves de la libreria mlx-vlm.

La relevancia de esta build radica en que reduce el peso de los pesos de 17,98 GiB (bf16) a 7,63 GiB, lo que permite ejecutar el modelo en Macs con 16 GB de memoria unificada o superior. Segun las mediciones del autor, la cuantizacion introduce una perdida de calidad de +0,047 nats por token (+4,8% de perplejidad) respecto al original, manteniendo intacta la capacidad de generar acciones identicas al modelo completo en las pruebas realizadas.

El modelo combina un encoder de vision (mantenido en bf16) con un language model de 9.400 millones de parametros cuantizado a 6 bits (afin, tamano de grupo 64). Incluye tokens especiales para delimitar acciones y pensamientos, y esta disenado especificamente para el bucle de percepcion-accion de agentes que juegan videojuegos en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B fine-tuneado), vision encoder en bf16 + language model cuantizado |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta al menos 16k tokens segun pruebas de memoria) |
| Tipos de cuantizacion | 6 bits afine, group size 64 (language model, embeddings y output head); vision encoder en bf16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Lumine2 se basa en Qwen3.5-9B, un transformer decoder-only de 9.700 millones de parametros, fine-tuneado por LumineResearch para la tarea de agente de videojuegos. El modelo procesa capturas de pantalla junto con prompts de sistema especificos del juego y del modo de operacion, y genera secuencias de acciones delimitadas por tokens especiales. La arquitectura incluye un encoder de vision que procesa los frames (redimensionados a 800x448, como hace el cliente upstream) y un language model que produce las acciones.

El entrenamiento se realizo sobre datos de interaccion con videojuegos, aunque la model card no detalla el numero de tokens ni la composicion exacta del dataset. El modelo soporta dos modos de operacion: instant (actua directamente) y reasoning (piensa antes de actuar, usando etiquetas think). La primera token generada decide el modo: si es `<|thought_start|>` el modelo razona primero; si es `<|action_start|>` actua de inmediato. Esta build cuantizada mantiene los tokens especiales, el tokenizer y el chat template originales byte a byte. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de acciones de teclado y raton a partir de capturas de pantalla de videojuegos, con formato delimitado por tokens especiales (`<|action_start|>`, `<|action_sep|>`, `<|action_end|>`).
- Modo de razonamiento previo a la accion (thinking mode) mediante etiquetas think, activable segun el prompt de modo.
- Procesamiento multimodal image-text-to-text: acepta imagenes (frames del juego) y texto (prompts de sistema e instrucciones).
- Soporte de multiples juegos mediante prompts de sistema especificos (el ejemplo de la model card usa Cyberpunk 2077).
- Capacidades multilingues limitadas a ingles y chino; el modelo tiende a pensar en chino incluso con prompts en ingles.
- No es un modelo conversacional: responde a preguntas simples pero incluye tokens de accion espurios en las respuestas.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Agente autonomo para videojuegos: el modelo puede jugar titulos compatibles en tiempo real, procesando frames de la pantalla y emitiendo acciones de teclado y raton. Es adecuado porque esta especificamente entrenado para el bucle percepcion-accion y mantiene el contexto de la partida mediante el historial de frames (SASH en el cliente upstream).
- Automatizacion de pruebas de jugabilidad: un equipo de QA puede usar el modelo para generar sesiones de juego automatizadas y detectar bugs o comportamientos anomalos en builds de desarrollo, aprovechando su capacidad de actuar de forma consistente en entornos de juego.
- Investigacion en agentes visuales: sirve como modelo de referencia para experimentar con politicas de accion basadas en vision, modos de razonamiento (instant vs reasoning) y cuantizacion en Apple Silicon, con la ventaja de que la build de 6 bits reduce los requisitos de memoria a 16 GB.
- Prototipado en Mac: desarrolladores que trabajan en macOS pueden desplegar el agente localmente sin GPU dedicada, usando mlx-vlm y las instrucciones de la model card, lo que facilita iterar sobre prompts de juego y modos de operacion.
- Evaluacion de cuantizacion: este repositorio documenta el impacto de la cuantizacion a 6 bits frente a bf16 (perdida de +0,047 nats, mismas acciones en 6/6 pasos), lo que lo convierte en un caso de estudio para investigadores que analizan el efecto de la cuantizacion en agentes.
- Generacion de datos sinteticos de gameplay: el modelo puede generar trayectorias de acciones etiquetadas a partir de frames, utiles para aumentar datasets de entrenamiento de otros agentes o para analisis de comportamiento.
- Demostraciones educativas: permite mostrar en un portatil Apple Silicon como un modelo multimodal de 9.400 millones de parametros puede controlar un juego, con un consumo de memoria de 9,84 GiB en inferencia de 256 tokens.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados por el autor se centran en la comparacion entre la build de 6 bits y el original bf16, medidos en un MacBook Pro M5 Max (36 GB) con decodificacion greedy y mlx-vlm 0.8.2.

| Metrica | Original bf16 | 6bit (esta build) |
|---|---|---|
| Pesos | 17,98 GiB | 7,63 GiB |
| Bits por peso | 16 | 6,5 |
| Perdida held-out vs original | referencia (3,408 nats/token) | +0,047 ± 0,008 nats (+4,8% perplejidad) |
| Acciones de agente = original | 6/6 | 6/6 |
| Pensamientos (thoughts) | 1/6 | 1/6 |
| Velocidad de decodificacion | 23,9 tok/s | 55,5 tok/s |
| Memoria pico | 20,59 GiB | 9,84 GiB |

Para prompts largos con esta build: 10,0 GiB de pico con un prompt de 4k tokens y 10,5 GiB con 16k; prefill de aproximadamente 2.700 tokens/s; decodificacion de 57 y 55 tokens/s respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,84 GiB de memoria pico para una respuesta de 256 tokens; 10,0 GiB con prompt de 4k tokens; 10,5 GiB con prompt de 16k tokens.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). Probado en MacBook Pro M5 Max (36 GB). Funciona en Macs con 16 GB de memoria unificada o superior.
- No es compatible con GPUs NVIDIA (el formato es MLX, no GGUF ni safetensors estandar para CUDA).
- Opciones de despliegue: mlx-vlm >= 0.8.2 (libreria oficial para MLX), tanto por linea de comandos (`mlx_vlm.generate`) como en Python (`mlx_vlm.load` y `generate`).
- Latencia y throughput: decodificacion de 55,5 tok/s y prefill de aproximadamente 2.700 tok/s en M5 Max. La decodificacion especulativa con el cabezal MTP incluido en el checkpoint original no se incluye porque ralentizaba la generacion (18,2 s frente a 14,3 s para 256 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-MLX-6bit (esta build) | 9,4 B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (VisualInference) |
| Lumine2 original (bf16) | 9,7 B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face (LumineResearch) |
| Lumine2-8bit (mlx-community) | 9,7 B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (mlx-community) |
| Lumine2-bf16 (mlx-community) | 9,7 B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (mlx-community) |

No se dispone de informacion sobre otros agentes de videojuegos multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida de calidad medible (+4,8% de perplejidad), aunque las pruebas de accion muestran resultados identicos al original en 6/6 pasos.
- No se recomienda cuantizar por debajo de 6 bits: el autor documento que 12 recetas de 4 bits hacian que el agente eligiera no hacer nada (margen de -1,0 a -6,8), incluso cuando la perdida held-out era similar a la original.
- El modelo tiende a pensar en chino incluso con prompts en ingles; para pensamientos en ingles existe Lumine2-EN.
- No es un modelo conversacional: las respuestas a preguntas simples incluyen tokens `<|action_sep|>` espurios, comportamiento presente tambien en el original bf16.
- Para jugar en vivo se necesita el cliente upstream (captura de pantalla, historial de frames SASH y entrada); esta build es solo el modelo.
- El modelo solo soporta ingles y chino; no hay soporte documentado para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para agentes de videojuegos y su uso fuera de ese dominio no esta validado.
- No se han medido aun el rendimiento en contextos largos con el agente completo ni otros escenarios de juego fuera de las pruebas documentadas.
- Riesgo de alucinacion en acciones: el modelo puede generar secuencias de acciones no validas si el prompt de sistema o el frame no son representativos del juego.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/VisualInference/Lumine2-MLX-6bit
- Modelo base Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Lumine2-EN: https://huggingface.co/LumineResearch/Lumine2-EN
- Lumine2-8bit (mlx-community): https://huggingface.co/mlx-community/Lumine2-8bit
- Lumine2-bf16 (mlx-community): https://huggingface.co/mlx-community/Lumine2-bf16
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio Lumine2 (cliente y prompts): https://github.com/LumineResearch/Lumine2
- Prompts de juego y modos: https://github.com/LumineResearch/Lumine2/tree/main/client/prompts
- Paper (arXiv:2612.02332): https://arxiv.org/abs/2612.02332
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
