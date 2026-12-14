# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs para su uso con las librerías `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo original es un agente de interfaz gráfica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico, que explora un bucle cerrado de co-evolución datos-modelo: las interacciones del modelo generan nuevos datos de entrenamiento que, a su vez, refinan el modelo en la siguiente ronda. Sico-GUI-2B parte de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de este proceso.

El modelo observa la pantalla del teléfono mediante capturas (screenshots) y emite acciones estructuradas —tap, type, scroll, navigate, answer— para completar tareas de extremo a extremo. Cuenta con una ventana de contexto de 262.144 tokens, lo que permite mantener el historial completo de pasos de una tarea GUI compleja. La familia Sico-GUI se publica en cuatro tamaños (0.8B, 2B, 4B y 9B) bajo licencia MIT.

Esta versión concreta de Xylolabs cuantiza los pesos del transformer a 8 bits mediante OBS (Optimal Brain Surgeon), manteniendo el codificador visual en BF16. El resultado es un repositorio de 2,66 GB que preserva una fidelidad muy alta respecto al modelo original: 97,77 % de acuerdo top-1 en WikiText-2 y 97,94 % en datos de chat, según las mediciones del autor. Es relevante para desarrolladores que quieran ejecutar un agente GUI multimodal en un Mac con memoria unificada sin renunciar prácticamente a calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-2B |
| Parametros totales | 2B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX, OBS); el codificador visual permanece en BF16. Existen variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8-bit); librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un LM multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Deriva de Qwen3.5-2B y se ha afinado durante siete rondas de co-evolución datos-modelo entre octubre y diciembre de 2026, con un coste total de 3,2 días en 8 × NVIDIA H20.

Cada ronda combina dos procesos acoplados: por un lado, un modelo más fuerte explora la aplicación, recoge trayectorias y extrae ejemplos de entrenamiento; por otro, esas trayectorias actualizan el State Machine Graph (SMG) de cada aplicación, lo que genera tareas de corrección y cobertura y datos sintéticos de capacidad para la siguiente ronda. Esta versión de Xylolabs aplica cuantización OBS de 8 bits sobre los pesos del transformer, dejando el codificador visual en BF16 para no degradar la percepción de la pantalla.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos y bloque de pensamiento previo a la acción.
- Llamada a herramientas mediante bloques JSON etiquetados en XML (formato de tool calling específico del proyecto).
- Ejecución de tareas GUI de extremo a extremo de forma autónoma.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo taps y scrolls sobre capturas reales, útil para generar tests de regresión exploratorios sin escribir scripts manuales.
- Asistente de accesibilidad en el teléfono: dado que interpreta la pantalla y ejecuta acciones, puede ayudar a usuarios con dificultades motoras a completar tareas como navegar menús o rellenar formularios.
- Agente de atención al cliente dentro de apps móviles: con 262.144 tokens de contexto puede mantener el historial de una sesión larga y resumir pasos previos para decidir la siguiente acción.
- Investigación en agentes GUI: sirve como modelo base económico (2B) para experimentar con bucles de co-evolución datos-modelo y comparar con los tamaños 0.8B, 4B y 9B de la misma familia.
- Extracción de información de pantallas: el modelo puede responder preguntas sobre el contenido visible de una app (acción answer) para pipelines de scraping estructurado en dispositivos móviles.
- Prototipado local en Mac: gracias a la cuantización MLX de 8 bits (2,66 GB), permite iterar sobre un agente GUI multimodal en un portátil Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación del modelo base en AndroidWorld (116 tareas), tasa de éxito en porcentaje (media de tres ejecuciones):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

Fidelidad de la cuantización 8-bit MLX respecto a BF16 (medida por Xylolabs en NVIDIA H200 con `mlx-lm`):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 97,94 % | 0,001313 | 97,94 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 95,29 % | 0,006089 | 95,29 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 89,16 % | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 81,19 % | 0,135396 | 81,19 % |

No se han publicado en la información disponible resultados de benchmarks del modelo 2B concreto ni comparaciones con otros agentes GUI.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,66 GB en disco; en memoria unificada de Apple Silicon se necesita al menos esa cifra más el espacio para el contexto y el codificador visual en BF16.
- Hardware objetivo: Apple Silicon (serie M) mediante MLX; el autor midió la fidelidad en NVIDIA H200 con `mlx-lm`, pero el despliegue práctico es en Mac.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más; en GPU NVIDIA consumer requeriría conversión a otro formato (GGUF, por ejemplo), no incluida en este repositorio.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-8bit`). Para otros entornos habría que reconvertir desde el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 | MLX 8-bit | MIT | Esta ficha; agente GUI Android |
| microsoft/Sico-GUI-2B | 2B | 262.144 | safetensors BF16 | MIT | Modelo base original |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | safetensors | MIT | 29,0 % en AndroidWorld |
| microsoft/Sico-GUI-4B | 4B | no disponible | safetensors | MIT | Misma familia, mayor tamaño |
| microsoft/Sico-GUI-9B | 9B | no disponible | safetensors | MIT | Misma familia, mayor tamaño |

No se dispone de datos de benchmarks de los tamaños 2B, 4B y 9B en la información proporcionada, por lo que la comparación de rendimiento entre ellos no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (texto general, código, matemáticas) no está validado.
- Riesgo de alucinación en la interpretación de capturas: puede emitir acciones sobre elementos que no existen o malinterpretar el estado de la pantalla.
- La cuantización de 8 bits introduce una divergencia pequeña pero no nula respecto a BF16 (KL de 0,001369 en WikiText-2); para tareas críticas conviene validar contra el modelo original.
- El formato de salida es específico del proyecto (bloque de razonamiento más acción JSON etiquetada en XML); no es un tool calling estándar y requiere un parser adaptado.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B del que deriva.
- Solo se distribuye en formato MLX; no hay GGUF ni safetensors estándar en este repositorio, lo que limita el despliegue en GPUs NVIDIA sin reconversión.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI (colección): https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Modelo base de la familia: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
