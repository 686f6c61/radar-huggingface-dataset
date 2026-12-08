# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una cuantización en 6 bits del modelo multimodal Sico-GUI-2B de Microsoft Research, convertida al formato MLX para su ejecución eficiente en hardware Apple Silicon. El modelo original es un agente de interfaz gráfica (GUI) especializado en Android: recibe la tarea del usuario en texto, una captura de pantalla del dispositivo y resúmenes de pasos anteriores, y emite un bloque de razonamiento seguido de una acción estructurada en JSON (tap, type, scroll, navigate, answer) etiquetada en XML.

El modelo base parte de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de "co-evolución datos-modelo", un bucle cerrado en el que las trayectorias de interacción del agente alimentan la siguiente generación de datos de entrenamiento. Con 2.213.241.664 parámetros y una ventana de contexto de 262.144 tokens, está diseñado para completar tareas de automatización móvil de extremo a extremo.

Esta versión MLX de 6 bits (2,19 GB) está pensada para desarrolladores que quieran desplegar el agente en Macs con chip Apple Silicon sin renunciar a una fidelidad alta respecto al modelo BF16 de referencia: mantiene un top-1 del 95,31% en WikiText-2 y una divergencia KL de 0,005921 frente al original en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (esta versión); el autor publica también 3, 4 y 8 bits en MLX |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantización de 6 bits con encoder de visión en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa tres entradas: la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos. La salida se estructura en dos bloques: un bloque de razonamiento con resumen del paso, seguido de una llamada a herramienta con la acción en JSON etiquetada en XML. El encoder de visión se mantiene en BF16 en esta cuantización, mientras que el resto de pesos se comprime a 6 bits mediante una técnica de cuantización post-entrenamiento con ajuste OBS (Optimal Brain Surgeon) de dos pasadas y refit Gauss-Seidel.

El entrenamiento del modelo base se realizó entre octubre y diciembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,2 días en total, repartidos en siete rondas de co-evolución datos-modelo. En cada ronda, un modelo más fuerte explora nuevas trayectorias que enriquecen el Grafo de Máquina de Estados (SMG) de cada aplicación, generando tareas de corrección y cobertura que alimentan la siguiente iteración. El resultado es un agente especializado en AndroidWorld, no un modelo de propósito general.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Generación de acciones estructuradas: tap, type, scroll, navigate y answer, en formato JSON con etiquetas XML.
- Razonamiento multi-paso con resumen de pasos anteriores para mantener el contexto de la tarea.
- Soporte de tool calling mediante el bloque de llamada a herramienta que emite el modelo.
- Automatización de tareas de extremo a extremo en aplicaciones Android.
- Capacidad multimodal imagen-texto a texto (pipeline image-text-to-text).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede actuar como agente que navega por una app siguiendo un guion de prueba, emitiendo taps y scrolls sobre las capturas de pantalla, lo que permite validar flujos de usuario de forma automatizada.
- Asistente de accesibilidad móvil: un usuario con dificultades motoras describe una tarea y el agente ejecuta los pasos sobre la pantalla, aprovechando la ventana de 262.144 tokens para mantener el historial completo de la sesión.
- RPA móvil en empresas: sustituir scripts frágiles basados en coordenadas por un agente que interpreta la pantalla y decide la acción, integrándolo en pipelines de automatización de back-office.
- Extracción de datos de aplicaciones sin API: el agente navega por la app, lee la información visible en las capturas y la devuelve estructurada mediante la acción answer.
- Generación de datos de entrenamiento para agentes GUI: las trayectorias producidas por el modelo pueden reutilizarse para ampliar el Grafo de Máquina de Estados de nuevas apps, siguiendo el enfoque de co-evolución del proyecto Sico.
- Despliegue local en Mac para investigación: gracias a la cuantización MLX de 6 bits (2,19 GB), un investigador puede ejecutar el agente en un MacBook con Apple Silicon para experimentar con prompts y flujos sin depender de GPUs en la nube.
- Evaluación comparativa de agentes GUI: servir como referencia ligera en benchmarks tipo AndroidWorld dentro de un entorno de desarrollo local.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al modelo BF16 de referencia (auto-KL de control 0,000000):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 2,19 GB | 0,005921 | 95,31% | 0,006376 | 0,006089 | 95,29% |
| Xylolabs MLX 4bit | 1,88 GB | 0,044413 | 88,77% | 0,064657 | 0,045332 | 89,16% |
| Xylolabs MLX 3bit | 1,75 GB | 0,135475 | 81,45% | 0,194375 | 0,135396 | 81,19% |
| Xylolabs MLX 8bit | 2,66 GB | 0,001369 | 97,77% | 0,001343 | 0,001313 | 97,94% |

No se han publicado en la información disponible resultados de benchmarks de tarea (como la tasa de éxito en AndroidWorld) para esta cuantización concreta; la model card del modelo base menciona evaluación en AndroidWorld sobre 116 tareas, pero el dato numérico queda truncado en la información proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 2,2 GB para los pesos en 6 bits, más overhead de activaciones y del encoder de visión en BF16; en la práctica, entre 4 y 6 GB de memoria unificada para inferencia cómoda.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX.
- Cabe en GPUs de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; no está pensado para GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: runtime MLX (`mlx-lm` o el runtime que soporte `microsoft/Sico-GUI-2B`), según indica la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B-MLX-6bit | 2,2 B | 262.144 | MLX safetensors 6 bits | MIT | Hugging Face (65 descargas) |
| Sico-GUI-2B (original) | 2 B | 262.144 | safetensors BF16 | MIT | Hugging Face (Microsoft) |
| Sico-GUI-0.8B | 0,8 B | No disponible | safetensors | MIT | Hugging Face (Microsoft) |
| Sico-GUI-4B | 4 B | No disponible | safetensors | MIT | Hugging Face (Microsoft) |

La comparación más directa es con las otras cuantizaciones del mismo autor (3, 4 y 8 bits), cuyos datos de fidelidad se recogen en la tabla de benchmarks. Frente al modelo original, esta versión sacrifica un 4,7% de top-1 en WikiText-2 a cambio de reducir el tamaño de 2,2 GB en BF16 a 2,19 GB en 6 bits, con la ventaja de ejecutarse en MLX.

## Limitaciones y advertencias

- Es un modelo especializado en GUI de Android: no es un asistente general y su rendimiento fuera de tareas de automatización móvil será limitado.
- La cuantización a 6 bits introduce una divergencia medible (KL de 0,005921 en WikiText-2) respecto al BF16; para tareas sensibles a la precisión conviene evaluar la versión de 8 bits.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la generación de acciones: una acción incorrecta puede tener efectos reales en el dispositivo.
- Solo funciona con el runtime MLX; no es portable a vLLM, llama.cpp ni TGI sin reconversión.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El modelo base se entrenó con datos de interacción generados por agentes; pueden existir sesgos derivados de las aplicaciones y tareas cubiertas en el Grafo de Máquina de Estados.
- Fecha de creación del repositorio (2026-12-05) muy reciente: ecosistema y documentación aún escasos, con solo 65 descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Cuantización MLX 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Cuantización MLX 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Cuantización MLX 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Código del harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research sobre evolución agéntica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmark AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
