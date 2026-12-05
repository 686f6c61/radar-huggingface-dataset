# Xylolabs/Sico-GUI-4B-MLX-8bit

## Resumen

Sico-GUI-4B-MLX-8bit es una versión cuantizada a 8 bits, en formato MLX, del modelo multimodal Sico-GUI-4B desarrollado por Microsoft Sico. El modelo original es un agente de interfaz gráfica (GUI) para Android que observa la pantalla del teléfono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta conversión, publicada por Xylolabs, permite ejecutar el modelo en hardware Apple Silicon mediante el framework MLX, manteniendo el codificador visual en BF16 y aplicando cuantización de 8 bits al resto de pesos.

El modelo base se construye sobre Qwen3.5-4B mediante un proceso de co-evolución datos-modelo en siete rondas, en el que las trayectorias de interacción del agente alimentan la generación de nuevos datos de entrenamiento. Con 4.539.265.536 parámetros y una ventana de contexto de 262.144 tokens, está diseñado específicamente para automatización de tareas móviles, no como un modelo de propósito general.

La relevancia de esta ficha radica en que combina un agente GUI especializado con un formato de despliegue eficiente para equipos Apple, algo poco habitual en el ecosistema de agentes multimodales. La cuantización a 8 bits reporta una divergencia KL de 0,001266 frente a la referencia BF16, con un 98,14% de acuerdo top-1, lo que la sitúa como una opción viable para producción en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | 8 bits (esta versión); el autor publica también 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), codificador visual en BF16 |
| Tamaño del repositorio | 5,2 GB (pesos 8 bits: 5,14 GB) |
| Modelo base | microsoft/Sico-GUI-4B (a su vez fine-tune de Qwen/Qwen3.5-4B) |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Fecha de publicación | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El codificador visual procesa las capturas de pantalla de Android, mientras que el decodificador de lenguaje, heredado de Qwen3.5-4B, genera las acciones.

El entrenamiento del modelo base se realizó entre octubre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,4 días en total, distribuidos en siete rondas de co-evolución datos-modelo. En cada ronda, un modelo más fuerte explora el entorno, produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación y generan nuevas tareas y datos de entrenamiento. Esta conversión de Xylolabs aplica cuantización de 8 bits con una técnica de 2-pass full-H OBS y refit Gauss-Seidel, manteniendo el codificador visual en BF16. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multimodal: interpreta capturas de pantalla y las combina con el texto de la tarea y el historial de pasos.
- Razonamiento multi-paso con resumen de estado: produce un bloque de razonamiento y un resumen del paso antes de cada acción.
- Llamada a herramientas (tool calling) mediante el bloque de acción JSON, integrable en un harness de agente.
- Ejecución de tareas de extremo a extremo en aplicaciones Android dentro de un bucle de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni modos de pensamiento extendido más allá del bloque de razonamiento descrito.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo acciones estructuradas y verificar el estado mediante capturas, integrándose en pipelines de QA para regresión visual y funcional.
- Asistentes de accesibilidad: un agente que interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, aprovechando la ventana de 262.144 tokens para mantener el contexto de tareas largas.
- Automatización de tareas repetitivas en el móvil: rellenar formularios, navegar menús de configuración o gestionar notificaciones mediante instrucciones en lenguaje natural.
- Investigación en agentes GUI: servir como referencia ejecutable en Apple Silicon para reproducir experimentos de AndroidWorld sin depender de GPUs NVIDIA.
- Prototipado local de agentes móviles: desarrolladores con Mac pueden validar bucles de agente y prompts antes de desplegar en infraestructura GPU, gracias al formato MLX y a la licencia MIT.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias etiquetadas que alimenten procesos de co-evolución datos-modelo o fine-tuning posterior.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas por el autor permiten estudiar el impacto de la cuantización en tareas de agente.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 en GPU completa, no resultados de tareas de agente para esta conversión concreta:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| 4 bits | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| 6 bits | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| 8 bits | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

Para el modelo base, la model card reporta la tasa de éxito en AndroidWorld (116 tareas), media de tres ejecuciones:

| Modelo | Qwen3.5 (base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks de tareas de agente para esta conversión MLX de 8 bits en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 5,2 GB para los pesos en 8 bits más overhead del runtime y del codificador visual en BF16; en la práctica se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El tamaño de 5,14 GB cabe en cualquier Mac con 16 GB o más.
- GPUs NVIDIA: esta conversión es específica de MLX; para CUDA habría que usar los pesos originales de microsoft/Sico-GUI-4B en BF16 con vLLM 0.24.0 y Transformers 5.12.1.
- Despliegue: runtime MLX con soporte para la arquitectura de microsoft/Sico-GUI-4B; el modelo base documenta vLLM como opción de referencia en GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-4B-MLX-8bit (esta ficha) | 4,5B | 262.144 | no disponible para la conversión (base: 54,3) | MIT | Hugging Face, formato MLX |
| Sico-GUI-4B (original) | 4B | 262.144 | 54,3 | MIT | Hugging Face, BF16 |
| Sico-GUI-9B | 9B | no disponible | 61,5 | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 | MIT | Hugging Face |

No se dispone de datos de otros agentes GUI comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para agentes GUI en Android; su rendimiento en tareas generales de texto, código o matemáticas no está documentado y probablemente sea inferior al de Qwen3.5-4B sin fine-tuning.
- Dependencia del harness: las acciones se emiten como JSON etiquetado en XML y requieren un entorno de ejecución compatible; no es un modelo de chat convencional.
- Riesgo de alucinación de acciones: puede emitir taps o tipos sobre elementos inexistentes o desactualizados si la captura no refleja el estado real.
- Idiomas: no se especifican los idiomas soportados; la cobertura multilingüe es incierta.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-4B y los datos de entrenamiento pueden tener condiciones adicionales que conviene verificar.
- La cuantización a 8 bits introduce una divergencia KL de 0,001266 y un 98,14% de acuerdo top-1; para tareas de agente con pasos encadenados, los errores pueden acumularse.
- Sin métricas de agente para esta conversión: no hay resultados de AndroidWorld publicados para la versión MLX, por lo que el rendimiento real en tareas puede diferir del modelo BF16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-4B (modelo origen): https://huggingface.co/Qwen/Qwen3.5-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de evaluación: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
