# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal microsoft/Sico-GUI-9B, publicada por Xylolabs. El modelo original es un agente GUI para Android desarrollado por Microsoft Sico, disenado para observar la pantalla del telefono mediante capturas y emitir acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante cuantizada permite ejecutar el modelo en hardware Apple Silicon mediante las librerias mlx-lm y mlx-vlm, reduciendo el peso del repositorio a 10,43 GB frente a los pesos en precision completa.

El modelo base deriva de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de "Data-Model Co-Evolution", un bucle cerrado en el que las trayectorias de interaccion del agente alimentan la siguiente ronda de datos de entrenamiento. La cuantizacion se ha realizado con OBS (Optimal Brain Surgeon) y mantiene el codificador de vision en BF16 para preservar la calidad de la entrada visual. Es relevante ahora porque ofrece una via practica de desplegar un agente GUI de 9B en equipos locales con Apple Silicon, con una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), basado en Qwen3.5-9B |
| Parametros totales | 9B (segun la model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit MLX (OBS); el codificador de vision permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 10,4 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer multimodal decoder-only afinado desde Qwen3.5-9B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total a lo largo de 7 rondas.

La innovacion principal es el esquema de Data-Model Co-Evolution: en cada ronda, un modelo mas fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento para la ronda siguiente. Esta variante concreta es una conversion y cuantizacion a 8 bits realizada por Xylolabs con OBS, pensada para mlx-lm y mlx-vlm, con el codificador de vision sin cuantizar en BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Soporte de tool calling mediante bloques de llamada a herramienta con JSON etiquetado en XML.
- Comportamiento de agente multi-paso: planifica, actua y resume cada paso.
- Comprension de imagen (capturas de pantalla de Android) combinada con instrucciones en texto.
- Contexto largo de 262.144 tokens para mantener el historial de pasos y pantallas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el modelo observa capturas de pantalla y ejecuta secuencias de acciones (abrir apps, rellenar formularios, navegar menus) para completar tareas end-to-end sobre dispositivos o emuladores.
- Testing automatizado de aplicaciones moviles: puede actuar como agente de QA que recorre flujos de usuario y verifica que las pantallas responden segun lo esperado, aprovechando su contexto de 262.144 tokens para mantener el historial completo de la sesion.
- Asistentes de accesibilidad: traduce instrucciones en lenguaje natural en acciones concretas sobre la interfaz, ayudando a usuarios que necesitan automatizar interacciones repetitivas en el telefono.
- Prototipado local en Apple Silicon: gracias a la cuantizacion MLX 8-bit y al soporte de mlx-lm/mlx-vlm, permite experimentar con un agente GUI en un Mac sin depender de GPU NVIDIA ni de servicios en la nube.
- Investigacion en agentes GUI: sirve como punto de partida para estudiar tecnicas de co-evolucion datos-modelo y comparar variantes de cuantizacion (3, 4, 6 y 8 bits publicadas por el mismo autor).
- Automatizacion de flujos internos en dispositivos de empresa: el modelo puede encadenar acciones sobre apps corporativas para tareas repetitivas, con la ventaja de una licencia MIT que facilita su integracion en productos propietarios.
- Evaluacion comparativa de agentes: util para reproducir o extender los resultados en AndroidWorld (116 tareas) y medir el impacto de la cuantizacion en la tasa de exito.

## Benchmarks y rendimiento

Datos de la model card del modelo base (tasa de exito en AndroidWorld, 116 tareas, media de tres ejecuciones):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para la variante cuantizada MLX 8-bit en la informacion disponible; la model card remite a un archivo BENCHMARKS.md no incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 10,43 GB en 8 bits; se necesita memoria unificada suficiente para los pesos mas la cache KV del contexto utilizado (hasta 262.144 tokens).
- GPU recomendadas: hardware Apple Silicon con memoria unificada (MLX requiere macOS con chip Apple); no aplica a GPU NVIDIA en esta variante.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada para el modelo en 8 bits; las variantes de 3, 4 y 6 bits (5,89 GB, 6,57 GB y 8,19 GB) reducen el requisito.
- Opciones de despliegue: mlx-lm y mlx-vlm (libreria declarada: mlx). El modelo base original se evaluo con vLLM 0.24.0 y Transformers 5.12.1, pero esta variante MLX no es compatible con esos runners.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-8bit (esta ficha) | 9B | 262.144 | no disponible para la variante cuantizada | MIT | Hugging Face, MLX |
| Sico-GUI-9B (base) | 9B | 262.144 | 61,5 % | MIT | Hugging Face, vLLM |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio no esta validado.
- La cuantizacion a 8 bits puede introducir degradacion respecto al modelo base en precision completa; no hay benchmarks publicados de esta variante.
- Riesgo de alucinacion en la generacion de acciones o resumenes de pasos, especialmente en pantallas no vistas durante el entrenamiento.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue.
- Requiere hardware Apple Silicon para ejecutarse con MLX; no es directamente desplegable en GPU NVIDIA con esta variante.
- La licencia MIT es permisiva para uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 9B proviene de la model card del modelo base.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variantes MLX del autor: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit , https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit , https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- AndroidWorld: https://github.com/google-research/android_world
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
