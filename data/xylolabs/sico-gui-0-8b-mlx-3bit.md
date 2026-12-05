# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es una cuantizacion de 3 bits del modelo multimodal Sico-GUI-0.8B de Microsoft Research, convertida al formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un agente de interfaz grafica (GUI) para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version cuantizada reduce el peso del repositorio a 0,66 GB, lo que la hace viable en equipos con memoria unificada limitada.

El modelo base deriva de Qwen3.5-0.8B y fue afinado durante siete rondas de un proceso de co-evolucion datos-modelo, en el que las trayectorias de interaccion del agente alimentan la siguiente iteracion de entrenamiento. Con 852.985.920 parametros y una ventana de contexto de 262.144 tokens, el modelo esta disenado especificamente para razonamiento multi-paso sobre interfaces moviles, no como un LLM de proposito general.

La relevancia de esta ficha concreta radica en la cuantizacion: Xylolabs aplica un esquema de 3 bits con encoder de vision en BF16 y un refit OBS con Gauss-Seidel en dos pasadas, midiendo la degradacion frente a la referencia BF16 en GPU completa. Es una de las pocas alternativas para ejecutar un agente GUI multimodal en un Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 3 bits; encoder de vision en BF16 |
| Libreria | mlx |
| Tamano del repositorio | 0,7 GB (archivo 3bit: 0,66 GB) |
| Modelo base | microsoft/Sico-GUI-0.8B (revision 38c4a817a311) |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 4 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un encoder de vision (mantenido en BF16 en esta cuantizacion) con un decoder de lenguaje derivado de Qwen3.5-0.8B. La entrada consiste en la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos; la salida es un bloque de razonamiento y resumen del paso seguido de un bloque de tool-call con una accion JSON etiquetada en XML.

El entrenamiento del modelo original se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando tareas de correccion y cobertura y datos de capacidad sintetizados para la siguiente iteracion. La cuantizacion de Xylolabs aplica un esquema de 3 bits con refit OBS y Gauss-Seidel en dos pasadas, midiendo la divergencia KL frente a la referencia BF16 ejecutada en GPU completa (control de auto-KL de 0,000000).

## Capacidades

- Razonamiento visual sobre capturas de pantalla de Android: interpreta la UI y decide la siguiente accion.
- Emision de acciones estructuradas en JSON etiquetado en XML: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos para mantener el estado de la tarea.
- Tool calling / function calling mediante el bloque de accion estructurado.
- Comportamiento de agente autonomo end-to-end sobre tareas de AndroidWorld.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el agente observa la pantalla y ejecuta secuencias de taps y scrolls para completar flujos como reservar un vuelo o enviar un mensaje, gracias a su bucle de razonamiento multi-paso.
- Testing de aplicaciones moviles: se puede usar para recorrer la UI de forma autonoma y detectar fallos de navegacion, ya que emite acciones estructuradas verificables.
- Prototipado en Mac sin GPU dedicada: al estar en formato MLX 3 bits (0,66 GB), permite experimentar con un agente GUI multimodal en Apple Silicon con memoria unificada.
- Investigacion en co-evolucion datos-modelo: sirve como checkpoint ligero para reproducir o extender el bucle SMG del proyecto Sico sin infraestructura de GPU.
- Asistencia a usuarios con movilidad reducida: el modelo puede ejecutar acciones en su nombre a partir de instrucciones en lenguaje natural y la captura de pantalla actual.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados por el autor permiten medir el impacto de 3 bits frente a 4, 6 y 8 bits en una tarea de agente real.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de cuantizacion frente a la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| 4bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| 6bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| 8bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

## Requisitos de hardware

- VRAM estimada: 0,66 GB de pesos en 3 bits; con overhead de activaciones y encoder de vision en BF16, se recomienda al menos 2-3 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; tambien en GPU NVIDIA de gama baja mediante conversion a otro formato.
- Opciones de despliegue: runtime MLX (libreria `mlx`); el modelo base se evaluo con vLLM 0.24.0 en BF16, pero esta version cuantizada esta pensada para MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-0.8B-MLX-3bit | 0,8B | 262.144 | 29,0% (modelo base) | MIT | Hugging Face (MLX) |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad frente a BF16: KL de 0,179535 en WikiText-2 y top-1 del 78,05%, frente al 97,57% del 8 bits.
- El modelo esta especializado en GUI de Android; no es un LLM de proposito general y su rendimiento en texto libre sera limitado.
- Riesgo de alucinacion en la identificacion de elementos de la UI y en la generacion de acciones JSON mal formadas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- El formato MLX limita el despliegue a hardware Apple; para GPU NVIDIA habria que reconvertir los pesos.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base microsoft/Sico-GUI-0.8B antes de uso comercial.
- Sin datos de latencia ni throughput publicados para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
