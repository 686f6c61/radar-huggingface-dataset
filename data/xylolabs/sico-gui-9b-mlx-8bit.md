# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es una cuantización en 8 bits del modelo multimodal Sico-GUI-9B de Microsoft, un agente de interfaz gráfica (GUI) para Android que observa la pantalla del dispositivo mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original se deriva de Qwen3.5-9B mediante siete rondas de un proceso de coevolución datos-modelo desarrollado en el proyecto Sico de Microsoft Research.

Esta versión concreta, publicada por Xylolabs, convierte los pesos originales al formato MLX de Apple con cuantización de 8 bits mediante OBS (optimal brain surgeon), manteniendo el codificador visual en BF16. Está pensada para ejecutarse en Apple Silicon con las librerías mlx-lm y mlx-vlm, y ofrece una fidelidad muy alta respecto al modelo en BF16: según la propia model card, la divergencia KL media en WikiText-2 es de 0,001109 con un 98,39 % de coincidencia top-1.

Su relevancia radica en que permite desplegar localmente un agente GUI multimodal de 9B parámetros y 262.144 tokens de contexto en hardware Apple, con una pérdida de precisión mínima frente a la versión completa, lo que facilita prototipado e investigación en automatización de dispositivos sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), derivado de Qwen3.5-9B |
| Parametros totales | 9B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX, cuantización OBS); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo de lenguaje multimodal decoder-only que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de una llamada a herramienta con una acción JSON etiquetada en XML. El modelo base es Qwen3.5-9B y el entrenamiento se realizó entre octubre y noviembre de 2026 sobre 8 NVIDIA H20 durante 4,5 días en total, repartidos en siete rondas.

La innovación principal es el esquema de coevolución datos-modelo: en cada ronda, un modelo más fuerte explora trayectorias que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, generando nuevas tareas y datos de entrenamiento para la siguiente ronda, mientras el modelo se ajusta sobre los datos acumulados. Esta versión MLX-8bit aplica cuantización OBS a los pesos del modelo base (commit `39b3cf47132f`) para su uso con mlx-lm y mlx-vlm; el codificador visual permanece en BF16.

## Capacidades

- Razonamiento multimodal: interpreta capturas de pantalla de Android junto con instrucciones en texto.
- Ejecución de acciones GUI estructuradas: tap, type, scroll, navigate y answer mediante llamadas a herramienta con JSON etiquetado en XML.
- Razonamiento multi-paso: genera un bloque de razonamiento y un resumen de paso antes de cada acción, lo que permite cadenas de decisiones dependientes del estado previo.
- Soporte de tool calling / function calling mediante el formato de acción JSON del propio modelo.
- Comportamiento de agente autónomo orientado a completar tareas de extremo a extremo en el dispositivo.
- Ventana de contexto muy amplia (262.144 tokens) para mantener el historial completo de pasos y resúmenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recibir la captura de pantalla actual y la tarea de prueba, y emitir las acciones tap/type/scroll necesarias para recorrer un flujo de usuario, integrándose en pipelines de QA sobre emuladores o dispositivos reales.
- Asistentes de accesibilidad en el dispositivo: dado que observa la pantalla y actúa en nombre del usuario, puede ejecutar tareas declaradas en lenguaje natural (por ejemplo, "envía un mensaje a X") para usuarios con dificultades motoras.
- Agentes de automatización de tareas repetitivas en móvil: configuración de ajustes, gestión de notificaciones o rellenado de formularios, aprovechando el contexto de 262.144 tokens para mantener el historial de pasos.
- Investigación en agentes GUI: el modelo sirve como referencia reproducible para estudiar coevolución datos-modelo y comparar estrategias de planificación en entornos AndroidWorld.
- Prototipado local en Apple Silicon: gracias a la cuantización MLX de 8 bits, un desarrollador puede ejecutar el agente en un Mac con mlx-vlm para validar flujos antes de desplegar en producción.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias etiquetadas (captura, razonamiento, acción) que alimenten el entrenamiento de otros agentes o la construcción de grafos de máquina de estados de aplicaciones.
- Evaluación comparativa de cuantizaciones: esta versión permite medir el impacto de la cuantización 8-bit frente a BF16 en tareas de agente GUI reales.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado:

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |

La model card menciona además evaluaciones de tasa de éxito en AndroidWorld (116 tareas) para el modelo base, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,4 GB; la cuantización 8-bit pesa 10,43 GB, por lo que se necesita aproximadamente ese espacio en memoria unificada o VRAM, más margen para el contexto y el codificador visual en BF16.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M); la model card reporta mediciones en NVIDIA H200 con mlx-lm, aunque el uso previsto es en chips Apple.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 16 GB o superior (idealmente 24 GB o más para contextos largos); en GPUs NVIDIA de consumo requeriría conversión a otro formato.
- Opciones de despliegue: mlx-lm y mlx-vlm (librerías nativas MLX); no se indica soporte directo para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX safetensors 8-bit | MIT | Cuantización 8-bit, codificador visual BF16 |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors (BF16) | MIT | Modelo base original de Microsoft |
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B | 262.144 | MLX safetensors 6-bit | MIT | 8,19 GB, 97,21 % top-1 en WikiText-2 |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX safetensors 4-bit | MIT | 6,57 GB, 92,18 % top-1 en WikiText-2 |

No se dispone de comparativas con otros agentes GUI de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como agente que emite acciones estructuradas, puede generar acciones incorrectas o incoherentes con el estado real de la pantalla; se recomienda validación y mecanismos de parada.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto de 262.144 tokens es amplio pero el coste de memoria crece con el historial.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; deben respetarse las condiciones de la licencia del modelo base Qwen3.5-9B y de Microsoft Sico-GUI-9B.
- Caveats para producción: el formato MLX limita el despliegue a entornos Apple Silicon o a conversiones adicionales; la cuantización 8-bit introduce una pequeña degradación (KL de 0,001109 en WikiText-2) que conviene validar en la tarea concreta; el modelo está especializado en Android y no es un asistente generalista.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio Sico (Microsoft): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-8bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
