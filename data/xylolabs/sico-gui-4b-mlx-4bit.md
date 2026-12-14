# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen
Sico-GUI-4B-MLX-4bit es la versión cuantizada a 4 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-4B, un agente GUI para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante concreta la mantiene el usuario Xylolabs y está pensada para su uso con las librerías mlx-lm y mlx-vlm en hardware Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local del agente original: reduce el peso de los pesos a aproximadamente 3,25 GB manteniendo el codificador visual en BF16, lo que permite ejecutar un agente GUI multimodal de 4B parámetros en equipos con memoria unificada moderada. La cuantización se realizó con el método OBS y el autor publica métricas de divergencia KL frente al modelo BF16.

El modelo base se entrenó mediante un bucle de co-evolución datos-modelo a lo largo de siete rondas, partiendo de Qwen3.5-4B, y está liberado bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de automatización de dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-4B |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit (esta variante); el autor publica también variantes MLX de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantización 4-bit con codificador visual en BF16 |

## Arquitectura y entrenamiento
El modelo base es un LM multimodal decoder-only que combina un codificador visual con un transformer de lenguaje derivado de Qwen3.5-4B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos anteriores, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El contexto declarado alcanza 262.144 tokens.

El entrenamiento del modelo original se realizó entre octubre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,4 días en total, repartidos en siete rondas de co-evolución datos-modelo. En cada ronda, un modelo más fuerte explora el entorno y genera trayectorias que enriquecen el grafo de máquina de estados (SMG) de cada aplicación; a partir de ahí se generan tareas de corrección y cobertura y datos sintéticos de capacidad que alimentan la siguiente ronda de ajuste fino. Esta variante MLX 4-bit se obtuvo mediante cuantización OBS de los pesos publicados, manteniendo el codificador visual en BF16.

## Capacidades
- Percepción visual de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer.
- Llamada a herramientas mediante bloques JSON etiquetados en XML, apta para orquestadores de agentes.
- Razonamiento multi-paso con resúmenes de pasos previos para mantener el estado de la tarea.
- Ejecución de tareas GUI de extremo a extremo en aplicaciones Android.
- Generación de un bloque de razonamiento explícito antes de cada acción (modo de razonamiento).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Automatización de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la interfaz emitiendo taps y scrolls sobre capturas, útil para generar pruebas de regresión exploratorias en CI/CD.
- Asistente de accesibilidad en dispositivos móviles: dado su contexto de 262.144 tokens y su capacidad de razonar sobre capturas, puede guiar a usuarios con dificultades motoras paso a paso.
- Automatización de tareas repetitivas en el teléfono (configuración, navegación entre menús, rellenado de formularios) mediante acciones estructuradas verificables.
- Investigación en agentes GUI: al ser una variante local de 4 bits, permite iterar sobre políticas de agente y prompts sin depender de infraestructura en la nube.
- Generación de datos de trayectorias para entrenamiento: el modelo puede ejecutar tareas y producir trazas que alimenten bucles de co-evolución datos-modelo similares a los del proyecto original.
- Despliegue en portátiles Apple Silicon para demos y prototipos: el tamaño de 3,25 GB y el soporte de mlx-vlm permiten ejecutar el agente en memoria unificada de equipos de gama alta.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de 4 bits frente a 3, 6 y 8 bits en tareas de agente GUI.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| Xylolabs MLX 3-bit | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| Xylolabs MLX 6-bit | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| Xylolabs MLX 8-bit | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

Del modelo base se conoce el resultado en AndroidWorld (116 tareas), aunque la información proporcionada solo incluye la fila de Sico-GUI-0.8B (12,4% base frente a 29,0% con Sico-GUI). No se han publicado en la información disponible los resultados de AndroidWorld para la variante de 4B ni para esta cuantización concreta.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio ocupa 3,3 GB y el archivo cuantizado 4-bit pesa 3,25 GB; se necesita margen adicional para el codificador visual en BF16, el contexto y los estados de activación.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada); las métricas del autor se midieron en NVIDIA H200 mediante mlx-lm, pero el despliegue típico es en Mac.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (orientativamente 8 GB o más, sin dato oficial confirmado).
- Opciones de despliegue: mlx-lm y mlx-vlm; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B-MLX-4bit (esta ficha) | 4B | 262.144 | MLX 4-bit | MIT | Hugging Face |
| microsoft/Sico-GUI-4B (base) | 4B | 262.144 | safetensors BF16 | MIT | Hugging Face |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262.144 | MLX 8-bit | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | no disponible | safetensors | MIT | Hugging Face |

Las alternativas de la misma familia (0.8B, 2B y 9B) se anuncian en la model card, pero no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias
- El modelo está especializado en GUI de Android; su rendimiento fuera de ese dominio no está documentado.
- La cuantización 4-bit introduce divergencia respecto a BF16 (KL de 0,040 en WikiText-2 y top-1 del 90,58%), lo que puede degradar decisiones de agente en tareas sensibles.
- No se dispone de resultados de AndroidWorld para esta variante cuantizada, por lo que el impacto real en éxito de tareas es desconocido.
- Riesgo de alucinación en la interpretación de capturas y en la selección de acciones; conviene validar las acciones antes de ejecutarlas en dispositivos reales.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- Aunque la licencia es MIT, deben respetarse las condiciones del modelo base y de los datos de entrenamiento originales.
- El formato MLX limita el despliegue a entornos Apple Silicon y a las librerías mlx-lm/mlx-vlm.

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Código del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicación de Microsoft Research sobre evolución agéntica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
