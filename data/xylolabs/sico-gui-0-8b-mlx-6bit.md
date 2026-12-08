# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal Sico-GUI-0.8B desarrollado por Microsoft Research. El modelo original es un agente de interfaz gráfica (GUI) para Android que observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Esta versión concreta, publicada por Xylolabs, está optimizada para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo base parte de Qwen3.5-0.8B y se ha afinado a lo largo de siete rondas de un proceso de "co-evolución datos-modelo", en el que las trayectorias de interacción del agente alimentan la siguiente iteración de datos de entrenamiento. Con 852.985.920 parámetros y una ventana de contexto de 262.144 tokens, está diseñado para gestionar tareas GUI de múltiples pasos manteniendo el historial completo de la interacción.

La relevancia de esta ficha radica en que combina dos elementos poco habituales: un agente GUI especializado y una cuantización de alta fidelidad (KL de 0.007760 frente a la referencia BF16) que reduce el peso a 0,81 GB, lo que permite desplegarlo en equipos de consumo con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6-bit (esta versión); existen variantes 3-bit, 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que acepta como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. El codificador visual se mantiene en BF16 en esta cuantización, mientras que el resto de pesos se cuantizan a 6 bits mediante una técnica de dos pasadas con OBS completo en la dimensión H y refit de Gauss-Seidel.

El entrenamiento del modelo base se realizó entre septiembre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 1,5 días en total, repartidos en siete rondas de co-evolución datos-modelo. En cada ronda, un modelo más potente explora trayectorias que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, generando nuevas tareas y datos de corrección y cobertura para la siguiente iteración. No se especifica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Interpretación de capturas de pantalla de Android para identificar elementos de interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento de múltiples pasos con resumen de pasos previos incluido en la entrada.
- Soporte de tool calling mediante bloques JSON etiquetados en XML.
- Gestión de tareas GUI de extremo a extremo (end-to-end) de forma autónoma.
- Ventana de contexto de 262.144 tokens para mantener historiales largos de interacción.
- Capacidad multimodal imagen-texto a texto (pipeline image-text-to-text).

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la interfaz emitiendo taps y scrolls, útil para QA automatizado en pipelines de integración continua.
- Asistente de accesibilidad: interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a gestos concretos.
- Automatización de tareas repetitivas en el teléfono: configuración de ajustes, gestión de notificaciones o navegación entre apps mediante instrucciones de texto.
- Agente de atención al cliente en dispositivos móviles: resuelve incidencias guiando al usuario o actuando directamente sobre la app con contexto largo gracias a los 262.144 tokens.
- Extracción de información de pantallas: responde preguntas sobre el contenido visible (acción answer) en lugar de actuar, útil para asistentes de lectura de interfaz.
- Despliegue en local sobre Apple Silicon: al pesar 0,81 GB en formato MLX 6-bit, permite prototipar agentes GUI en un Mac sin GPU dedicada.
- Investigación en agentes GUI: sirve como modelo de referencia pequeño para experimentar con co-evolución datos-modelo y comparar con las variantes 2B, 4B y 9B.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de fidelidad de cuantización frente a la referencia BF16 en GPU completa (control self-KL de 0.000000), no a benchmarks de tareas GUI.

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6-bit | 0,81 GB | 0.007760 | 94,52% | 0.009385 | 0.009140 | 94,66% |
| Xylolabs MLX 3-bit | 0,66 GB | 0.179535 | 78,05% | 0.247400 | 0.187169 | 78,07% |
| Xylolabs MLX 4-bit | 0,70 GB | 0.063494 | 86,38% | 0.086914 | 0.066821 | 86,71% |
| Xylolabs MLX 8-bit | 1,00 GB | 0.001632 | 97,57% | 0.001728 | 0.001879 | 97,46% |

No se han publicado resultados de benchmarks de tareas GUI (AndroidWorld) en la información disponible para esta cuantización concreta.

## Requisitos de hardware

- VRAM/peso en disco: 0,81 GB para los pesos en 6-bit; el codificador visual se mantiene en BF16.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante la librería MLX.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- No está pensado para GPUs NVIDIA/AMD en esta variante; para CUDA habría que usar los pesos originales de microsoft/Sico-GUI-0.8B.
- Opciones de despliegue: runtime MLX (mlx-lm / mlx-vlm) con una versión que soporte microsoft/Sico-GUI-0.8B.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | MIT | MLX safetensors 6-bit | Cuantización para Apple Silicon, KL 0.007760 |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | MIT | safetensors BF16 | Modelo base original, referencia de precisión |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | MIT | MLX safetensors 8-bit | Mayor fidelidad (KL 0.001632) a cambio de 1,00 GB |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | safetensors | Variante mayor de la misma familia |

## Limitaciones y advertencias

- Específico del dominio Android: no está diseñado para otras plataformas ni para tareas de texto general.
- Dependencia del runtime MLX: requiere versiones que soporten el modelo base; no es portable directamente a vLLM, llama.cpp o TGI.
- La cuantización a 6 bits introduce una divergencia medible (KL 0.007760, top-1 94,52%) respecto a BF16; para máxima fidelidad conviene la variante 8-bit o los pesos originales.
- Riesgo de alucinación en la interpretación de pantallas y en la generación de acciones JSON inválidas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen3.5-0.8B y los datos de trayectorias GUI.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- No se han publicado resultados de éxito en AndroidWorld para esta cuantización, por lo que el rendimiento real en tareas GUI no está verificado.

## Enlaces

- [Hugging Face: Xylolabs/Sico-GUI-0.8B-MLX-6bit](https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit)
- [Modelo base: microsoft/Sico-GUI-0.8B](https://huggingface.co/microsoft/Sico-GUI-0.8B)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit)
- [Colección Sico-GUI en Hugging Face](https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4)
- [Paper Sico-GUI](https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf)
- [Repositorio GitHub de Sico](https://github.com/microsoft/Sico)
- [Harness de evolución](https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui)
- [Publicación de Microsoft Research sobre agentic evolution](https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/)
- [AndroidWorld](https://github.com/google-research/android_world)
- [Modelo base Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
