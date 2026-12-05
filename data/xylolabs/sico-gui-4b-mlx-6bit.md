# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen

Sico-GUI-4B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs. El modelo original, desarrollado por Microsoft Research dentro del proyecto Sico, es un agente de interfaz grafica (GUI agent) especializado en Android: observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Se trata de un modelo decoder-only multimodal de 4B parametros, afinado a partir de Qwen3.5-4B, con una longitud de contexto de 262.144 tokens.

La relevancia del modelo reside en su enfoque de entrenamiento: el proyecto Sico propone un bucle cerrado de "co-evolucion datos-modelo", en el que las interacciones del agente alimentan la siguiente ronda de datos de entrenamiento y estos refinan el modelo. El resultado son siete rondas de afinado sobre un grafo de maquina de estados (SMG) por aplicacion, que elevan la tasa de exito en AndroidWorld del 37,4% del modelo base al 54,3% en el checkpoint final.

Esta version concreta, publicada por Xylolabs, aplica una cuantizacion de 6 bits con codificador de vision en BF16 y una refabricacion de pesos mediante OBS y Gauss-Seidel en dos pasadas, manteniendo una divergencia KL muy baja respecto a la referencia BF16 en GPU. Esta pensada para ejecutarse en entornos Apple Silicon a traves de MLX, lo que facilita el despliegue local del agente sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, cuantizado a 6 bits) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-4B y se entreno entre octubre y noviembre de 2026 en 8 NVIDIA H20 durante 3,4 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas potente explora trayectorias que enriquecen el grafo de maquina de estados de cada aplicacion, generando tareas de correccion y cobertura y datos de capacidad sintetizados para la siguiente ronda.

Esta version de Xylolabs es una cuantizacion MLX de 6 bits con codificador de vision en BF16 y una refabricacion de pesos en dos pasadas basada en OBS y Gauss-Seidel. Segun las metricas del autor, medida frente a la referencia BF16 en GPU completa con un control de auto-KL de 0,000000, la cuantizacion a 6 bits alcanza una KL de 0,004768 en WikiText-2 con un top-1 del 96,45%, una KL de chat de 0,005332 y una KL en held-out de 0,004465 con top-1 del 96,33%. El tamano del archivo es de 4,08 GB, frente a los 2,93 GB de la version de 3 bits, los 3,25 GB de la de 4 bits y los 5,14 GB de la de 8 bits.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, en un bloque JSON etiquetado en XML.
- Razonamiento multi-paso con resumen de pasos previos, orientado a completar tareas de extremo a extremo en aplicaciones moviles.
- Soporte de tool calling / function calling mediante el bloque de accion estructurado.
- Capacidad de agente autonomo con planificacion y ejecucion secuencial de acciones.
- Entrada combinada de imagen (screenshot) y texto (tarea y resumenes).
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario definidos en texto (por ejemplo, "abre ajustes y activa el modo avion") emitiendo las acciones correspondientes sobre la interfaz, lo que permite generar pruebas de regresion end-to-end sin scripting manual.
- Asistentes de accesibilidad movil: un usuario con dificultades motoras puede describir una tarea en lenguaje natural y el agente la ejecuta sobre la pantalla, aprovechando su capacidad de interpretar capturas y actuar de forma estructurada.
- Automatizacion de tareas repetitivas en el telefono: rellenar formularios, navegar menus o configurar ajustes en lote, usando el contexto largo para mantener el estado de la tarea entre pasos.
- Agente de soporte remoto: integrado en una herramienta de gestion de dispositivos, el modelo puede reproducir y verificar pasos de resolucion de incidencias sobre la interfaz del usuario.
- Investigacion en agentes GUI: el checkpoint permite reproducir y extender los experimentos de co-evolucion datos-modelo del proyecto Sico en entornos Apple Silicon, sin necesidad de GPUs dedicadas.
- Prototipado de automatizacion en local: gracias a la cuantizacion de 6 bits y al formato MLX, desarrolladores en Mac pueden desplegar el agente para validar flujos antes de pasar a produccion en GPU.

## Benchmarks y rendimiento

Resultados de la model card del modelo base (tasa de exito en AndroidWorld, 116 tareas, media de tres ejecuciones):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de fidelidad de la cuantizacion de esta version (frente a referencia BF16 en GPU, control de auto-KL 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| 4 bits | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| 6 bits | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| 8 bits | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo cuantizado a 6 bits ocupa 4,08 GB; el repositorio completo es de 4,1 GB. En MLX, la memoria unificada del equipo debe acomodar el modelo y el contexto.
- El modelo base en BF16 requiere una GPU con memoria suficiente para un modelo de 4B en precision completa (segun la model card, Python 3.10+ y GPU con memoria para 4B en bf16).
- GPU recomendadas para el modelo base: NVIDIA H20 (usadas en entrenamiento) y, segun la model card, despliegue con vLLM 0.24.0 y Transformers 5.12.1. GPU como A100 o H100 son adecuadas por memoria.
- En consumer GPU: no disponible en la informacion proporcionada; esta version esta pensada para MLX en Apple Silicon.
- Opciones de despliegue: MLX para esta version cuantizada; vLLM 0.24.0 para el modelo base en GPU.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-4B (esta version, 6 bits MLX) | 4B | 262.144 | 54,3% | MIT | Hugging Face (Xylolabs) |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face (Microsoft) |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | Hugging Face (Microsoft) |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0% | MIT | Hugging Face (Microsoft) |

## Limitaciones y advertencias

- Especializado exclusivamente en Android: no es un modelo de proposito general y su rendimiento fuera del dominio GUI movil no esta documentado.
- Riesgo de alucinacion en la generacion de acciones: una accion JSON mal formada o dirigida a un elemento incorrecto puede provocar fallos en la tarea; conviene validar la estructura de la accion antes de ejecutarla.
- La cuantizacion a 6 bits introduce una divergencia medible respecto a BF16 (KL de 0,004768 en WikiText-2); para maxima fidelidad, el autor ofrece la version de 8 bits.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano u otros idiomas distintos del ingles sin evaluacion previa.
- Dependencia del runtime: requiere una version de MLX que soporte microsoft/Sico-GUI-4B; la model card no especifica la version minima.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los avisos del modelo base y de Qwen3.5-4B.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de validacion independiente de esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
