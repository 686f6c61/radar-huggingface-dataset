# Xylolabs/Sico-GUI-2B-NVFP4

## Resumen

Sico-GUI-2B-NVFP4 es una version cuantizada en NVFP4 de Sico-GUI-2B, un modelo multimodal de tipo decoder-only desarrollado por Microsoft Sico para actuar como agente GUI en Android. El modelo observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de usuario de extremo a extremo. Esta variante ha sido producida por Xylolabs aplicando cuantizacion NVFP4 (formato de 4 bits de NVIDIA) sobre el checkpoint original de Microsoft, reduciendo el peso del modelo a 2,46 GB.

El modelo base deriva de Qwen3.5-2B y se ha afinado mediante siete rondas de un proceso de co-evolucion datos-modelo, en el que las trayectorias de interaccion generadas por el modelo alimentan la siguiente iteracion de datos de entrenamiento. La familia Sico-GUI se publica en cuatro tamanos (0.8B, 2B, 4B y 9B) y esta orientada a tareas de automatizacion movil con contexto largo de hasta 262.144 tokens.

La relevancia de esta ficha radica en que ofrece una version cuantizada a 4 bits de un agente GUI de 2B parametros, pensada para despliegue en GPU con vLLM y soporte de `modelopt_fp4`, lo que reduce los requisitos de memoria frente al checkpoint en BF16 manteniendo una degradacion de calidad medida (KL medio de 0,0558 en modo W4A16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only LM (image + text → text), basada en Qwen3.5-2B |
| Parametros totales | 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,5 GB; pesos NVFP4 de 2,46 GB) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. El modelo base es Qwen3.5-2B, sobre el que se aplico un proceso de co-evolucion datos-modelo en siete rondas: en cada ronda, un modelo mas fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento para la ronda siguiente. El entrenamiento se realizo entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 dias en total.

La variante NVFP4 ha sido generada por Xylolabs mediante cuantizacion a 4 bits en formato NVFP4 de NVIDIA, con soporte para los modos W4A16 (pesos de 4 bits, activaciones de 16 bits) y W4A4 (pesos y activaciones de 4 bits). La evaluacion de precision se realizo en una GPU NVIDIA H200 usando el checkpoint BF16 de microsoft/Sico-GUI-2B como referencia, sobre 159 fragmentos de 512 tokens de WikiText-2, chat en ingles y prosa reservada.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes (capturas de pantalla) y texto.
- Actuacion como agente GUI en Android: emite acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON etiquetado en XML.
- Soporte de tool calling / function calling mediante llamadas a herramienta estructuradas.
- Razonamiento multi-paso con resumen de pasos previos y bloque de razonamiento antes de cada accion.
- Contexto largo de hasta 262.144 tokens, adecuado para historiales extensos de interaccion.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla actual y la tarea del usuario, y emite la siguiente accion (tap, type, scroll) para avanzar en la resolucion de la tarea de extremo a extremo, aprovechando su ventana de 262.144 tokens para mantener el historial de pasos.
- Agentes GUI para pruebas de aplicaciones: integrado en un harness de evaluacion como AndroidWorld, permite ejecutar tareas repetibles sobre emuladores o dispositivos reales y medir tasas de exito.
- Asistentes de accesibilidad movil: el modelo puede interpretar la pantalla y sugerir o ejecutar acciones para usuarios con dificultades de interaccion, emitiendo acciones estructuradas verificables.
- Automatizacion de flujos de trabajo en movil: encadenamiento de acciones multi-paso (navegar, rellenar formularios, confirmar) con resumen intermedio de cada paso para trazabilidad.
- Evaluacion de agentes GUI en investigacion: como checkpoint de 2B cuantizado a NVFP4, permite reproducir experimentos de co-evolucion datos-modelo con menor huella de memoria en GPU.
- Despliegue en produccion con vLLM: el modelo se sirve con `vllm serve Xylolabs/Sico-GUI-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`, adecuado para entornos con GPU NVIDIA que requieran inferencia de bajo coste de memoria.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden alimentar el State Machine Graph de aplicaciones para generar nuevas tareas de entrenamiento, segun el enfoque de co-evolucion del proyecto Sico.

## Benchmarks y rendimiento

Precision de la cuantizacion NVFP4 frente al checkpoint BF16 de microsoft/Sico-GUI-2B como referencia, medida en una GPU NVIDIA H200 sobre 159 fragmentos de 512 tokens (WikiText-2, chat en ingles y prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,46 GB | 0,04333 | 0,06645 | 0,05762 | 0,05580 | 88,73% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 2,46 GB | 0,13326 | 0,16459 | 0,16093 | 0,15293 | 81,15% | 6/7 |

Tasa de exito (%) en AndroidWorld (116 tareas) del modelo base Sico-GUI-2B (media de tres ejecuciones del checkpoint final frente a la media de tres ejecuciones de Qwen3.5 base):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | No disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 2,46 GB; con activaciones en BF16 (W4A16) y contexto de 32.768 tokens, la huella total depende del backend, pero el checkpoint cabe en GPU consumer de 8 GB o superiores.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion de precision), NVIDIA H20 (usada para el entrenamiento del modelo base). Para inferencia en produccion, cualquier GPU NVIDIA compatible con NVFP4 y `modelopt_fp4` en vLLM.
- GPU consumer: si, el checkpoint de 2,46 GB cabe en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090), siempre que el backend soporte NVFP4.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado en la model card). No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-NVFP4 | 2B | 262.144 tokens | Mean KL 0,0558 (W4A16) frente a BF16 | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | 262.144 tokens | 41,1% de exito en AndroidWorld | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | No disponible | 29,0% de exito en AndroidWorld | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | No disponible | No disponible | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan sesgos en la informacion proporcionada).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo emite acciones estructuradas que deben validarse antes de ejecutarse en un dispositivo real.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero el comando de despliegue documentado usa `--max-model-len 32768`; no se especifican los idiomas soportados.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial, en linea con el checkpoint original de Microsoft.
- Caveats para produccion: la cuantizacion W4A4 degrada mas la precision que W4A16 (Mean KL 0,15293 frente a 0,05580; Top-1 81,15% frente a 88,73%), por lo que para tareas sensibles se recomienda W4A16. El despliegue documentado depende de vLLM con `modelopt_fp4` y de GPU NVIDIA compatibles con NVFP4. El modelo esta especializado en GUI Android; su uso fuera de ese dominio no esta validado. El recuento de parametros indicado por Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo base (Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper de Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- AndroidWorld: https://github.com/google-research/android_world
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4/blob/main/accuracy-by-size.csv
