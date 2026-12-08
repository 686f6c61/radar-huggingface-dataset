# Xylolabs/Sico-GUI-0.8B-MLX-3bit

## Resumen

Sico-GUI-0.8B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal Sico-GUI-0.8B, desarrollado originalmente por Microsoft Sico. El modelo base es un agente de interfaz gráfica (GUI) para Android que observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta versión concreta la publica Xylolabs, que aplica una técnica de cuantización propia (encoder de visión en BF16 más refit OBS y Gauss-Seidel de dos pasadas) para reducir el peso del repositorio a 0,66 GB.

El modelo base parte de Qwen3.5-0.8B y se ha afinado a lo largo de siete rondas de un proceso de coevolución datos-modelo, en el que las interacciones del agente alimentan la siguiente generación de datos de entrenamiento. Con 852.985.920 parámetros totales y una longitud de contexto de 262.144 tokens, está pensado para ejecutarse en entornos con recursos limitados, incluyendo hardware de Apple mediante MLX. La relevancia de esta variante radica en que permite desplegar un agente GUI multimodal en dispositivos con poca memoria, a costa de una pérdida de fidelidad respecto al modelo de referencia en BF16.

La licencia es MIT tanto para el modelo base como para esta cuantización, lo que facilita su uso comercial. El pipeline declarado es image-text-to-text y la librería es MLX, por lo que el destino natural de ejecución son equipos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), base Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX), encoder de visión en BF16; existen variantes 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 0,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Deriva de Qwen3.5-0.8B y se afinó entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 días en total a lo largo de siete rondas de coevolución datos-modelo: en cada ronda un modelo más fuerte explora trayectorias, se actualiza el grafo de máquina de estados (SMG) de cada aplicación y se generan tareas de corrección y cobertura que alimentan la siguiente iteración.

Esta variante concreta aplica cuantización de 3 bits con el encoder de visión mantenido en BF16, junto con un refit OBS y Gauss-Seidel de dos pasadas. Según la model card, las métricas se miden contra la referencia completa en BF16 de GPU (control de auto-KL de 0,000000). No se detalla la composición exacta del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Percepción visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generación de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con bloque de razonamiento y resumen de cada paso antes de la acción.
- Soporte de tool calling / function calling mediante el bloque de llamada a herramienta.
- Comportamiento de agente autónomo orientado a completar tareas de extremo a extremo en aplicaciones Android.
- Gestión de contexto largo gracias a una ventana de 262.144 tokens, útil para historiales de pasos y resúmenes acumulados.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aceptación en Android: el modelo puede recorrer flujos de la aplicación emitiendo taps y entradas de texto sobre capturas reales, integrándose en pipelines de CI para validar regresiones de interfaz sin scripts frágiles.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural en secuencias de acciones sobre la pantalla para usuarios con dificultades motoras, aprovechando el contexto largo para mantener el estado de la tarea entre pasos.
- Automatización de tareas repetitivas en el teléfono: rellenar formularios, navegar menús de configuración o gestionar notificaciones mediante acciones estructuradas verificables.
- Agente embebido en dispositivos Apple Silicon: al estar en formato MLX y ocupar 0,66 GB, puede ejecutarse en portátiles Mac para prototipado y demos locales de agentes GUI sin depender de la nube.
- Generación de datos de entrenamiento para agentes GUI: usar el modelo para explorar aplicaciones y producir trayectorias que alimenten procesos de coevolución datos-modelo similares a los del proyecto Sico.
- Investigación en agentes multimodales con recursos limitados: servir como referencia ligera para experimentos de razonamiento multi-paso y tool calling sobre interfaces gráficas en entornos de laboratorio con presupuesto de memoria reducido.
- Asistencia remota y soporte técnico guiado: el agente puede interpretar la pantalla del usuario y proponer o ejecutar pasos concretos para resolver incidencias en aplicaciones Android.

## Benchmarks y rendimiento

La model card de la cuantización incluye métricas de fidelidad respecto a la referencia BF16 en GPU (divergencia KL y acuerdo top-1), no benchmarks de tarea como AndroidWorld para esta variante concreta.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

No se han publicado resultados de benchmarks de tarea (por ejemplo, tasa de éxito en AndroidWorld) para esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,66 GB en 3 bits; con overhead de runtime MLX se puede estimar en torno a 1-1,5 GB de memoria unificada, aunque no se proporciona una cifra oficial.
- GPU recomendadas: al ser formato MLX, el destino principal son chips Apple Silicon (series M1, M2, M3, M4 y superiores); el modelo base se entrenó en NVIDIA H20, pero esta cuantización no está pensada para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 8 GB o más; en el ecosistema NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: runtime MLX (librería `mlx`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-3bit | 0,85B | 262.144 | MLX safetensors 3-bit | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,85B (aprox.) | 262.144 | MLX safetensors 4-bit | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | safetensors BF16 | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | no disponible | safetensors | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a la familia Sico-GUI; no se dispone de datos de rendimiento de tarea para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada la fidelidad respecto al BF16: el acuerdo top-1 cae al 78,05% en WikiText-2 y la KL en chat sube a 0,247400, frente al 97,57% y 0,001728 del 8-bit. Para tareas de agente donde un paso erróneo rompe el flujo, esto puede ser crítico.
- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (texto general, código, matemáticas) no está validado y probablemente sea deficiente.
- Riesgo de alucinación en la interpretación de capturas y en la selección de acciones: puede emitir coordenadas o elementos inexistentes.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Idiomas soportados no disponibles; el rendimiento multilingüe es incierto.
- Requiere un runtime MLX compatible con el modelo base; no hay garantía de funcionamiento en otros stacks de inferencia.
- Aunque la licencia MIT permite uso comercial, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de desplegar en producción.
- El modelo tiene 62 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Código del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación de Microsoft Research sobre evolución agéntica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md de la cuantización: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit/blob/main/BENCHMARKS.md
