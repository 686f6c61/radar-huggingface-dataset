# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo multimodal Sico-GUI-2B desarrollado por Microsoft Research dentro del proyecto Sico. El modelo original es un agente de interfaz gráfica (GUI agent) para Android que observa la pantalla del teléfono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de usuario de extremo a extremo. Esta variante concreta ha sido convertida y cuantizada por Xylolabs con el objetivo de ejecutarse eficientemente en hardware Apple Silicon mediante las librerías `mlx-lm` y `mlx-vlm`.

El modelo base se construye mediante un proceso de co-evolución datos-modelo en siete rondas de fine-tuning sobre Qwen3.5-2B, una arquitectura transformer decoder-only multimodal que acepta imagen y texto como entrada y produce texto como salida. Con 2.000 millones de parámetros y una ventana de contexto de 262.144 tokens, está diseñado específicamente para razonamiento multi-paso sobre pantallas de aplicaciones móviles. La versión MLX-6bit mantiene el codificador visual en BF16 mientras cuantiza el resto de pesos, ofreciendo un equilibrio entre tamaño (2,19 GB) y fidelidad respecto al modelo original.

La relevancia de esta ficha radica en que permite desplegar un agente GUI de Microsoft en equipos con Apple Silicon sin necesidad de GPUs dedicadas, manteniendo una divergencia KL baja (0,0059 en WikiText-2, 95,31 % de top-1) respecto a la versión BF16. Es una opción práctica para prototipado local de automatización móvil y para investigadores que quieran evaluar agentes GUI sin infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), basado en Qwen3.5-2B |
| Parametros totales | 2B (modelo base); tamaño de pesos cuantizados: 2,19 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6-bit MLX (OBS); codificador visual en BF16; existen variantes 3-bit, 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un transformer decoder-only multimodal fine-tuneado a partir de Qwen3.5-2B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y genera un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se realizó entre octubre y diciembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,2 días en total, distribuidos en siete rondas de co-evolución datos-modelo: en cada ronda un modelo más fuerte explora trayectorias, enriquece el State Machine Graph (SMG) de cada aplicación y genera tareas de corrección y cobertura que alimentan la siguiente iteración.

La variante MLX-6bit aplica cuantización de 6 bits con el método OBS (Optimal Brain Surgeon) sobre los pesos del transformer, manteniendo el codificador visual en BF16 para preservar la calidad de la representación de imagen. Según la model card, la evaluación de fidelidad se midió en NVIDIA H200 con `mlx-lm` frente a BF16 sobre WikiText-2, datos de chat y texto retenido, obteniendo una divergencia KL de 0,005921 en WikiText-2 y un acuerdo top-1 del 95,31 %. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Comprensión de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Generación de acciones estructuradas de GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multi-paso con resumen de pasos previos para mantener el estado de la tarea.
- Tool calling / function calling mediante el bloque de acción estructurado.
- Comportamiento de agente autónomo para completar tareas de extremo a extremo en aplicaciones Android.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Ventana de contexto muy amplia (262.144 tokens) que permite incorporar historiales largos de interacción.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba end-to-end interpretando capturas de pantalla y emitiendo taps y scrolls, sustituyendo scripts frágiles basados en coordenadas fijas por un agente que razona sobre el estado visual.
- Asistentes de accesibilidad móvil: un usuario con dificultades motrices puede delegar tareas como navegar por menús o rellenar formularios; el modelo observa la pantalla y ejecuta las acciones necesarias con contexto de 262.144 tokens para mantener el hilo de la tarea.
- Automatización de tareas repetitivas en el teléfono (configuración, gestión de notificaciones, navegación entre apps): el agente recibe la tarea en lenguaje natural y opera la interfaz paso a paso.
- Investigación en agentes GUI: sirve como modelo de referencia ligero (2B) para comparar estrategias de razonamiento visual-acción en AndroidWorld u otros benchmarks, ejecutándose localmente en Apple Silicon.
- Prototipado rápido en equipos Mac: gracias a MLX y al tamaño de 2,19 GB, un desarrollador puede iterar sobre prompts y políticas de agente sin depender de GPUs cloud.
- Evaluación de pipelines de co-evolución datos-modelo: investigadores pueden reproducir el bucle de recogida de trayectorias y fine-tuning con un modelo base accesible y licencia MIT.
- Generación de datos sintéticos de interacción móvil: el agente puede generar trayectorias etiquetadas para entrenar modelos mayores o ampliar el SMG de aplicaciones.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización publicados en la model card (medidos en NVIDIA H200 con `mlx-lm` frente a BF16):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

Resultados del modelo base en AndroidWorld (116 tareas, tasa de éxito en %, media de tres ejecuciones):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible |

No se han publicado en la información disponible resultados de benchmarks del Sico-GUI-2B original (MMLU, HumanEval, GSM8K u otros) ni de esta variante cuantizada sobre AndroidWorld.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 2,2 GB solo para los pesos en 6-bit; añadir overhead de activaciones, caché KV y codificador visual en BF16, por lo que se recomienda al menos 4-6 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; la model card cita evaluación en NVIDIA H200 con `mlx-lm`, pero el despliegue natural es en Mac.
- Cabe en GPUs consumer: sí, en cualquier Mac con Apple Silicon con 8 GB o más de memoria unificada; también podría ejecutarse en GPUs NVIDIA consumer mediante conversión a otro formato, aunque no es el objetivo de esta variante.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (librería indicada en la model card); para otras plataformas sería necesario reconvertir los pesos (por ejemplo a GGUF para llama.cpp u Ollama) o usar el modelo base original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | imagen + texto | MIT | Hugging Face (MLX) |
| microsoft/Sico-GUI-2B | 2B | 262.144 | imagen + texto | MIT | Hugging Face (BF16) |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | imagen + texto | MIT | Hugging Face |
| microsoft/Sico-GUI-4B | 4B | no disponible | imagen + texto | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | no disponible | imagen + texto | MIT | Hugging Face |

La comparativa más directa es con el modelo base BF16 del que deriva (misma arquitectura, licencia y contexto, pero mayor tamaño y sin cuantizar) y con las otras tallas de la familia Sico-GUI. No se dispone de datos de benchmarks de agentes GUI de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su uso fuera de ese dominio (texto general, código, matemáticas) no está validado y probablemente sea deficiente.
- Riesgo de alucinación en la identificación de elementos de la interfaz: puede emitir acciones sobre coordenadas o elementos que no existen en la captura.
- La cuantización a 6 bits introduce una divergencia medible respecto a BF16 (KL 0,0059 en WikiText-2, top-1 95,31 %); para tareas sensibles puede ser preferible la variante 8-bit o el modelo base.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- La licencia MIT permite uso comercial, pero debe verificarse que el modelo base Qwen3.5-2B y las dependencias (MLX) mantengan condiciones compatibles.
- Requiere el ecosistema MLX; no es directamente utilizable en vLLM, TGI o llama.cpp sin reconversión.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir VRAM; el tamaño real de pesos es 2,19 GB.
- No se han publicado resultados del Sico-GUI-2B en AndroidWorld en la información disponible; la única cifra de la familia corresponde al modelo 0.8B.
- Comportamiento de agente autónomo sobre un dispositivo real conlleva riesgos de acciones no deseadas; se recomienda sandbox y supervisión.

## Enlaces

- [Hugging Face: Xylolabs/Sico-GUI-2B-MLX-6bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit)
- [Modelo base: microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B)
- [Modelo base de la familia: Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Colección Sico-GUI en Hugging Face](https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4)
- [Paper Sico-GUI](https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf)
- [Repositorio GitHub del proyecto Sico](https://github.com/microsoft/Sico)
- [Harness de evolución de modelos Sico-GUI](https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui)
- [Publicación Microsoft Research: Agentic Evolution](https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/)
- [AndroidWorld benchmark](https://github.com/google-research/android_world)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit)
