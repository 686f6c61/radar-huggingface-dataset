# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal microsoft/Sico-GUI-9B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Research. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version, publicada por Xylolabs, convierte los pesos originales a formato MLX con cuantizacion de 8 bits y un encoder de vision en BF16, pensada para ejecucion en hardware Apple Silicon.

El modelo base se construye sobre Qwen3.5-9B y ha sido afinado a lo largo de siete rondas de un proceso de co-evolucion datos-modelo, en el que las trayectorias de interaccion del agente alimentan la siguiente generacion de datos de entrenamiento. Con 9.409.813.744 parametros y una ventana de contexto de 262.144 tokens, esta orientado especificamente a la automatizacion de tareas moviles mediante razonamiento multi-paso y tool calling.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un agente GUI de 9B en equipos con Apple Silicon sin renunciar a una precision cercana a la del modelo original: la cuantizacion a 8 bits conserva un 98,39% de acuerdo top-1 en WikiText-2 y un 98,60% en el conjunto held-out respecto a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 10,43 GB para 8 bits |
| Modelo base | microsoft/Sico-GUI-9B |
| Libreria | MLX |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de tool call con accion JSON (etiquetado XML) |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que combina un encoder de vision con un modelo de lenguaje Qwen3.5-9B. En esta version MLX, el encoder de vision se mantiene en BF16 mientras que el resto de pesos se cuantizan a 8 bits mediante una tecnica de refit en dos pasadas con OBS (Optimal Brain Surgeon) y Gauss-Seidel. El modelo procesa la tarea textual del usuario, la captura de pantalla y los resumenes de pasos anteriores, y genera un bloque de razonamiento seguido de una unica llamada a herramienta con la accion a ejecutar.

El entrenamiento del modelo original se realizo entre octubre y noviembre de 2026 en 8 GPU NVIDIA H20 durante 4,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, el agente ejecuta tareas, recoge trayectorias, extrae ejemplos de entrenamiento y afina el modelo sobre los datos acumulados; en paralelo, las trayectorias actualizan el State Machine Graph (SMG) de cada aplicacion, lo que genera tareas de correccion y cobertura y datos de capacidad sintetica para la siguiente ronda. No se especifica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer, emitidas como JSON con etiquetado XML.
- Razonamiento multi-paso con bloque de razonamiento explicito antes de cada accion.
- Percepcion visual mediante capturas de pantalla como entrada.
- Tool calling / function calling en formato estructurado de una sola llamada por paso.
- Comprension de resumenes de pasos previos para mantener el estado de la tarea.
- Contexto largo de 262.144 tokens, adecuado para trayectorias extensas o historiales de pantalla.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas moviles end-to-end: el agente recibe una instruccion en lenguaje natural y ejecuta la secuencia de toques, escritura y navegacion necesaria para completarla, usando la captura de pantalla como realimentacion visual en cada paso.
- Testing automatizado de aplicaciones Android: se puede integrar en pipelines de CI para recorrer flujos de usuario y detectar regresiones de interfaz, aprovechando su tasa de exito del 61,5% en AndroidWorld.
- Asistentes de accesibilidad: el modelo puede operar la interfaz en nombre de usuarios con dificultades motoras, traduciendo ordenes verbales en acciones concretas sobre la pantalla.
- RPA movil en entornos empresariales: ejecucion de procesos repetitivos (registro de gastos, consulta de paneles, envio de formularios) sobre aplicaciones sin API publica, mediante interaccion visual.
- Generacion de datos de entrenamiento para agentes: las trayectorias producidas por el modelo pueden reutilizarse para ampliar el State Machine Graph de cada aplicacion y alimentar futuras rondas de co-evolucion.
- Despliegue local en Apple Silicon: gracias a la cuantizacion MLX de 8 bits (10,43 GB), el modelo puede ejecutarse en un Mac con memoria unificada suficiente para prototipado e investigacion sin depender de GPU dedicada.
- Investigacion en agentes GUI: su contexto de 262.144 tokens permite estudiar razonamiento de largo horizonte y recuperacion de errores en trayectorias extensas.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de fidelidad de la cuantizacion MLX respecto a la referencia BF16 en GPU completa (control self-KL de 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 0,080437 | 87,86% |
| 4 bits | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 0,026708 | 92,83% |
| 6 bits | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 0,003047 | 97,55% |
| 8 bits | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 0,000842 | 98,60% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia en 8 bits: aproximadamente 10,43 GB de pesos mas overhead de activaciones y contexto; se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16-24 GB de memoria unificada para la version MLX; para el modelo original en BF16, GPU con suficiente memoria para 9B (por ejemplo, A100, H100 o H20).
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; en GPU NVIDIA consumer (RTX 4090, 24 GB) cabria la version BF16 del modelo base con cuantizacion adicional.
- Opciones de despliegue: MLX (libreria nativa de esta version); el modelo original se evaluo con vLLM 0.24.0 y Transformers 5.12.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (tasa de exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-9B (esta version, 8 bits MLX) | 9B | 262.144 | 61,5% | MIT | Hugging Face (Xylolabs) |
| Sico-GUI-9B (original BF16) | 9B | 262.144 | 61,5% | MIT | Hugging Face (microsoft) |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | Hugging Face (microsoft) |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face (microsoft) |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio (texto general, codigo, matematicas) no esta validado y probablemente sea limitado.
- Tasa de exito del 61,5% en AndroidWorld: aproximadamente 4 de cada 10 tareas fallan, lo que exige supervision humana o mecanismos de recuperacion en produccion.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla y en la generacion de acciones JSON mal formadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre trayectorias sinteticas, puede heredar sesgos de las aplicaciones y tareas cubiertas en el SMG.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- La cuantizacion a 8 bits introduce una divergencia minima (KL de 0,001109 en WikiText-2) pero no nula respecto a BF16.
- Requiere una version de runtime MLX que soporte la arquitectura de microsoft/Sico-GUI-9B; versiones anteriores pueden no cargar los pesos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Codigo del harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
