# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantización en 6 bits del modelo multimodal Sico-GUI-0.8B de Microsoft Sico, publicada por Xylolabs en formato MLX para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo base es un agente GUI para Android de 0,8B parámetros, derivado de Qwen3.5-0.8B mediante siete rondas de co-evolución datos-modelo, que observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

La relevancia de esta variante concreta es práctica: permite ejecutar un agente visual de 0,8B con 262.144 tokens de contexto en un Mac con memoria unificada, reduciendo el peso del repositorio a 0,8 GB frente a los pesos BF16 originales. La cuantización se realizó con OBS (dequantizando los pesos MLX al modelo PyTorch para medir la deriva frente a BF16) y mantiene el codificador visual en BF16, lo que preserva la calidad de la percepción de pantalla.

El modelo se publica bajo licencia MIT, con 241 descargas y sin likes en el momento de la consulta, y está pensado para prototipado de agentes móviles y automatización de flujos en Android desde entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), fine-tune de Qwen3.5-0.8B |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX, cuantización OBS); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 0,8 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-0.8B es un LM multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Se entrenó entre septiembre y noviembre de 2026 sobre 8 × NVIDIA H20 durante 1,5 días repartidos en siete rondas de co-evolución datos-modelo: un modelo más fuerte explora trayectorias, estas enriquecen el State Machine Graph (SMG) de cada aplicación y generan tareas de corrección y cobertura que alimentan la siguiente ronda de fine-tuning. No se especifica en la información disponible si hubo RLHF o DPO.

La variante MLX-6bit aplica cuantización de 6 bits a los pesos de texto con el método OBS de Xylolabs, dejando el codificador visual en BF16. Los pesos se validaron dequantizándolos al modelo PyTorch original sobre NVIDIA H200 y midiendo la divergencia KL y el acuerdo top-1 frente a BF16 en WikiText-2, chat en texto plano sin plantilla de chat y texto reservado (held-out). No se indica el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Comprensión de capturas de pantalla de Android junto con instrucciones en lenguaje natural.
- Generación de acciones estructuradas de UI: tap, type, scroll, navigate y answer, en un bloque de llamada a herramienta con JSON etiquetado en XML.
- Razonamiento explícito por paso: emite un bloque de razonamiento y resumen antes de la acción.
- Ejecución de tareas de extremo a extremo en múltiples pasos sobre aplicaciones Android.
- Soporte de tool calling mediante el formato de acción JSON del propio modelo.
- Contexto largo de 262.144 tokens, suficiente para acumular capturas y resúmenes de pasos de tareas prolongadas.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- No se documentan capacidades de audio ni idiomas soportados en la información disponible.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo recibe la captura actual y el estado de la prueba, y emite la siguiente acción de UI, permitiendo recorrer flujos de regresión sin scripts frágiles basados en coordenadas fijas.
- Asistente personal en dispositivo: con 0,8B parámetros y ejecución local en MLX, puede interpretar una orden como "reserva una mesa" y descomponerla en acciones sobre la app correspondiente sin enviar capturas a la nube.
- Prototipado de agentes GUI en Mac: desarrolladores que investigan agentes visuales pueden ejecutar el modelo con `mlx-vlm` en un portátil Apple Silicon y validar ideas de razonamiento multi-paso antes de escalar a modelos de 2B, 4B o 9B.
- Generación de datos de entrenamiento: el modelo puede actuar como agente explorador que produce trayectorias sobre apps, útiles para alimentar el bucle de co-evolución datos-modelo del proyecto Sico.
- Extracción de información de pantallas: ante una captura de una app (por ejemplo, un listado de pedidos), el modelo puede emitir una acción `answer` con el resumen solicitado, sirviendo como capa de lectura estructurada de interfaces.
- Automatización de tareas repetitivas de móvil en entornos controlados: rellenar formularios, navegar menús o cambiar ajustes mediante secuencias de `tap` y `type` generadas dinámicamente según el estado visual de la pantalla.
- Evaluación comparativa de cuantizaciones: este checkpoint de 6 bits sirve para medir en un Mac real la degradación de un agente visual respecto a BF16, con las métricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantización frente a BF16 (no a tasas de éxito en tareas Android). Se midieron dequantizando los pesos MLX al modelo PyTorch sobre NVIDIA H200.

| Variante | Tamaño | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| **Xylolabs 6bit** | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

La columna "Ans7" aparece vacía ("-") en todas las filas. La model card menciona evaluación en AndroidWorld del modelo base, pero el texto disponible está truncado y no incluye cifras. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 0,8 GB en 6 bits; el autor no infiere VRAM a partir del recuento de parámetros, por lo que el pico real de inferencia (con contexto de 262.144 tokens y codificador visual en BF16) no está disponible.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M); la validación de precisión se hizo en NVIDIA H200 y el entrenamiento del base en 8 × NVIDIA H20.
- Cabe en equipos consumer Apple Silicon: sí, el tamaño de pesos (0,8 GB) es compatible con cualquier Mac con memoria unificada de 8 GB o superior, condicionado al uso de contexto largo.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (`mlx_lm.generate --model Xylolabs/Sico-GUI-0.8B-MLX-6bit --prompt "Hello"`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | 6 bits MLX | MIT | Hugging Face (241 descargas) |
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | 0,8B | 262.144 | 8 bits MLX (1,00 GB) | MIT | Hugging Face |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | 0,8B | 262.144 | 4 bits MLX (0,70 GB) | MIT | Hugging Face |
| microsoft/Sico-GUI-0.8B | 0,8B | 262.144 | BF16 | MIT | Hugging Face |

Frente a las variantes de 8 y 4 bits, la de 6 bits ofrece un compromiso intermedio: 94,5% de acuerdo top-1 en WikiText-2 frente a 97,6% (8-bit) y 86,4% (4-bit), con un tamaño de 0,81 GB frente a 1,00 GB y 0,70 GB. Frente al modelo base BF16, reduce el tamaño del repositorio con una divergencia KL de 0,0078 en WikiText-2. No se dispone de comparativas publicadas con otros agentes GUI de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-0.8B hereda los sesgos del modelo base.
- Riesgo de alucinación: un agente que emite acciones de UI puede generar taps o textos incorrectos ante pantallas no vistas durante el entrenamiento; la información no cuantifica este riesgo.
- Idiomas: no se especifican los idiomas soportados, por lo que la cobertura multilingüe no está garantizada.
- Licencia: MIT, sin restricción documentada para uso comercial, aunque se recomienda revisar el `LICENSE` del repositorio y las condiciones del modelo base.
- Compatibilidad: los pesos son exclusivamente MLX; para servidores Linux con GPU NVIDIA hay que usar el modelo BF16 original o cuantizaciones en otro formato.
- Calidad de cuantización: la variante de 6 bits degrada la fidelidad frente a BF16 (94,52% de top-1 en WikiText-2 frente al 100% de referencia); en tareas de agente con acciones discretas, un 5% de divergencia por token puede acumularse a lo largo de una trayectoria.
- Contexto: aunque la ventana es de 262.144 tokens, el coste de memoria de atención y la acumulación de capturas en tareas largas no están medidos en la información disponible.
- Entrenamiento limitado: el base se entrenó solo 1,5 días en 8 × H20 en siete rondas, lo que puede limitar la cobertura de aplicaciones Android.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-mlx-6bit/
- Neywa-Labs/mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness de entrenamiento: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico (Microsoft): https://github.com/microsoft/Sico
- Publicación de Microsoft Research sobre agente co-evolutivo: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmark AndroidWorld (citado en la model card): https://github.com/google-research/android_world
