# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs. El modelo original, desarrollado por Microsoft Research dentro del proyecto Sico, es un agente de interfaz grafica (GUI agent) para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada permite ejecutarlo en hardware Apple Silicon mediante las librerias mlx-lm y mlx-vlm.

La relevancia de esta ficha concreta esta en la cuantizacion: reduce el peso del repositorio a 0,81 GB manteniendo una fidelidad alta respecto al modelo en BF16 (KL de 0,007760 en WikiText-2 y 94,52 % de acuerdo top-1), lo que lo hace viable en equipos de consumo con memoria unificada. El codificador de vision se mantiene en BF16, mientras que el resto de pesos se cuantizan con el metodo OBS.

El modelo base deriva de Qwen3.5-0.8B y fue afinado a lo largo de siete rondas de coevolucion datos-modelo, con una ventana de contexto de 262.144 tokens. Su licencia MIT facilita el uso comercial, aunque conviene revisar las limitaciones propias de un agente GUI de 0,8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), base Qwen3.5-0.8B |
| Parametros totales | 0,8B (modelo base); el recuento del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, metodo OBS); vision encoder en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que acepta como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo base Sico-GUI-0.8B se obtuvo por fine-tuning de Qwen3.5-0.8B durante siete rondas de coevolucion datos-modelo, entrenadas entre septiembre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 1,5 dias en total.

La innovacion central del proyecto Sico es el bucle cerrado de coevolucion: las trayectorias generadas por el modelo alimentan un State Machine Graph (SMG) por aplicacion, del que se derivan tareas de correccion y cobertura y datos sinteticos de capacidad para la siguiente ronda. Esta version de Xylolabs aplica cuantizacion de 6 bits con el algoritmo OBS sobre los pesos del LM, dejando el codificador de vision en BF16 para preservar la calidad de la percepcion visual.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON en bloques etiquetados en XML.
- Razonamiento por pasos con bloque de pensamiento y resumen de paso antes de cada accion.
- Ejecucion de tareas de extremo a extremo en aplicaciones Android.
- Soporte de tool calling mediante el formato de accion estructurada.
- Capacidad de agente multi-paso con memoria resumida de pasos anteriores.
- Contexto largo de 262.144 tokens, util para historiales de interaccion extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de interfaz emitiendo taps y scrolls sobre capturas reales, lo que permite generar pruebas de regresion sin scripts manuales.
- Asistente de accesibilidad en movil: traduce instrucciones en lenguaje natural en acciones concretas sobre la pantalla para usuarios con dificultades motoras, aprovechando el bloque de razonamiento para explicar cada paso.
- RPA movil ligera en local: al caber en 0,81 GB y ejecutarse con MLX en Apple Silicon, permite desplegar agentes de automatizacion en el propio dispositivo sin enviar capturas a la nube.
- Extraccion de datos de aplicaciones: el agente puede navegar hasta una pantalla concreta y responder con el contenido solicitado mediante la accion answer.
- Generacion de datos de entrenamiento para agentes GUI: las trayectorias producidas sirven para alimentar el bucle de coevolucion datos-modelo descrito en el paper de Sico.
- Prototipado rapido de agentes en investigación: su tamano reducido y su licencia MIT permiten iterar sobre politicas de interaccion y evaluar en AndroidWorld sin gran infraestructura.
- Automatizacion de tareas repetitivas en apps de productividad: rellenar formularios, navegar menus o cambiar ajustes mediante secuencias de type y tap.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente al modelo en BF16, medidos en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 0,187169 | 78,07 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |

La model card del modelo base menciona evaluacion de tasa de exito en AndroidWorld (116 tareas) con tres ejecuciones por checkpoint, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,81 GB; con overhead de ejecucion conviene disponer de al menos 2-4 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1 o superior) por el uso de MLX; los benchmarks de fidelidad se midieron en NVIDIA H200, pero la ejecucion objetivo es Apple.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada; no esta pensado para GPUs NVIDIA de consumo mediante MLX.
- Opciones de despliegue: mlx-lm y mlx-vlm (comando `mlx_lm.generate`); otras opciones como llama.cpp, vLLM, Ollama o TGI no estan confirmadas para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | MIT | safetensors MLX | Cuantizacion 6 bits, vision en BF16 |
| Sico-GUI-0.8B (original) | 0,8B | 262.144 | MIT | safetensors | Pesos BF16 de referencia |
| Sico-GUI-2B | 2B | no disponible | MIT | no disponible | Misma familia, mayor capacidad |
| Sico-GUI-4B | 4B | no disponible | MIT | no disponible | Misma familia, mayor capacidad |
| Sico-GUI-9B | 9B | no disponible | MIT | no disponible | Misma familia, mayor capacidad |

## Limitaciones y advertencias

- Modelo especializado en GUI Android; su uso fuera de ese dominio no esta validado y probablemente rinda por debajo de un LM generalista.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la generacion de acciones erroneas, especialmente en interfaces no vistas durante el entrenamiento.
- Al ser un modelo de 0,8B parametros, su capacidad de razonamiento y de generalizacion es limitada frente a variantes mayores de la familia.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- La cuantizacion a 6 bits introduce una divergencia medible respecto a BF16 (KL 0,007760 en WikiText-2, 94,52 % top-1), aceptable pero no nula.
- Requiere MLX y hardware Apple Silicon para su ejecucion prevista; no es portable directamente a otros runtimes sin conversion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datos de entrenamiento originales.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Cuantizacion MLX 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
