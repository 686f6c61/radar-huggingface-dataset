# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-2B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Sico. El modelo original observa capturas de pantalla del telefono y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma, razonando previamente en un bloque de texto y culminando en una llamada a herramienta con una accion JSON etiquetada en XML. Esta version concreta la publica Xylolabs y esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha reside en dos factores: por un lado, el modelo base forma parte de la familia Sico-GUI (0.8B, 2B, 4B y 9B), resultado de un proceso de co-evolucion datos-modelo en siete rondas de entrenamiento; por otro, esta cuantizacion de 8 bits reduce el peso a aproximadamente 2,66 GB manteniendo un 97,77% de acuerdo top-1 con la referencia BF16 en WikiText-2, lo que la hace viable en equipos de consumo con memoria unificada.

El modelo base parte de Qwen3.5-2B, tiene 2.213.241.664 parametros, una ventana de contexto de 262.144 tokens y se distribuye bajo licencia MIT. La version MLX conserva la licencia MIT y el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), fine-tune de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8-bit) |
| Tamano del repo | 2,7 GB |
| Codificador de vision | BF16 |
| Libreria | mlx |
| Modelo base | microsoft/Sico-GUI-2B (commit 35e4b1941e5b) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce como salida un bloque de razonamiento y resumen del paso seguido de una unica llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-2B y se ha fine-tuneado durante siete rondas de co-evolucion datos-modelo entre octubre y diciembre de 2026, con un coste total de 3,2 dias en 8 GPU NVIDIA H20.

La innovacion principal del proyecto Sico es el bucle cerrado datos-modelo: cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, lo que genera nuevas tareas de cobertura y correccion y datos sinteticos de capacidad para la siguiente ronda de fine-tuning. Esta version MLX aplica una cuantizacion de 8 bits con codificador de vision en BF16, usando una refactorizacion OBS de dos pasadas con Gauss-Seidel, y reporta metricas de divergencia KL frente a la referencia BF16 en GPU completa. No se detalla en la informacion disponible la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Percepcion visual de capturas de pantalla de Android e interpretacion del estado de la interfaz.
- Razonamiento explicito en un bloque de pensamiento antes de actuar (etiquetas think), seguido de un resumen del paso.
- Emision de acciones estructuradas: tap, type, scroll, navigate y answer.
- Tool calling mediante un bloque de llamada a herramienta con accion JSON etiquetada en XML.
- Ejecucion de tareas GUI de multiples pasos de extremo a extremo (agente).
- Respuesta a preguntas sobre el contenido de la pantalla (accion answer).
- Procesamiento de contexto largo de hasta 262.144 tokens, util para historiales de interaccion extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el agente interpreta la captura de pantalla y emite taps, scrolls y entradas de texto para completar flujos como reservar un vuelo o enviar un mensaje, sin scripting manual.
- Pruebas de regresion de aplicaciones moviles: se puede usar para recorrer rutas de UI y verificar que los flujos criticos siguen funcionando, aprovechando su capacidad de razonar sobre el estado de la pantalla.
- Asistencia de accesibilidad: un usuario con dificultades motoras dicta una tarea y el modelo ejecuta la secuencia de acciones sobre la interfaz.
- Investigacion en agentes GUI: sirve como modelo base ligero (2B) para experimentar con tecnicas de co-evolucion datos-modelo o para generar trayectorias sinteticas.
- Extraccion de informacion de pantallas: mediante la accion answer, el modelo puede responder preguntas sobre datos visibles en la UI (precios, estados, mensajes).
- Prototipado en Apple Silicon: gracias a la cuantizacion MLX de 8 bits y su tamano de 2,66 GB, permite desarrollar y depurar agentes GUI localmente en un Mac antes de desplegar en servidor.
- Generacion de datos de entrenamiento: las trayectorias producidas por el modelo pueden alimentar pipelines de sintesis de datos para otros modelos de la familia.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de fidelidad de la cuantizacion MLX frente a la referencia BF16 en GPU completa (control self-KL 0.000000):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 1,75 GB | 0,135475 | 81,45% | 0,194375 | 0,135396 | 81,19% |
| 4 bits | 1,88 GB | 0,044413 | 88,77% | 0,064657 | 0,045332 | 89,16% |
| 6 bits | 2,19 GB | 0,005921 | 95,31% | 0,006376 | 0,006089 | 95,29% |
| 8 bits | 2,66 GB | 0,001369 | 97,77% | 0,001343 | 0,001313 | 97,94% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB de pesos en 8 bits, mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible); en la practica se recomienda reservar 4-6 GB.
- GPU recomendadas: en el ecosistema MLX, chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. El modelo base se evalua en NVIDIA H20 con vLLM 0.24.0 y Transformers 5.12.1.
- Cabe en GPU de consumo: si, tanto en Apple Silicon como, para la version no MLX, en GPUs NVIDIA con 6-8 GB de VRAM.
- Opciones de despliegue: MLX (runtime que soporte microsoft/Sico-GUI-2B); el modelo base soporta vLLM 0.24.0. No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-2B-MLX-8bit | 2B | 262.144 | 41,1% (base) | MIT | MLX, 8-bit |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0% | MIT | HF |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | HF |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | HF |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico del dominio Android: el modelo esta entrenado para interactuar con interfaces moviles; su rendimiento fuera de ese dominio no esta validado.
- Riesgo de alucinacion de acciones: puede emitir taps o entradas sobre elementos inexistentes o en estados de UI no vistos durante el entrenamiento.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- La cuantizacion de 8 bits introduce una divergencia KL de 0,001369 en WikiText-2 y un acuerdo top-1 del 97,77%, por lo que no es identica a la referencia BF16.
- Dependencia de runtime: requiere una version de MLX que soporte la arquitectura de Sico-GUI-2B; el soporte en otras herramientas (llama.cpp, Ollama) no esta confirmado.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Sico-GUI-2B y de Qwen3.5-2B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.
- Para produccion, validar el comportamiento del agente con supervision humana y limites de accion antes de desplegarlo sobre dispositivos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
