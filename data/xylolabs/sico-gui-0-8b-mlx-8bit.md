# Xylolabs/Sico-GUI-0.8B-MLX-8bit

## Resumen

Sico-GUI-0.8B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Sico-GUI-0.8B de Microsoft Research, orientado a la automatizacion de interfaces graficas en Android. El modelo original es un agente de GUI que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version concreta, publicada por Xylolabs, permite ejecutar el modelo en hardware Apple Silicon con la libreria MLX, manteniendo el codificador visual en BF16 y aplicando cuantizacion de 8 bits al resto de pesos.

El modelo base deriva de Qwen3.5-0.8B y ha sido afinado a lo largo de siete rondas de un proceso de co-evolucion datos-modelo denominado Sico, en el que las trayectorias de interaccion del agente alimentan la siguiente generacion de datos de entrenamiento. Con 852.985.920 parametros y una ventana de contexto de 262.144 tokens, esta pensado para tareas de agente movil con historial largo de pasos previos.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un agente GUI multimodal de ~0,85B en equipos con Apple Silicon, con una degradacion de calidad muy contenida respecto a la referencia BF16 (KL de 0,001632 en WikiText-2 y 97,57% de acuerdo top-1), lo que lo hace viable para prototipado local y pruebas de integracion sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes del mismo autor en 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8-bit); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. La salida se compone de un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El codificador visual se mantiene en BF16 en esta cuantizacion, mientras que el resto de pesos se cuantizan a 8 bits mediante un esquema de dos pasadas con OBS full-H y refit Gauss-Seidel, segun describe el autor de la conversion.

El entrenamiento del modelo base se realizo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias en total a lo largo de siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas potente explora el entorno y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, produciendo nuevas tareas y datos de correccion y cobertura para la siguiente iteracion. No se especifica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Percepcion visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generacion de acciones estructuradas de GUI: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos y bloque de razonamiento explicito antes de cada accion.
- Tool calling mediante bloques JSON etiquetados en XML.
- Ejecucion de tareas de extremo a extremo en aplicaciones Android.
- Manejo de contexto largo (262.144 tokens) para historiales extensos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la interfaz emitiendo taps y entradas de texto, sustituyendo scripts fragiles por un agente que interpreta la pantalla en cada paso.
- Asistentes de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras, aprovechando la salida estructurada de acciones.
- RPA movil en prototipado local: al ejecutarse en MLX sobre Apple Silicon, permite validar flujos de automatizacion en un portatil antes de escalar a produccion.
- Generacion de datos de interaccion: usar el agente para producir trayectorias que alimenten pipelines de entrenamiento o evaluacion de otros agentes GUI.
- Navegacion guiada de aplicaciones: responder preguntas del usuario sobre el estado de la app y ejecutar la accion correspondiente en un solo turno.
- Evaluacion de agentes en AndroidWorld: servir como baseline ligero de 0,8B para comparar estrategias de agente en las 116 tareas del benchmark.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa (control self-KL de 0,000000):

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8bit | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |
| Xylolabs MLX 6-bit | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| Xylolabs MLX 4-bit | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| Xylolabs MLX 3-bit | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 78,07% | 78,07% |

La model card menciona una evaluacion de tasa de exito en AndroidWorld (116 tareas) para la familia Sico-GUI, pero el texto proporcionado esta truncado y no incluye las cifras. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 1,0 GB para los pesos en 8 bits.
- Hardware objetivo: Apple Silicon (MLX); no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con Apple Silicon moderno (M1 en adelante), incluidos equipos con 8 GB de memoria unificada.
- Despliegue: runtime MLX con soporte para la arquitectura Qwen3.5; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para el modelo base en BF16 fuera de MLX se requeriria hardware distinto; consultar la ficha de microsoft/Sico-GUI-0.8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-MLX-8bit | ~0,85B | 262.144 | MLX safetensors 8-bit | MIT | Cuantizacion MLX para Apple Silicon |
| microsoft/Sico-GUI-0.8B | ~0,8B | 262.144 | safetensors BF16 | MIT | Modelo base original |
| Xylolabs/Sico-GUI-0.8B-MLX-4bit | ~0,85B | 262.144 | MLX safetensors 4-bit | MIT | Menor tamano (0,70 GB), mayor perdida (KL 0,063494) |
| microsoft/Sico-GUI-2B | ~2B | no disponible | safetensors | MIT | Version mayor de la misma familia |

## Limitaciones y advertencias

- Especifico de Android: el modelo esta entrenado para interfaces Android; su comportamiento en otras plataformas no esta garantizado.
- Riesgo de alucinacion en la interpretacion de pantallas y en la seleccion de acciones; conviene validar las acciones antes de ejecutarlas en produccion.
- La cuantizacion a 8 bits introduce una degradacion medible (KL 0,001632, top-1 97,57%) respecto a BF16; para maxima fidelidad usar el modelo base.
- Solo funciona con runtime MLX; no es portable directamente a ecosistemas CUDA.
- Idiomas soportados no documentados; no asumir cobertura multilingue sin evaluacion previa.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El proceso de co-evolucion datos-modelo puede introducir sesgos derivados de las aplicaciones y tareas usadas durante el entrenamiento.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
