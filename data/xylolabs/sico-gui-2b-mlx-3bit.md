# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen

Sico-GUI-2B-MLX-3bit es una cuantización en 3 bits del modelo multimodal Sico-GUI-2B de Microsoft, publicada por Xylolabs para su uso con la librería MLX en hardware Apple. El modelo original es un agente GUI para Android que observa la pantalla del dispositivo mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autónoma. Está construido sobre Qwen3.5-2B y ha sido ajustado a lo largo de siete rondas de co-evolución datos-modelo.

La relevancia de esta variante concreta reside en su tamaño reducido (1,75 GB en disco) y su formato MLX, que permite ejecutar un agente visual de 2B parámetros en equipos con Apple Silicon sin necesidad de GPU dedicada. La cuantización se realizó con el método OBS, manteniendo el codificador visual en BF16 para preservar la calidad de la percepción de la pantalla.

El modelo conserva la ventana de contexto de 262.144 tokens del modelo base, lo que permite mantener el historial completo de interacciones de una tarea GUI prolongada. La licencia MIT facilita su integración en proyectos comerciales y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 2B (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX, cuantización OBS); codificador visual en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo multimodal decoder-only derivado de Qwen3.5-2B, diseñado específicamente como agente GUI para Android. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se realizó entre octubre y diciembre de 2026 sobre 8 × NVIDIA H20 durante 3,2 días repartidos en siete rondas.

El método de entrenamiento es la co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora el entorno y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación, produciendo nuevas tareas y datos de entrenamiento para la siguiente ronda. Esta variante MLX-3bit aplica cuantización post-entrenamiento con OBS sobre los pesos del modelo base (commit `35e4b1941e5b`), dejando el codificador visual en BF16. El resultado ocupa 1,75 GB en disco.

## Capacidades

- Agente GUI autónomo para Android: emite acciones estructuradas (tap, type, scroll, navigate, answer) a partir de capturas de pantalla.
- Razonamiento multi-paso con bloque de razonamiento explícito antes de cada acción.
- Soporte de tool calling mediante llamadas a herramienta con JSON etiquetado en XML.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Contexto largo de 262.144 tokens para mantener el historial de una tarea completa.
- Capacidad conversacional multi-turno con resúmenes de pasos previos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas en Android: el modelo puede ejecutar flujos completos en aplicaciones (reservar, comprar, configurar ajustes) emitiendo acciones sobre la pantalla, gracias a su entrenamiento específico en el dominio GUI y su contexto de 262.144 tokens para tareas largas.
- Testing automatizado de aplicaciones móviles: sirve como agente que navega por una app siguiendo un guion de prueba y verifica estados mediante las capturas, integrándose en pipelines de QA.
- Asistentes de accesibilidad: interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a gestos concretos.
- Investigación en agentes visuales: su formato MLX y tamaño reducido permiten experimentar con agentes GUI en equipos Apple Silicon sin infraestructura GPU, útil para prototipado académico.
- Automatización de flujos repetitivos en dispositivos de prueba: el modelo puede encadenar acciones sobre apps de mensajería, calendario o navegador en granjas de dispositivos.
- Evaluación comparativa de cuantizaciones: al existir versiones 3, 4, 6 y 8 bits del mismo modelo, sirve para medir el impacto de la cuantización en tareas de agente visual en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto retenido:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

No se han publicado en la información disponible resultados de benchmarks de tareas (AndroidWorld u otros) para esta variante cuantizada. La model card del modelo base menciona evaluación en AndroidWorld (116 tareas) con media de tres ejecuciones, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,75 GB de pesos en disco; en memoria se añade el codificador visual en BF16 y las cachés de atención, por lo que se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. En GPUs NVIDIA solo es posible mediante conversión a otro formato, no directamente con MLX.
- Cabe en consumer GPU: sí, en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (según la model card); no se indica soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B-MLX-3bit (esta variante) | 2B | 262.144 | MLX safetensors 3-bit | MIT | Hugging Face |
| Sico-GUI-2B (base) | 2B | 262.144 | safetensors BF16 | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | No disponible | safetensors | MIT | Hugging Face |
| Sico-GUI-4B | 4B | No disponible | safetensors | MIT | Hugging Face |

La comparativa natural es con las otras cuantizaciones del mismo modelo (4, 6 y 8 bits) y con los otros tamaños de la familia Sico-GUI. Frente a la versión 4-bit, la 3-bit reduce el tamaño un 7 % a costa de una caída notable en fidelidad (KL de 0,135 frente a 0,044 en WikiText-2). Frente a modelos de agente GUI de otros proveedores, no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación medible: la concordancia top-1 con BF16 baja al 81,45 % en WikiText-2, lo que puede afectar a la precisión de las acciones emitidas en tareas GUI.
- El modelo está especializado en Android; no se ha validado para iOS, escritorio u otras plataformas.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la generación de acciones cuando la interfaz es ambigua o no ha sido vista en entrenamiento.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B y el propio Sico-GUI-2B deben verificarse por separado para cumplir sus términos.
- Requiere MLX, por lo que no es directamente desplegable en infraestructura NVIDIA sin conversión previa de formato.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; el tamaño de 2B procede de la model card del modelo base.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
