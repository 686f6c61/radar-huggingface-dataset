# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen

Sico-GUI-2B-MLX-3bit es una cuantización de 3 bits en formato MLX de Sico-GUI-2B, un modelo de lenguaje multimodal de 2.000 millones de parámetros desarrollado por Microsoft Sico para actuar como agente de interfaz gráfica (GUI) en Android. El modelo observa la pantalla del dispositivo mediante capturas de imagen, recibe la tarea del usuario en texto y los resúmenes de pasos anteriores, y emite un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML (tap, type, scroll, navigate, answer).

La relevancia de esta versión concreta radica en que permite ejecutar el modelo en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm` con un peso de repositorio de solo 1,8 GB, manteniendo el codificador de visión en BF16 mientras el resto de los pesos se cuantiza a 3 bits con cuantización OBS. El modelo base se entrenó sobre Qwen3.5-2B a lo largo de siete rondas de co-evolución datos-modelo, con una ventana de contexto de 262.144 tokens y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), derivado de Qwen3.5-2B |
| Parametros totales | 2B (según el modelo base Sico-GUI-2B) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits MLX con cuantización OBS; codificador de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 1,8 GB |
| Libreria | mlx |
| Modelo base | microsoft/Sico-GUI-2B (Qwen/Qwen3.5-2B) |
| Pipeline | image-text-to-text |
| Entradas | Tarea de usuario (texto), captura de pantalla actual, resúmenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de una llamada a herramienta con acción JSON (etiquetada en XML) |
| Fecha de publicacion de la cuantizacion | 5 de diciembre de 2026 |
| Ultima actualizacion | 27 de diciembre de 2026 |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo multimodal decoder-only que combina un codificador de visión con un LM de texto derivado de Qwen3.5-2B. El entrenamiento del modelo base consistió en siete rondas de co-evolución datos-modelo (Data–Model Co-Evolution), un bucle cerrado en el que las trayectorias generadas por el modelo en un turno alimentan la máquina de estados de cada aplicación (State Machine Graph o SMG) y generan nuevas tareas y datos para la ronda siguiente. El cómputo total de entrenamiento fue de 3,2 días en 8 × NVIDIA H20, en el periodo de octubre a diciembre de 2026.

La cuantización a 3 bits fue realizada por Xylolabs con OBS (obra de referencia en la model card), manteniendo el codificador de visión en BF16. El proceso se midió dequantizando los pesos MLX de vuelta al modelo PyTorch y comparándolo contra BF16 en NVIDIA H200 sobre WikiText-2, chat en texto plano sin plantilla de chat y texto reservado. Se publicó un aviso de changelog el 22 de diciembre de 2026 sobre la corrección de los nombres de tensores de visión en `model-00001-of-00001.safetensors`, recomendando volver a descargar si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento multimodal orientado a agentes GUI en Android.
- Comprensión de capturas de pantalla como entrada visual junto con la tarea del usuario.
- Emisión de acciones estructuradas: tap, type, scroll, navigate y answer, en formato JSON etiquetado en XML.
- Soporte de tool calling / function calling mediante el bloque de llamada a herramienta.
- Razonamiento multi-paso: recibe resúmenes de pasos previos para mantener el estado de la tarea a lo largo de la interacción.
- Modo de razonamiento explícito: la salida incluye un bloque de razonamiento y un resumen de paso antes de la acción (etiquetas think en la formulación del modelo base).
- Ventana de contexto extensa de 262.144 tokens, útil para tareas largas con historial acumulado.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas en Android: el modelo recibe una instrucción en lenguaje natural y una captura de pantalla y emite una secuencia de acciones tap/type/scroll/navigate para completarla, integrándose en un bucle de agente que reinyecta cada nueva captura.
- Testing de aplicaciones móviles: generar trayectorias de interacción automatizadas sobre builds de una app para detectar flujos rotos, usando la ventana de 262.144 tokens para mantener el historial completo de una sesión de prueba larga.
- Asistentes de accesibilidad: traducir instrucciones del usuario en acciones concretas sobre la interfaz, con el bloque de razonamiento y resumen de paso como traza auditable de lo que el agente ha decidido hacer.
- Rellenado de formularios y entrada de datos: usar las acciones `type` y `navigate` para completar pantallas de registro o configuración a partir de datos estructurados proporcionados por el usuario.
- Orquestación de flujos multi-app: encadenar acciones `navigate` entre aplicaciones distintas manteniendo el estado mediante los resúmenes de pasos previos, útil para tareas como extraer un dato de una app y pegarlo en otra.
- Extracción de información desde pantallas: emplear la acción `answer` para devolver datos leídos de la interfaz (importes, estados, textos) como respuesta estructurada a una consulta del usuario.
- Ejecución local en Apple Silicon: al ser una cuantización MLX de 3 bits con un repositorio de 1,8 GB, permite prototipar agentes GUI en portátiles y equipos Mac sin GPU dedicada, usando `mlx-lm` y `mlx-vlm`.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización (divergencia KL y acuerdo top-1 respecto a BF16) medidas en NVIDIA H200, no benchmarks de tareas GUI. Se reproduce a continuación la tabla disponible:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Plain-text chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit (esta) | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % | - |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % | - |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % | - |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % | - |

No se han publicado resultados de benchmarks de tareas GUI (por ejemplo, tasa de éxito en tareas Android) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,8 GB y el fichero de pesos 3-bit pesa 1,75 GB, por lo que el modelo cabe holgadamente en memoria unificada de equipos Apple Silicon y en GPUs con más de ~4 GB libres.
- GPU recomendadas para la cuantización MLX: Apple Silicon (familia M) mediante `mlx-lm` y `mlx-vlm`. Las métricas de la model card se midieron en NVIDIA H200 tras dequantizar a PyTorch, pero el despliegue nativo de esta versión es MLX.
- Compatibilidad con consumer GPU: no está pensada para CUDA/ROCm en su formato nativo; en GPU de consumo sería necesario otro formato de pesos (por ejemplo, GGUF) que no se ofrece en este repositorio.
- Opciones de despliegue: `mlx-lm.generate --model Xylolabs/Sico-GUI-2B-MLX-3bit --prompt "Hello"`, y `mlx-vlm` (repositorio Neywa-Labs/mlx-vlm) para la parte multimodal. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta distribución.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de mantenimiento: si se descargó antes del 22 de diciembre de 2026, hay que volver a descargar `model-00001-of-00001.safetensors` por la corrección de nombres de tensores de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-3bit | 2B | 262.144 | MLX safetensors 3-bit | MIT | Cuantización OBS, visión en BF16, top-1 81,45 % en WikiText-2 frente a BF16 |
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX safetensors 4-bit | MIT | 1,88 GB, top-1 88,77 % |
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | MLX safetensors 6-bit | MIT | 2,19 GB, top-1 95,31 % |
| microsoft/Sico-GUI-2B | 2B | 262.144 | no disponible | MIT | Modelo base sin cuantizar; familia Sico-GUI con 0.8B, 2B, 4B y 9B |

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: el acuerdo top-1 baja al 81,45 % en WikiText-2 y la KL sube a 0,135475 frente a valores de 0,001369 y 97,77 % en la versión de 8 bits; en tareas de agente GUI un error de paso puede romper la trayectoria completa.
- No se han publicado métricas de éxito en tareas GUI para esta cuantización ni para el modelo base en la información disponible; la evaluación publicada mide fidelidad de pesos, no capacidad de completar tareas.
- Riesgo de alucinación inherente a los modelos de 2B parámetros y a la cuantización agresiva, especialmente en la generación de acciones JSON mal formadas o en la selección de elementos de interfaz inexistentes.
- El modelo está especializado en Android; su uso en otros dominios (escritorio, web) no está respaldado por datos de entrenamiento descritos.
- Idiomas soportados: no disponible; el comportamiento multilingüe no está documentado.
- El despliegue nativo requiere el ecosistema MLX (Apple Silicon); no se ofrece versión GGUF ni pesos para CUDA en este repositorio.
- Existe un cambio de ficheros el 22 de diciembre de 2026 que invalida las descargas anteriores del safetensors por nombres de tensores de visión incorrectos.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones y avisos del modelo base microsoft/Sico-GUI-2B y de Qwen3.5-2B, dado que la model card remite a LICENSE y al aviso de conversión desde el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variantes de cuantización: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit · https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit · https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-3bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización (Xylolabs Tensix): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Código del arnés Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmarks detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit/blob/main/BENCHMARKS.md
