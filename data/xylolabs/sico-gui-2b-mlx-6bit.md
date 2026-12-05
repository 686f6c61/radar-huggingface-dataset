# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo multimodal microsoft/Sico-GUI-2B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version, publicada por Xylolabs el 5 de diciembre de 2026, convierte los pesos a MLX con un encoder de vision en BF16 y una refactorizacion de cuantizacion en dos pasadas (full-H OBS y Gauss-Seidel), pensada para ejecucion en hardware Apple Silicon.

El modelo base se fine-tunea a partir de Qwen3.5-2B y se entrena mediante un bucle de coevolucion datos-modelo a lo largo de siete rondas, en el que las trayectorias de interaccion alimentan un grafo de maquina de estados (SMG) por aplicacion que genera nuevas tareas y datos de correccion. Con 2.213.241.664 parametros y una ventana de contexto de 262.144 tokens, esta pensado para razonamiento multi-paso sobre capturas de pantalla.

La relevancia de esta ficha concreta reside en que ofrece una version cuantizada de 2,19 GB que mantiene una fidelidad alta respecto al modelo BF16 de referencia (KL de 0,005921 en WikiText-2 y 95,31% de top-1), lo que la hace viable en equipos con memoria unificada moderada. La licencia MIT facilita su uso comercial, aunque la ausencia de datos de benchmarks propios en esta variante cuantizada obliga a remitirse al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (existen variantes 3, 4 y 8 bits del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizacion 6-bit con encoder de vision en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y genera como salida un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se fine-tunea a partir de Qwen3.5-2B mediante siete rondas de coevolucion datos-modelo: en cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, generando tareas de correccion y cobertura y datos de capacidad sintetica para la siguiente ronda. El entrenamiento se realizo entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 dias en total repartidos entre las siete rondas.

La innovacion principal es el bucle cerrado de coevolucion datos-modelo, que convierte la experiencia de interaccion del agente en datos de entrenamiento propios y auto-mejorables. Esta variante MLX-6bit aplica una cuantizacion en dos pasadas (full-H OBS y Gauss-Seidel) sobre los pesos, manteniendo el encoder de vision en BF16 para preservar la calidad de la representacion visual. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento explicito antes de cada accion.
- Procesamiento multimodal de capturas de pantalla combinadas con instrucciones de texto.
- Soporte de tool calling mediante bloques de llamada a herramienta en la salida.
- Capacidad de agente autonomo de extremo a extremo para completar tareas en aplicaciones Android.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario de extremo a extremo sobre capturas de pantalla reales, sustituyendo guiones de prueba fragiles por un agente que interpreta la interfaz y emite acciones, aprovechando su contexto de 262.144 tokens para mantener el historial de la sesion de prueba.
- Asistencia de accesibilidad en movil: un usuario con dificultades motoras puede dictar una tarea en lenguaje natural y el modelo la traduce en una secuencia de taps y escritura sobre la pantalla, con razonamiento visible antes de cada accion.
- Automatizacion de tareas repetitivas en el telefono: configuracion de ajustes, gestion de notificaciones o envio de mensajes encadenados, donde el agente planifica varios pasos y se corrige a partir de resumenes de pasos previos.
- RPA movil en entornos empresariales: integracion en pipelines de automatizacion de procesos que requieren interactuar con aplicaciones Android nativas, usando la salida JSON estructurada como interfaz estable para el orquestador.
- Investigacion en agentes GUI: banco de pruebas para estudiar coevolucion datos-modelo y estrategias de razonamiento multi-paso sobre AndroidWorld, dado que el modelo base reporta 41,1% de exito en esa suite.
- Despliegue local en Apple Silicon: al ser una cuantizacion MLX de 2,19 GB, permite ejecutar el agente en un Mac con memoria unificada para prototipado y demos sin depender de GPU dedicada.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden reutilizarse como datos de entrenamiento para refinar el propio modelo o modelos mayores de la familia Sico-GUI.

## Benchmarks y rendimiento

La model card de esta variante cuantizada reporta metricas de fidelidad frente a la referencia BF16 en GPU completa (control self-KL de 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 1,75 GB | 0,135475 | 81,45% | 0,194375 | 0,135396 | 81,19% |
| 4 bits | 1,88 GB | 0,044413 | 88,77% | 0,064657 | 0,045332 | 89,16% |
| 6 bits | 2,19 GB | 0,005921 | 95,31% | 0,006376 | 0,006089 | 95,29% |
| 8 bits | 2,66 GB | 0,001369 | 97,77% | 0,001343 | 0,001313 | 97,94% |

Para el modelo base, la model card de microsoft/Sico-GUI-2B reporta la tasa de exito en AndroidWorld (116 tareas):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks de tareas (AndroidWorld u otros) para esta variante MLX-6bit concreta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,19 GB de pesos en 6 bits; en la practica se recomienda al menos 4-6 GB de memoria unificada o VRAM para margen de activaciones y contexto.
- El modelo base se evaluo con vLLM 0.24.0 y Transformers 5.12.1 sobre GPU con memoria suficiente para un modelo de 2B en BF16; esta variante MLX requiere un runtime MLX compatible con microsoft/Sico-GUI-2B.
- Cabe en GPU de consumo: RTX 4090, RTX 3090 o inferiores con al menos 6 GB de VRAM para la variante 6 bits; las variantes 3 y 4 bits reducen aun mas el requisito.
- En Apple Silicon, la cuantizacion MLX permite ejecucion en Mac con memoria unificada moderada, aprovechando el backend MLX.
- Opciones de despliegue: MLX (libreria nativa de esta variante), vLLM 0.24.0 para el modelo base en BF16, y potencialmente llama.cpp u Ollama si se generan conversiones GGUF (no incluidas en este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Sico-GUI-2B-MLX-6bit | 2B | 262.144 | No disponible (base: 41,1%) | MIT | MLX safetensors |
| Sico-GUI-2B (base) | 2B | 262.144 | 41,1% | MIT | safetensors |
| Sico-GUI-4B | 4B | No disponible | 54,3% | MIT | safetensors |
| Sico-GUI-0.8B | 0,8B | No disponible | 29,0% | MIT | safetensors |

Dentro de la misma familia, la variante 2B ofrece un equilibrio entre tamano y tasa de exito, superando a la 0.8B en 12,1 puntos y quedando 13,2 puntos por debajo de la 4B. No se dispone de datos de modelos de otras familias comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de esta variante son de fidelidad respecto al BF16 (KL y top-1), no de tareas reales; el rendimiento en AndroidWorld de la version cuantizada no se ha medido.
- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio (texto general, codigo, matematicas) no esta validado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones JSON, especialmente con interfaces no vistas durante el entrenamiento.
- La ventana de 262.144 tokens es amplia, pero el coste de atencion crece con el contexto y puede degradar la latencia en hardware limitado.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Licencia MIT permite uso comercial, pero se recomienda revisar los terminos del modelo base microsoft/Sico-GUI-2B y de Qwen3.5-2B por posibles condiciones adicionales.
- Al ser una cuantizacion de 6 bits, existe una perdida de calidad respecto al BF16 (top-1 de 95,31% frente a 100% de referencia), aceptable para prototipado pero a considerar en produccion critica.
- Requiere un runtime MLX compatible; no es directamente desplegable en vLLM ni en entornos CUDA sin conversion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Codigo del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- vLLM: https://github.com/vllm-project/vllm
