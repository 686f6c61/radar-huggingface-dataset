# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-9B, un agente de interfaz gráfica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original observa la pantalla del teléfono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo, devolviendo un bloque de razonamiento seguido de una llamada a herramienta con una acción en JSON etiquetada en XML. Esta conversión, publicada por Xylolabs, mantiene el codificador visual en BF16 y cuantiza el resto de pesos con el método OBS, pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

El modelo base se construye sobre Qwen3.5-9B (arquitectura decoder-only multimodal, 9B parámetros, contexto de 262.144 tokens) y se afina mediante siete rondas de "co-evolución datos-modelo", un bucle cerrado en el que las trayectorias de interacción del agente alimentan la siguiente generación de datos de entrenamiento. La familia Sico-GUI se publica en cuatro tamaños (0.8B, 2B, 4B y 9B) y el modelo original se lanzó el 4 de diciembre de 2026 bajo licencia MIT.

La relevancia de esta ficha concreta es práctica: ofrece los pesos del agente en un formato de 6 bits de 8,19 GB que conserva el 97,21% de acuerdo top-1 con la versión BF16 en WikiText-2 y el 97,55% en texto retenido, lo que permite desplegar un agente GUI de 9B en equipos con memoria unificada moderada sin renunciar apenas a precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto → texto), basada en Qwen3.5-9B |
| Parametros totales | 9B (modelo base); el recuento exacto de este checkpoint no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, método OBS); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); codificador visual en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que acepta como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento y un resumen de paso seguidos de una única llamada a herramienta con una acción JSON etiquetada en XML. Parte de Qwen3.5-9B y se afina durante siete rondas de co-evolución datos-modelo: en cada ronda un modelo más fuerte explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación y producen tareas de corrección y cobertura, además de datos sintéticos de capacidad para la siguiente iteración. El entrenamiento se realizó entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 días en total.

Esta ficha concreta es una conversión de pesos, no un reentrenamiento: Xylolabs cuantiza a 6 bits con el método OBS (quantization aware, basado en observación de activaciones) manteniendo el codificador visual en BF16 para no degradar la percepción de la pantalla. La model card reporta métricas de fidelidad frente a BF16 medidas en una NVIDIA H200 con `mlx-lm`: divergencia KL de 0,003467 en WikiText-2, 0,002962 en chat y 0,003047 en texto retenido, con acuerdos top-1 del 97,21%, 97,55% y 97,55% respectivamente.

## Capacidades

- Percepción visual de capturas de pantalla de Android y comprensión del estado de la interfaz.
- Generación de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento explícito por pasos: produce un bloque de razonamiento y un resumen de paso antes de cada acción.
- Ejecución de tareas de extremo a extremo en aplicaciones Android mediante agentes multi-paso.
- Soporte de tool calling / function calling mediante el bloque de llamada a herramienta con acción JSON.
- Procesamiento de contexto largo (262.144 tokens) para mantener el historial de pasos y resúmenes de interacciones previas.
- Modalidad image-text-to-text (entrada de imagen y texto, salida de texto).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas en Android: el agente observa la pantalla y ejecuta secuencias de tap, type y scroll para completar flujos como configurar ajustes o rellenar formularios, gracias a su capacidad de razonar paso a paso sobre capturas.
- Pruebas de aceptación automatizadas de aplicaciones móviles: el modelo puede recorrer flujos de usuario reales sobre el dispositivo y verificar el estado de la interfaz, sustituyendo guiones de prueba frágiles basados en coordenadas.
- Asistencia a usuarios con dificultades de accesibilidad: traducir instrucciones en lenguaje natural en acciones concretas sobre la pantalla del teléfono.
- Investigación en agentes GUI: servir como checkpoint de referencia de 9B para comparar estrategias de razonamiento y planificación en entornos AndroidWorld.
- Extracción de datos de aplicaciones móviles: navegar por pantallas y responder con información estructurada mediante la acción `answer`.
- Despliegue local en Mac con Apple Silicon: al estar en formato MLX de 6 bits (8,19 GB), permite ejecutar el agente en un portátil o equipo de sobremesa con memoria unificada suficiente, sin GPU dedicada, usando `mlx-lm` y `mlx-vlm`.
- Evaluación de la degradación por cuantización: comparar el comportamiento del agente entre las variantes 3, 4, 6 y 8 bits del mismo autor para elegir el equilibrio entre memoria y precisión.

## Benchmarks y rendimiento

Tasa de éxito de tareas (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final frente a la base Qwen3.5:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

La información proporcionada solo incluye la fila del modelo de 0,8B; no se han publicado en la información disponible los resultados de AndroidWorld para Sico-GUI-9B ni para esta conversión MLX de 6 bits.

Fidelidad de la cuantización frente a BF16 (medida en NVIDIA H200 con `mlx-lm`):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Retenido KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6 bits | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 0,003047 | 97,55% |
| Xylolabs 3 bits | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 0,080437 | 87,86% |
| Xylolabs 4 bits | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 0,026708 | 92,83% |
| Xylolabs 8 bits | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 0,000842 | 98,60% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 8,2 GB en disco; en memoria unificada se necesita espacio para los pesos de 6 bits (8,19 GB) más el codificador visual en BF16 y el contexto KV, por lo que se recomienda al menos 12-16 GB de memoria disponible.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada); las métricas de fidelidad se midieron en una NVIDIA H200, pero el despliegue objetivo es `mlx-lm`/`mlx-vlm`.
- ¿Cabe en GPU de consumo? No está pensado para GPU NVIDIA de consumo; en Apple Silicon cabe en equipos con 16 GB o más de memoria unificada, con más holgura a partir de 24 GB.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-6bit --prompt "Hello"`). Para GPU NVIDIA habría que usar los pesos originales de microsoft/Sico-GUI-9B con vLLM o TGI; esta conversión MLX no es compatible con llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Sico-GUI-9B-MLX-6bit (esta ficha) | 9B | 262.144 | MLX safetensors 6 bits | MIT | Hugging Face (Xylolabs) |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors BF16 | MIT | Hugging Face (Microsoft) |
| Sico-GUI-4B | 4B | no disponible | safetensors | MIT | Hugging Face (Microsoft) |
| Sico-GUI-2B | 2B | no disponible | safetensors | MIT | Hugging Face (Microsoft) |
| Sico-GUI-0.8B | 0,8B | no disponible | safetensors | MIT | Hugging Face (Microsoft) |

Las variantes del mismo autor en MLX (3, 4 y 8 bits) se comparan en la tabla de benchmarks anterior. No se dispone de datos de rendimiento de modelos GUI comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en Android: no se ha validado para interfaces de escritorio, web u otros sistemas operativos.
- Riesgo de alucinación en la generación de acciones: puede emitir coordenadas o acciones inválidas si la captura no es clara o el estado de la interfaz es ambiguo.
- La cuantización a 6 bits introduce una degradación pequeña pero medible (97,21% de acuerdo top-1 en WikiText-2 frente a BF16); para tareas sensibles puede convenir la variante de 8 bits.
- El recuento de parámetros del checkpoint no está verificado por Hugging Face; no debe inferirse el tamaño del modelo a partir de los pesos del repositorio.
- Los idiomas soportados no están documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento del proyecto Sico.
- La información de benchmarks de AndroidWorld para el tamaño 9B no está disponible; solo se publica la fila del modelo de 0,8B.
- La fecha de creación del repositorio (diciembre de 2026) y el periodo de entrenamiento (octubre-noviembre de 2026) son posteriores al conocimiento de referencia habitual; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit/blob/main/BENCHMARKS.md
