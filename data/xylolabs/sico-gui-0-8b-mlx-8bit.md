# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen

Sico-GUI-0.8B-MLX-8bit es una cuantización en 8 bits para MLX del modelo multimodal Sico-GUI-0.8B, desarrollado originalmente por Microsoft Research dentro del proyecto Sico. Se trata de un agente de interfaz gráfica (GUI agent) especializado en Android que observa la pantalla del dispositivo mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Esta versión concreta ha sido convertida y cuantizada por Xylolabs mediante OBS (Optimal Brain Surgeon), manteniendo el codificador visual en BF16 y aplicando 8 bits al resto de pesos.

El modelo base deriva de Qwen3.5-0.8B y ha sido afinado a lo largo de siete rondas de un proceso de coevolución datos-modelo, en el que las interacciones del agente alimentan nuevas tareas y datos de entrenamiento. Con 0,8 mil millones de parámetros y una ventana de contexto de 262.144 tokens, está pensado para ejecutarse en hardware Apple Silicon mediante mlx-lm y mlx-vlm, lo que lo hace atractivo para prototipado local de agentes móviles.

La relevancia actual radica en que permite desplegar un agente GUI multimodal de forma local en un Mac, con una pérdida de fidelidad muy baja respecto al modelo BF16 (KL de 0,001632 en WikiText-2 y 97,57 % de coincidencia top-1), y bajo licencia MIT, lo que facilita su uso comercial y su integración en flujos de automatización de pruebas o asistentes de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), base Qwen3.5-0.8B |
| Parametros totales | 0,8B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX), codificador visual en BF16; existen variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamaño del repo 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que acepta como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Deriva de Qwen3.5-0.8B y fue afinado por Microsoft Sico sobre siete rondas de coevolución datos-modelo: en cada ronda un modelo más potente explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, generando tareas de corrección y cobertura y datos sintéticos de capacidad para la siguiente iteración. El entrenamiento se realizó entre septiembre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 1,5 días en total.

La cuantización de esta ficha, realizada por Xylolabs, aplica OBS (Optimal Brain Surgeon) a 8 bits sobre los pesos del transformer, dejando el codificador visual en BF16 para preservar la calidad de la percepción visual. El resultado ocupa 1,00 GB y está empaquetado para mlx-lm y mlx-vlm, lo que permite ejecución nativa en Apple Silicon.

## Capacidades

- Percepción visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer, en formato JSON con etiquetado XML.
- Razonamiento multi-paso con bloque de pensamiento y resumen de paso antes de cada acción.
- Soporte de tool calling / function calling mediante el bloque de acción estructurado.
- Ejecución de tareas de agente de extremo a extremo en aplicaciones Android.
- Ventana de contexto de 262.144 tokens para mantener historial de interacciones y resúmenes de pasos.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de UI en Android: el modelo puede recorrer aplicaciones emitiendo taps y scrolls sobre capturas reales, sustituyendo scripts frágiles por un agente que interpreta la pantalla y se adapta a cambios de layout.
- Asistentes de accesibilidad: un usuario con dificultades motoras puede dictar una tarea en lenguaje natural y el modelo ejecuta la secuencia de acciones sobre la app, gracias a su contexto largo para recordar pasos previos.
- Automatización de tareas repetitivas en el móvil: rellenar formularios, navegar menús de configuración o responder mensajes siguiendo instrucciones textuales, con razonamiento intermedio que reduce errores en pantallas densas.
- Prototipado local de agentes GUI en Mac: al ejecutarse con mlx-lm y mlx-vlm sobre Apple Silicon, permite iterar en el diseño de agentes sin depender de APIs en la nube.
- Investigación en coevolución datos-modelo: sirve como punto de partida para experimentos de generación de trayectorias y ampliación de grafos de estados de aplicaciones.
- Evaluación comparativa de cuantizaciones: las variantes 3, 4, 6 y 8 bits permiten medir el compromiso entre tamaño (0,66–1,00 GB) y fidelidad (KL de 0,18 a 0,0016) en un mismo modelo.
- Integración en pipelines de CI para apps móviles: el agente puede ejecutar flujos de regresión sobre emuladores Android y reportar éxito o fallo por tarea.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización medidos en NVIDIA H200 con mlx-lm frente a BF16 (model card del autor):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit | 1,00 GB | 0,001632 | 97,57 % | 0,001728 | 0,001879 | 97,46 % |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52 % | 0,009385 | 0,009140 | 94,66 % |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38 % | 0,086914 | 0,066821 | 86,71 % |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05 % | 0,247400 | 78,07 % | 78,07 % |

La model card del modelo base menciona evaluación en AndroidWorld (116 tareas) con tasa de éxito, pero la tabla comparativa aparece truncada en la información proporcionada, por lo que no se dispone de las cifras concretas de Sico-GUI frente a Qwen3.5 Base.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 1,00 GB en 8 bits; en ejecución con MLX se recomienda al menos 2–3 GB de memoria unificada disponible para pesos y buffers de contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX; el autor midió fidelidad en NVIDIA H200 con mlx-lm, pero el despliegue objetivo es Apple Silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente; no está pensado para GPUs NVIDIA de consumo en su formato MLX.
- Opciones de despliegue: mlx-lm (generación de texto) y mlx-vlm (inferencia multimodal); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B-MLX-8bit (esta ficha) | 0,8B | 262.144 | MIT | MLX safetensors 8-bit | Cuantización OBS, codificador visual BF16 |
| Sico-GUI-2B | 2B | no disponible | MIT | no disponible | Misma familia, mayor tamaño |
| Sico-GUI-4B | 4B | no disponible | MIT | no disponible | Misma familia, mayor tamaño |
| Sico-GUI-9B | 9B | no disponible | MIT | no disponible | Misma familia, mayor tamaño |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en GUI de Android: no es un modelo de propósito general y su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en la interpretación de pantallas y en la generación de acciones JSON; conviene validar la estructura de la acción antes de ejecutarla.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que herede de Qwen3.5.
- Al ser una cuantización de 8 bits, existe una pérdida mínima pero no nula respecto a BF16 (KL 0,001632 en WikiText-2).
- Requiere el ecosistema MLX y hardware Apple Silicon para su formato nativo; no es directamente portable a otros runtimes sin conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Código del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
