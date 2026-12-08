# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen

Sico-GUI-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Sico-GUI-4B, desarrollado originalmente por Microsoft Research dentro del proyecto Sico. El modelo base es un agente de interfaz grafica (GUI agent) especializado en Android: observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version concreta la publica Xylolabs y esta pensada para ejecucion en hardware Apple Silicon mediante la libreria MLX.

El modelo base parte de Qwen3.5-4B y se afina a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteracion. Con 4.539.265.536 parametros y una ventana de contexto de 262.144 tokens, esta orientado a tareas de automatizacion movil que requieren razonamiento multi-paso sobre capturas de pantalla.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada (5,14 GB) que mantiene una fidelidad muy alta respecto al modelo BF16 de referencia, con una divergencia KL de 0,001266 en WikiText-2 y un 98,14% de acuerdo top-1, lo que la hace viable para despliegue local en equipos Apple sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), vision encoder en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que acepta como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El codificador de vision se mantiene en BF16 en esta cuantizacion, mientras que el resto del modelo se cuantiza a 8 bits mediante una tecnica de optimizacion OBS (Optimal Brain Surgeon) de dos pasadas con refit Gauss-Seidel.

El entrenamiento del modelo base se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. Cada ronda combina la exploracion de trayectorias por parte de un modelo mas fuerte, la actualizacion del State Machine Graph (SMG) de cada aplicacion y la sintesis de tareas de correccion y cobertura para la siguiente iteracion. No se especifica en la informacion disponible el volumen total de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre capturas de pantalla.
- Comprension de imagenes (image-text-to-text) para interpretar la interfaz de Android.
- Emision de acciones estructuradas de GUI: tap, type, scroll, navigate y answer.
- Soporte de tool calling / function calling mediante bloques JSON etiquetados en XML.
- Comportamiento de agente: razonamiento encadenado con resumen de pasos previos.
- Capacidad conversacional multi-turno.
- Ventana de contexto muy amplia (262.144 tokens) para mantener historial de interacciones.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario de extremo a extremo sobre capturas de pantalla, sustituyendo scripts fragiles por un agente que interpreta la interfaz y emite acciones, aprovechando su contexto de 262.144 tokens para mantener el estado de pruebas largas.
- Asistentes de accesibilidad movil: interpretaria la pantalla y ejecutaria acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a taps y desplazamientos concretos.
- RPA (automatizacion robotica de procesos) en dispositivos moviles: completaria tareas repetitivas como rellenar formularios, navegar menus o responder mensajes, con la ventaja de adaptarse a cambios de interfaz sin reprogramacion.
- Agente de soporte remoto: guiaria al usuario paso a paso emitiendo acciones sugeridas y respuestas (answer) basadas en lo que muestra la pantalla, con razonamiento explicito en cada paso.
- Extraccion de datos de aplicaciones: navegaria por pantallas para recopilar informacion estructurada y responder consultas, usando el bloque de llamada a herramienta para devolver resultados en JSON.
- Despliegue local en Mac con Apple Silicon: al estar cuantizado en MLX a 8 bits (5,14 GB), permite ejecutar el agente en un portatil Apple sin GPU dedicada, util para desarrollo y pruebas de integracion de agentes GUI.
- Investigacion en co-evolucion datos-modelo: sirve como referencia cuantizada fiel (98,14% top-1) para reproducir experimentos del proyecto Sico en entornos sin GPU NVIDIA.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion respecto al modelo BF16 de referencia (control self-KL 0,000000), segun la model card:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni tasa de exito en AndroidWorld) para esta version cuantizada; la model card menciona evaluacion en AndroidWorld (116 tareas) para el modelo base pero el texto aparece truncado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,14 GB de pesos en 8 bits; el codificador de vision en BF16 anade algo mas de memoria. Para inferencia comoda se recomienda disponer de 8-10 GB de memoria unificada o VRAM.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y superiores) con al menos 8 GB de memoria unificada; no esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada. No es compatible con CUDA de forma nativa.
- Opciones de despliegue: runtime MLX (libreria mlx); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sico-GUI-4B-MLX-8bit (esta ficha) | 4B | 262.144 | MLX safetensors 8-bit | MIT | Hugging Face |
| Sico-GUI-4B (Microsoft, BF16) | 4B | 262.144 | safetensors | MIT | Hugging Face |
| Sico-GUI-9B (Microsoft) | 9B | no disponible | safetensors | MIT | Hugging Face |
| Sico-GUI-2B (Microsoft) | 2B | no disponible | safetensors | MIT | Hugging Face |

Las alternativas de la misma familia permiten elegir entre mayor capacidad (9B) o menor huella (2B y 0.8B). No se dispone de datos de rendimiento de tarea comparativos entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una divergencia pequena pero no nula respecto al BF16 (KL de 0,001266 en WikiText-2), por lo que en tareas criticas conviene validar contra el modelo original.
- Formato MLX: solo ejecutable en hardware Apple; no es portable a CUDA ni a otras pilas de inferencia sin reconversion.
- Especifico de Android: el modelo esta entrenado para interfaces de Android; su comportamiento en iOS, escritorio u otras plataformas no esta garantizado.
- Riesgo de alucinacion: como agente que emite acciones, puede generar taps o tipos incorrectos sobre la interfaz; requiere supervision o sandbox en produccion.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue mas alla de lo que indique el modelo base.
- Datos de entrenamiento incompletos: no se especifica el volumen de tokens ni la composicion del dataset, lo que limita la evaluacion de sesgos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de Microsoft Sico-GUI-4B por si anaden restricciones adicionales.
- Contexto de 262.144 tokens: el uso de ventanas muy largas incrementa el consumo de memoria y puede degradar la latencia en equipos con poca RAM unificada.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Version 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Version 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Version 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
