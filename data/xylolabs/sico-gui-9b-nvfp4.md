# Xylolabs/Sico-GUI-9B-NVFP4

## Resumen

Sico-GUI-9B-NVFP4 es la version cuantizada en NVFP4 (4 bits con escalas de punto flotante) de microsoft/Sico-GUI-9B, un modelo multimodal de tipo decoder-only (imagen + texto → texto) de 9.000 millones de parametros disenado como agente GUI para Android. Observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La cuantizacion la publica Xylolabs sobre el checkpoint original de Microsoft (`8c59be4780`) y mantiene la licencia MIT.

El modelo base pertenece a la familia Sico-GUI (0.8B, 2B, 4B y 9B), entrenada por Microsoft Sico con un enfoque de "co-evolucion datos-modelo": siete rondas en las que las interacciones del modelo alimentan los datos de entrenamiento de la siguiente iteracion. Sico-GUI-9B parte de Qwen3.5-9B y soporta una ventana de contexto de 262.144 tokens, lo que permite mantener historiales largos de pasos y resumenes en tareas de automatizacion movil.

La relevancia de esta variante concreta es de despliegue: reduce el peso del modelo a unos 8,88 GB en el repositorio, de modo que puede servirse en una sola NVIDIA DGX Spark con vLLM (`--quantization modelopt_fp4`), con una divergencia KL media de 0,03392 frente a BF16 y un 92,26 % de acuerdo top-1. Para desarrolladores que quieran evaluar agentes GUI en hardware modesto sin reentrenar, es una alternativa directa al checkpoint en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only LM (imagen + texto → texto), familia Qwen3.5 |
| Parametros totales | 9B (segun model card del modelo base; recuento del repo no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); el quickstart de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos de 4 bits con escalas en punto flotante), generada con ModelOpt; el archivo publicado redondea solo los pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; ejecutable con vLLM con `modelopt_fp4`) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un LM decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento, un resumen de paso y un bloque de tool-call con una accion JSON etiquetada en XML. Se fine-tunea desde Qwen/Qwen3.5-9B y se entrena entre octubre y noviembre de 2026 en 8 GPU NVIDIA H20 durante 4,5 dias repartidos en siete rondas de co-evolucion datos-modelo, en las que un modelo mas fuerte explora trayectorias adicionales y enriquece el conjunto de datos de la ronda siguiente. La fecha de publicacion del modelo base es el 4 de diciembre de 2026.

La variante Xylolabs/Sico-GUI-9B-NVFP4 aplica cuantizacion NVFP4 con ModelOpt (pipeline tensix-bfp-gptq de Xylolabs) con la restriccion de que las capas que vLLM fusiona comparten una unica escala; la actualizacion del 23 de diciembre de 2026 sustituyo los pesos y corrigio la configuracion por este motivo. El checkpoint ocupa 8,88 GB (8,9 GB de repo). El autor reporta que, con solo los pesos cuantizados, la perplejidad en DGX Spark es de 12,9 en WikiText-2 y 15,7 en held-out, frente a 12,6 y 15,5 en BF16; si se activan tambien activaciones de 4 bits, la perplejidad sube a 13,3 y 16,2 respectivamente.

## Capacidades

- Razonamiento multimodal sobre capturas de pantalla de Android: interpreta la imagen de la pantalla y decide la siguiente accion.
- Generacion de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como tool-call con JSON etiquetado en XML.
- Flujo de razonamiento explicito por paso: produce un bloque de pensamiento y un resumen de paso antes del tool-call.
- Soporte de tool calling / function calling integrado en el formato de salida.
- Ejecucion de tareas de multiples pasos con memoria de pasos previos en el contexto (hasta 262.144 tokens en el modelo base).
- Conversacion multi-turno orientada a agentes.
- Capacidades en otros idiomas distintas del ingles: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: navegar por menus de aplicaciones y rellenar formularios emitiendo acciones tap/type/scroll segun la captura de pantalla. El contexto de 262.144 tokens permite mantener el historial completo de una tarea larga sin truncar pasos.
- Testing end-to-end de aplicaciones moviles en CI: el modelo puede actuar como jugador automatizado que valida flujos de la app a partir de capturas y reporta acciones, integrándose en pipelines de pruebas de regresion de interfaz.
- Agente de soporte dentro de la app: responder preguntas del usuario (`answer`) y, si hace falta, navegar hasta la pantalla relevante para obtener la informacion antes de contestar.
- Investigacion en agentes GUI: es un punto de partida ligero (8,88 GB) para experimentos de RL o de evaluacion de politicas de accion en un unico dispositivo DGX Spark, sin necesidad de un cluster.
- Prototipado de asistentes de accesibilidad: automatizar rutas de navegacion y transcripcion de pantallas para usuarios con dificultades motoras, con el modelo decidiendo la accion siguiente.
- Etiquetado y generacion de trayectorias sinteticas: usar el modelo en bucle de co-evolucion como el descrito en el paper de Sico para producir datos de interaccion a partir de capturas reales.
- Despliegue en entornos con GPU de memoria compartida con CPU (DGX Spark): el comando de vLLM con `--gpu-memory-utilization 0.8` deja margen para el sistema, lo que permite servir el agente junto a otros procesos.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs para la cuantizacion NVFP4 (W4A16) frente a BF16, con KL divergence y acuerdo top-1 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas que aplica vLLM:

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 8,88 GB |
| WikiText-2 KL | 0,03164 |
| Chat KL | 0,03456 |
| Held-out KL | 0,03555 |
| Mean KL | 0,03392 |
| Top-1 agreement | 92,26 % |
| Answers | 6/7 (BF16: 6/7) |

Perplejidad en NVIDIA DGX Spark:

| Servido en vLLM | Redondeo | WikiText-2 | Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 12,9 | 15,7 |
| BF16 | - | 12,6 | 15,5 |

Con activaciones de 4 bits adicionales, la perplejidad reportada para NVFP4 es 13,3 y 16,2. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, evaluaciones GUI) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint de pesos cuantizados ocupa 8,88 GB; con KV cache para 32.768 tokens y margen del runtime, el propio autor sugiere `--gpu-memory-utilization 0.8` en DGX Spark, lo que implica reservar aproximadamente un 80 % de la memoria del dispositivo para el servidor.
- GPU recomendadas: el autor valida el despliegue en una NVIDIA DGX Spark. No se proporcionan mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible. El reparto de memoria entre CPU y GPU del caso DGX Spark no se traslada directamente a una GPU con memoria dedicada, aunque 8,88 GB de pesos podrian caber en tarjetas de 16 GB o 24 GB; no hay validacion publicada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (probado en vLLM 0.35.0rc1.dev499), `--max-model-len 32768` y `--gpu-memory-utilization 0.8`. No se documentan opciones con llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: no disponibles (no se publican tokens por segundo ni latencia por accion en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-NVFP4 | 9B | 262.144 (base) | NVFP4 (W4A16), 8,88 GB | MIT | Hugging Face, vLLM con `modelopt_fp4` |
| microsoft/Sico-GUI-9B | 9B | 262.144 | BF16 | MIT | Hugging Face (modelo base) |
| microsoft/Sico-GUI-4B | 4B | no disponible | no disponible | MIT | Hugging Face (familia Sico-GUI) |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | no disponible | MIT | Hugging Face (familia Sico-GUI) |

Comparativa de rendimiento entre estas variantes: no disponible, salvo la comparacion NVFP4 frente a BF16 del mismo modelo incluida en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: la salida del agente es una accion JSON sobre la pantalla; errores de interpretacion pueden llevar a pulsaciones incorrectas en tareas reales. El autor no publica tasas de exito en tareas GUI.
- Solo Android: es un agente GUI especifico de Android; no esta disenado para escritorio ni para navegacion web generica.
- Idiomas: no se declaran idiomas soportados en los metadatos, aunque el modelo base es Qwen3.5-9B.
- Cuantizacion: el archivo publicado redondea solo los pesos; el uso de activaciones de 4 bits empeora la perplejidad (13,3 / 16,2 frente a 12,9 / 15,7). Cualquier cambio en las capas que vLLM fusiona o en las escalas compartidas debe revisarse con cuidado.
- Recuento de parametros no verificado por la plataforma; no debe inferirse el tamano de los pesos ni la VRAM a partir de ese dato.
- Licencia MIT sin restricciones para uso comercial conocidas, pero conviene revisar las condiciones del modelo base y de Qwen3.5-9B.
- Compatibilidad: solo se documenta vLLM; no hay soporte confirmado en llama.cpp, Ollama o TGI.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Paper de posicion Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Sico-GUI-9B-NVFP4/blob/main/accuracy-by-size.csv
