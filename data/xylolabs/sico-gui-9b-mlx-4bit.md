# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen

Sico-GUI-9B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Sico-GUI-9B desarrollado por Microsoft Sico. El modelo original es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version, publicada por Xylolabs, convierte los pesos a 4 bits mediante cuantizacion OBS manteniendo el codificador visual en BF16, lo que reduce el tamano del repositorio a 6,6 GB y permite ejecutarlo en hardware Apple Silicon a traves de `mlx-lm` y `mlx-vlm`.

El modelo base se construye sobre Qwen3.5-9B y ha sido afinado a lo largo de siete rondas de co-evolucion datos-modelo, un bucle cerrado en el que las interacciones del modelo generan nuevos datos de entrenamiento que a su vez refinan el modelo. La familia Sico-GUI se publica en cuatro tamanos (0,8B, 2B, 4B y 9B) y esta disenada especificamente para el dominio de automatizacion de interfaces moviles.

La relevancia de esta ficha radica en que combina un modelo de agente GUI con una cuantizacion optimizada para inferencia local en Mac, un escenario poco cubierto por las herramientas habituales de despliegue. El contexto de 262.144 tokens y la licencia MIT facilitan su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto), basado en Qwen3.5-9B |
| Parametros totales | 9B (modelo base); tamano del repo cuantizado: 6,6 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (OBS), codificador visual en BF16; existen variantes 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer multimodal decoder-only derivado de Qwen3.5-9B. Recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total, distribuidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando tareas de correccion y cobertura que alimentan la siguiente iteracion.

Esta cuantizacion concreta aplica cuantizacion OBS (Optimal Brain Surgeon) a 4 bits sobre los pesos del transformer, manteniendo el codificador visual en BF16. Segun la model card, el proceso se midio en una NVIDIA H200 con `mlx-lm` frente a BF16 sobre WikiText-2, chat y texto reservado, obteniendo una divergencia KL de 0,027531 en WikiText-2 y un acuerdo top-1 del 92,18%. La variante de 6 bits reduce la KL a 0,003467 con un top-1 del 97,21%, y la de 8 bits a 0,001109 con un 98,39%.

## Capacidades

- Percepcion visual de capturas de pantalla de Android para interpretar el estado de la interfaz.
- Generacion de acciones estructuradas de GUI: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos para mantener el hilo de la tarea.
- Emision de un bloque de razonamiento y un bloque de llamada a herramienta con JSON etiquetado en XML.
- Soporte de tool calling mediante el esquema de acciones estructuradas del propio modelo.
- Capacidad de agente autonomo para completar tareas de extremo a extremo en aplicaciones Android.
- Contexto largo de 262.144 tokens para tareas con muchas interacciones o historiales extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de usuario de extremo a extremo emitiendo taps y entradas de texto, sustituyendo scripts de UI fragiles por un agente que interpreta la pantalla en cada paso.
- Asistentes de accesibilidad: un agente que observa la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, aprovechando el razonamiento multi-paso y la capacidad de responder preguntas sobre el estado de la interfaz.
- RPA movil en entornos empresariales: ejecucion de tareas repetitivas en aplicaciones corporativas (relleno de formularios, navegacion entre pantallas) con la ventaja de que el modelo se adapta a cambios de layout sin reentrenamiento.
- Generacion de trayectorias sinteticas para entrenamiento: el modelo puede explorar aplicaciones y producir trayectorias que alimenten el State Machine Graph y sirvan como datos para iteraciones posteriores, tal como se describe en el bucle de co-evolucion.
- Agentes conversacionales con contexto visual: integracion en un asistente que recibe capturas del usuario y responde con acciones sugeridas, apoyandose en la ventana de 262.144 tokens para mantener el historial completo de la sesion.
- Inferencia local en Mac para prototipado: gracias al formato MLX y a los 6,6 GB del repositorio, un desarrollador puede iterar sobre prompts y esquemas de accion en un Apple Silicon sin depender de GPUs en la nube.
- Evaluacion de modelos de agente GUI: uso como referencia cuantizada para comparar el impacto de la precision en tareas de AndroidWorld dentro de un pipeline de investigacion.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente a BF16, medidos en NVIDIA H200 con `mlx-lm` (segun la model card):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 0,026708 | 92,83% |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 0,080437 | 87,86% |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 0,003047 | 97,55% |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 0,000842 | 98,60% |

Resultados del modelo base en AndroidWorld (116 tareas, tasa de exito en %):

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

No se han publicado en la informacion disponible los resultados de AndroidWorld para el tamano 9B ni para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,6 GB, por lo que se necesita al menos ese espacio mas el overhead de ejecucion; en la practica, un unificado de 16 GB o superior es recomendable para contexto largo.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card cita mediciones en NVIDIA H200 para la evaluacion de precision, pero el despliegue objetivo es `mlx-lm` y `mlx-vlm`.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada suficiente; no esta pensado para GPUs NVIDIA consumer en este formato.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando de ejemplo en la model card: `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-4bit --prompt "Hello"`). Para el modelo original en otros formatos, consultar la model card de microsoft/Sico-GUI-9B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-4bit (esta ficha) | 9B | 262.144 | Agente GUI Android | MIT | Hugging Face, formato MLX |
| Sico-GUI-4B | 4B | no disponible | Agente GUI Android | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | Agente GUI Android | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | Agente GUI Android | MIT | Hugging Face |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Dentro de la propia familia Sico-GUI, el 9B es el mayor y el unico con cuantizacion MLX publicada por Xylolabs en el momento de redactar esta ficha.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su rendimiento fuera de ese dominio (texto general, codigo, matematicas) no esta documentado y probablemente sea limitado.
- No se han publicado datos de sesgos en la informacion disponible; al ser un agente que actua sobre interfaces, errores de percepcion pueden provocar acciones incorrectas en el dispositivo.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla: el modelo puede emitir acciones sobre coordenadas o elementos que no existen, especialmente en layouts no vistos durante el entrenamiento.
- La cuantizacion a 4 bits introduce una divergencia measurable frente a BF16 (KL de 0,027531 en WikiText-2, top-1 del 92,18%), lo que puede degradar tareas sensibles a la precision.
- Los resultados de AndroidWorld publicados en la model card solo cubren el tamano 0,8B; no hay evidencia publicada del rendimiento del 9B ni de esta cuantizacion en dicha evaluacion.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar antes de desplegar en produccion.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que recurrir al modelo original en safetensors o a otras cuantizaciones.
- No se dispone de informacion sobre idiomas soportados, lo que impide garantizar un comportamiento correcto en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
