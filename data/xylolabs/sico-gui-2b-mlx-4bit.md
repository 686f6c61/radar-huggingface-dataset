# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal microsoft/Sico-GUI-2B, desarrollada por Xylolabs. El modelo original es un agente GUI para Android creado por Microsoft Sico que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada reduce el peso del repositorio a 1,9 GB manteniendo un 88,77 % de acuerdo top-1 con la referencia BF16 en WikiText-2.

El modelo base se construye sobre Qwen3.5-2B mediante un proceso de co-evolucion datos-modelo a lo largo de siete rondas de entrenamiento, y esta disenado especificamente para la automatizacion de interfaces Android. La cuantizacion de Xylolabs emplea un esquema de 4 bits con encoder de vision en BF16 y refit OBS con Gauss-Seidel en dos pasadas, orientado a ejecucion en Apple Silicon mediante la libreria MLX.

Esta ficha es relevante para desarrolladores que quieran desplegar un agente GUI ligero en hardware Apple sin renunciar a la mayor parte de la precision del modelo original, con licencia MIT y un contexto declarado de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 4 bits (esta version); el autor publica tambien variantes 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM decoder-only multimodal que combina un encoder de vision con un backbone de lenguaje Qwen3.5-2B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y diciembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,2 dias en total, repartidos en siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y producen nuevas tareas y datos de entrenamiento.

La cuantizacion de Xylolabs aplica un esquema de 4 bits con encoder de vision en BF16 y un refit OBS con Gauss-Seidel en dos pasadas, calibrado contra la referencia BF16 completa en GPU. Segun la model card del cuantizador, la variante de 4 bits alcanza una divergencia KL de 0,044413 en WikiText-2 y 0,064657 en el conjunto de chat, con un 88,77 % y 89,16 % de acuerdo top-1 respectivamente. No se detalla en la informacion disponible si hubo RLHF o DPO especificos, ni la composicion exacta del dataset mas alla de las trayectorias generadas por el bucle de co-evolucion.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Comprension de imagenes (capturas de interfaz Android) combinada con instrucciones en lenguaje natural.
- Emision de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, en formato JSON etiquetado en XML.
- Razonamiento multi-paso con resumen de pasos previos para mantener el estado de la tarea.
- Soporte de tool calling mediante el bloque de llamada a herramienta con accion JSON.
- Capacidad de agente autonomo para completar tareas de extremo a extremo en Android.
- Contexto largo de hasta 262.144 tokens, adecuado para historiales extensos de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y la instruccion del usuario y emite la accion correspondiente, lo que permite construir agentes que operan aplicaciones reales sin integracion a medida.
- Testing automatizado de aplicaciones moviles: se puede usar para recorrer flujos de UI y verificar que las pantallas responden como se espera, aprovechando su entrenamiento sobre el State Machine Graph de cada app.
- Asistentes de accesibilidad: un agente que traduce instrucciones en lenguaje natural en acciones concretas sobre la interfaz puede ayudar a usuarios con dificultades motoras o visuales.
- RPA movil en entornos empresariales: ejecucion de procesos repetitivos (rellenar formularios, navegar menus, extraer datos) sobre dispositivos Android con un modelo de solo 2,2 B de parametros.
- Despliegue en hardware Apple: gracias a la cuantizacion MLX de 4 bits (1,9 GB), el modelo se puede ejecutar en portatiles y equipos de sobremesa con Apple Silicon para prototipado local de agentes GUI.
- Investigacion en agentes GUI: al ser un modelo pequeno con licencia MIT y pesos abiertos, sirve como base para experimentar con tecnicas de co-evolucion datos-modelo y evaluacion en AndroidWorld.
- Generacion de trayectorias sinteticas: el modelo puede producir pasos intermedios etiquetados que alimenten pipelines de datos para entrenar agentes de mayor tamano.

## Benchmarks y rendimiento

Resultados de la model card del modelo base en AndroidWorld (116 tareas), tasa de exito en porcentaje:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de fidelidad de la cuantizacion MLX respecto a la referencia BF16 en GPU:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| 4 bits | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| 6 bits | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| 8 bits | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

No se han publicado en la informacion disponible resultados de benchmarks especificos de la variante MLX-4bit sobre AndroidWorld.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB de pesos en 4 bits; con overhead de runtime MLX se recomienda reservar al menos 3-4 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y superiores). Para la version BF16 original se requieren GPU con memoria suficiente para un modelo de 2 B (por ejemplo, NVIDIA H20, A100 o RTX 4090).
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en el ecosistema NVIDIA, la version BF16 cabe en RTX 3060 de 12 GB o superiores.
- Opciones de despliegue: MLX (libreria nativa para esta variante); para el modelo base, vLLM 0.24.0 con Transformers 5.12.1 segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld TSR | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-2B-MLX-4bit | 2,2 B (4 bits) | 262.144 | no disponible (41,1 % en BF16) | MIT | MLX, safetensors |
| Sico-GUI-0.8B | 0,8 B | no disponible | 29,0 % | MIT | Hugging Face |
| Sico-GUI-4B | 4 B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-9B | 9 B | no disponible | 61,5 % | MIT | Hugging Face |

Dentro de la propia familia Sico-GUI, la variante de 2 B ofrece el mayor salto relativo sobre su base Qwen3.5 (+29,0 puntos), lo que la situa como un punto de equilibrio entre coste y rendimiento. No se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada para una comparacion cruzada.

## Limitaciones y advertencias

- El modelo esta especializado en GUI Android; su rendimiento fuera de ese dominio (texto general, codigo, matematicas) no esta documentado y probablemente sea inferior al de Qwen3.5-2B sin ajustar.
- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: 88,77 % de acuerdo top-1 en WikiText-2 frente a la referencia BF16, con divergencia KL de 0,044. Para tareas sensibles a la precision conviene evaluar las variantes de 6 u 8 bits.
- Riesgo de alucinacion en la generacion de acciones: un paso incorrecto puede dejar la aplicacion en un estado no deseado, por lo que se recomienda validacion y limites de seguridad en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingue.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; conviene revisar los terminos del modelo base microsoft/Sico-GUI-2B y de Qwen3.5-2B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion comunitaria.
- La model card indica que se necesita una version de runtime que soporte microsoft/Sico-GUI-2B; la compatibilidad con versiones antiguas de MLX no esta garantizada.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3.5-2B
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Codigo del harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre agentic evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
