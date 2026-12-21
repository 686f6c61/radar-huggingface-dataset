# Xylolabs/Sico-GUI-4B-MLX-6bit

## Resumen

Sico-GUI-4B-MLX-6bit es una cuantización en 6 bits del modelo multimodal Sico-GUI-4B de Microsoft, un agente GUI para Android que observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante concreta, publicada por Xylolabs, convierte los pesos originales a formato MLX para su uso en Apple Silicon con `mlx-lm` y `mlx-vlm`, manteniendo el codificador de visión en BF16 y cuantizando el resto con el método OBS.

El modelo base deriva de Qwen3.5-4B y se ha afinado a lo largo de siete rondas de "evolución datos-modelo" (Data-Model Co-Evolution), un bucle cerrado en el que las trayectorias de interacción del agente alimentan nuevas tareas y datos de entrenamiento. Con 4.000 millones de parámetros y una ventana de contexto de 262.144 tokens, está pensado para ejecutarse en entornos de escritorio con hardware Apple, ocupando 4,08 GB en disco.

Su relevancia radica en combinar un agente GUI especializado con una cuantización de alta fidelidad (96,45 % de acuerdo top-1 con BF16 en WikiText-2) que permite desplegarlo localmente sin depender de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), base Qwen3.5-4B |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6-bit MLX (OBS); codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El codificador de visión permanece en BF16 en esta cuantización, mientras que el resto de los pesos se comprime a 6 bits mediante cuantización OBS (Optimal Brain Surgeon).

El entrenamiento del modelo base se realizó entre octubre y noviembre de 2026 sobre 8 × NVIDIA H20 durante 3,4 días repartidos en siete rondas de co-evolución datos-modelo. En cada ronda, un modelo más fuerte explora el entorno, genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación y producen nuevas tareas y datos de corrección para la siguiente iteración. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de capturas de pantalla.
- Control de interfaz gráfica en Android mediante acciones estructuradas: tap, type, scroll, navigate y answer.
- Emisión de un bloque de razonamiento y un resumen de paso antes de cada acción, con la acción final en JSON etiquetado en XML.
- Soporte de tool calling / function calling a través del formato de llamada a herramienta con acción JSON.
- Ejecución de agentes multi-paso con memoria de pasos previos resumida en el contexto.
- Ventana de contexto de 262.144 tokens, adecuada para tareas largas con muchas interacciones.
- Capacidad de visión integrada para interpretar la pantalla del dispositivo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas en Android: el modelo observa la pantalla y ejecuta secuencias de toques, escritura y navegación para completar flujos de extremo a extremo, aprovechando su contexto de 262.144 tokens para mantener el estado de tareas largas.
- Testing de aplicaciones móviles: se integra en pipelines de QA para recorrer flujos de usuario y detectar regresiones de interfaz sin scripting manual, emitiendo acciones JSON verificables.
- Asistentes personales en dispositivo: al ejecutarse en Apple Silicon con MLX, permite un asistente local que controla el teléfono sin enviar capturas a la nube.
- Automatización de tareas repetitivas de configuración: el agente puede navegar por menús de ajustes y aplicar cambios guiados por la tarea del usuario.
- Investigación en agentes GUI: sirve como punto de partida para experimentos de co-evolución datos-modelo y evaluación en AndroidWorld.
- Prototipado de agentes multi-paso: su formato de razonamiento más acción estructurada facilita el análisis de trazas y la depuración de políticas de control.
- Evaluación comparativa de cuantizaciones: esta variante de 6 bits permite medir el impacto de la compresión en tareas de agente frente a BF16 y otras precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (AndroidWorld u otros) en la información disponible para esta cuantización concreta. La model card incluye métricas de fidelidad de cuantización frente a BF16 medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs MLX 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,1 GB; en Apple Silicon unificada se recomienda al menos 8 GB de memoria para cargar pesos y overhead de ejecución.
- GPU recomendadas: hardware Apple Silicon (series M) con soporte MLX; la medición de fidelidad se realizó en NVIDIA H200, pero el despliegue previsto es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está orientado a GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-6bit --prompt "Hello"`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MIT | MLX safetensors | Cuantización 6-bit, visión en BF16 |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | safetensors | Modelo base sin cuantizar |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MIT | MLX safetensors | Mayor fidelidad (98,14 % top-1), 5,14 GB |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MIT | MLX safetensors | Menor tamaño (3,25 GB), 90,58 % top-1 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: como agente GUI, puede emitir acciones incorrectas o interpretar mal la pantalla; se recomienda supervisión en tareas críticas.
- Limitaciones de contexto o idioma: idiomas soportados no disponibles; el modelo está especializado en Android y puede degradarse en otras plataformas.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de Microsoft Sico.
- Caveat para producción: la cuantización a 6 bits introduce divergencia respecto a BF16 (KL de 0,004768 en WikiText-2); validar en tareas reales antes de desplegar.
- El recuento de parámetros figura como no verificado en los metadatos; no inferir tamaño de pesos ni VRAM a partir de él.
- El modelo está diseñado para `mlx-lm` y `mlx-vlm`; no es directamente compatible con vLLM, llama.cpp u Ollama sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- GitHub Sico: https://github.com/microsoft/Sico
- Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B · https://huggingface.co/microsoft/Sico-GUI-2B · https://huggingface.co/microsoft/Sico-GUI-9B
