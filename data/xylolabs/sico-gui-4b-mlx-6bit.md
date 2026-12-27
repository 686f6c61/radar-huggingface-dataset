# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen

Sico-GUI-4B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs. Se distribuye en formato safetensors para su uso con las librerias mlx-lm y mlx-vlm sobre hardware Apple Silicon, con el codificador de vision mantenido en BF16 y los pesos del modelo de lenguaje cuantizados mediante OBS (una variante de cuantizacion basada en optimizacion). El repositorio ocupa 4.1 GB y esta etiquetado con licencia MIT.

El modelo base, Sico-GUI-4B, es un agente GUI multimodal para Android desarrollado por Microsoft dentro del proyecto Sico. Observa la pantalla del telefono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) emitidas como bloques de tool calling con JSON etiquetado en XML. Esta afinado a partir de Qwen3.5-4B a lo largo de siete rondas de co-evolucion datos-modelo, una metodologia en la que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteracion.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar en local un agente de automatizacion de interfaz de 4B parametros y 262.144 tokens de contexto en equipos Mac con memoria unificada; por otro, la propia model card documenta la degradacion de calidad por nivel de cuantizacion frente a BF16, lo que facilita decidir entre las variantes de 3, 4, 6 y 8 bits segun las restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (segun la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, cuantizacion OBS); el codificador de vision permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), archivo unico `model-00001-of-00001.safetensors` |
| Tamano del repositorio | 4.1 GB |
| Libreria | mlx (compatible con mlx-lm y mlx-vlm) |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/Sico-GUI-4B (commit `4761338ce00b`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada una tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos anteriores. La salida se compone de un bloque de razonamiento y resumen del paso, seguido de un bloque de tool calling con una accion JSON etiquetada en XML. El codificador de vision procesa las imagenes y el modelo de lenguaje, derivado de Qwen3.5-4B, genera la secuencia de razonamiento y la accion.

El entrenamiento del modelo base se realizo entre octubre y noviembre de 2026 en 8 GPU NVIDIA H20 durante 3,4 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora nuevas trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion y producen mas tareas y datos para la ronda siguiente. La publicacion de Xylolabs no aporta datos adicionales sobre el dataset, el uso de RLHF o DPO, ni sobre innovaciones de decodificacion; la cuantizacion se aplico con OBS y se conserva el codificador de vision en BF16.

## Capacidades

- Generacion de acciones estructuradas sobre interfaces Android: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML dentro de un bloque de tool calling.
- Razonamiento multimodal: interpreta capturas de pantalla junto con la instruccion textual del usuario y resumenes de pasos previos.
- Planificacion multi-paso: la salida incluye un bloque de razonamiento y resumen del paso antes de la accion, lo que permite encadenar pasos largos con memoria del estado anterior.
- Soporte de tool calling: la accion se emite en un formato de llamada a herramienta consumible por un harness de ejecucion.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de pasos y pantallas.
- Capacidad conversacional declarada en las etiquetas del repositorio (pipeline image-text-to-text, tag conversational).
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo recibe la captura de pantalla del emulador y emite la secuencia de acciones necesaria para recorrer un flujo de usuario; su contexto de 262.144 tokens permite mantener el historial completo de pasos de una prueba larga sin truncar.
- Agentes de asistencia en movil: integrado en un harness que ejecuta las acciones JSON, puede completar tareas end-to-end como rellenar formularios, navegar por ajustes o responder consultas dentro de una aplicacion.
- Investigacion en agentes GUI en hardware Apple Silicon: la variante MLX 6 bits permite ejecutar el modelo en un Mac con memoria unificada, sin depender de GPU NVIDIA, para experimentar con trayectorias y SMG.
- Generacion de datos sinteticos de interaccion: al explorar aplicaciones y producir trayectorias etiquetadas, el modelo sirve para alimentar rondas adicionales de co-evolucion datos-modelo o para construir datasets de entrenamiento de agentes.
- Evaluacion comparativa de cuantizacion: la model card publica metricas de KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite medir el impacto de la cuantizacion en la fidelidad de las acciones generadas.
- Prototipado de asistentes de accesibilidad: el modelo puede leer la pantalla y proponer acciones para completar tareas en nombre del usuario, con el bloque de razonamiento como traza auditable de cada decision.
- Despliegue en portatiles para demos: con 4.08 GB de pesos en 6 bits, cabe en equipos con 8 GB o mas de memoria unificada, lo que facilita demostraciones locales sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16, medidas en NVIDIA H200 dequantizando los pesos MLX al modelo PyTorch, sobre WikiText-2, chat en texto plano (sin plantilla de chat) y texto reservado (held-out). No se publican resultados de benchmarks de tareas GUI (tasa de exito, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Plain-text chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit (este modelo) | 4.08 GB | 0.004768 | 96.45% | 0.005332 | 0.004465 | 96.33% |
| Xylolabs MLX 3-bit | 2.93 GB | 0.114312 | 84.54% | 0.137352 | 0.104636 | 85.06% |
| Xylolabs MLX 4-bit | 3.25 GB | 0.040179 | 90.58% | 0.050589 | 0.036278 | 91.25% |
| Xylolabs MLX 8-bit | 5.14 GB | 0.001266 | 98.14% | 0.001242 | 0.001087 | 98.24% |

La columna Ans7 aparece vacia en la tabla de la model card. La cuantizacion de 6 bits se situa entre la de 4 y la de 8 bits en todos los indicadores, con una divergencia KL de 0.004768 en WikiText-2 frente a 0.040179 en 4 bits y 0.001266 en 8 bits.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 4.1 GB y la tabla de la model card indica 4.08 GB para el archivo de 6 bits; a ello hay que sumar la memoria de activaciones y el codificador de vision en BF16, por lo que se recomienda un minimo de 8 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M). No es ejecutable directamente en GPU NVIDIA sin conversion; las metricas de la model card se obtuvieron en una H200 tras dequantizar a PyTorch.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada. No se proporcionan datos para GPU consumer NVIDIA en formato MLX.
- Opciones de despliegue: mlx-lm y mlx-vlm, segun la model card. El arranque rapido indicado es `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-6bit --prompt "Hello"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MLX safetensors 6 bits (4.08 GB) | MIT | Este modelo; top-1 96.45% frente a BF16 en WikiText-2 |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX safetensors 4 bits (3.25 GB) | MIT | Top-1 90.58%, KL 0.040179 |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MLX safetensors 8 bits (5.14 GB) | MIT | Top-1 98.14%, KL 0.001266 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | Safetensors BF16 | MIT | Modelo base sin cuantizar; referencia de calidad |
| microsoft/Sico-GUI-0.8B / 2B / 9B | 0.8B / 2B / 9B | No disponible | Safetensors | MIT | Misma familia Sico-GUI en otros tamanos |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia medible frente a BF16: KL de 0.004768 en WikiText-2 y top-1 del 96.45%, inferior al 98.14% de la variante de 8 bits. Para tareas donde la precision de la accion sea critica, conviene evaluar la variante de 8 bits.
- El modelo esta especializado en GUI Android; su uso fuera de ese dominio (texto general, otros sistemas operativos) no esta documentado.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasas de exito en tareas GUI reales en la informacion disponible; los benchmarks publicados miden fidelidad de cuantizacion, no rendimiento en tareas.
- Riesgo de alucinacion de acciones: al emitir coordenadas y acciones JSON, un error en la interpretacion de la captura puede traducirse en una accion incorrecta sobre el dispositivo; se recomienda validacion en el harness.
- La model card registra un cambio el 2026-12-22 que corrigio los nombres de los tensores de vision en `model-00001-of-00001.safetensors`; las descargas anteriores a esa fecha deben repetirse.
- Licencia MIT, sin restricciones de uso comercial declaradas en la informacion disponible; se recomienda revisar el archivo LICENSE del repositorio.
- El modelo esta empaquetado para MLX; su uso en entornos CUDA requiere conversion previa a PyTorch, no documentada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-6bit/
- mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Variantes cuantizadas: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit, https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit, https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B, https://huggingface.co/microsoft/Sico-GUI-2B, https://huggingface.co/microsoft/Sico-GUI-9B
