# Xylolabs/Sico-GUI-2B-MLX-6bit

## Resumen

Sico-GUI-2B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs. El modelo original es un agente GUI para Android desarrollado por Microsoft Sico: observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada esta pensada para ejecutarse con las librerias `mlx-lm` y `mlx-vlm` en hardware Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa compacta (repo de 2,2 GB) para desplegar un agente GUI multimodal de 2B parametros en equipos con memoria unificada de Apple, manteniendo una fidelidad alta respecto al modelo BF16 original: la model card reporta una KL de 0,005921 en WikiText-2 y un 95,31 % de coincidencia top-1. El modelo base se entreno sobre Qwen3.5-2B mediante siete rondas de "co-evolucion datos-modelo" y soporta una ventana de contexto de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), derivado de Qwen3.5-2B |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (MLX), con el codificador de vision en BF16; el autor publica tambien variantes de 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de una llamada a herramienta con una accion JSON etiquetada en XML. Se obtuvo mediante fine-tuning de Qwen3.5-2B a lo largo de siete rondas de co-evolucion datos-modelo, un bucle en el que las trayectorias generadas por el modelo alimentan un State Machine Graph (SMG) por aplicacion que, a su vez, genera tareas de correccion y cobertura y datos sinteticos para la siguiente ronda. El entrenamiento se realizo entre octubre y diciembre de 2026 con 8 x NVIDIA H20 durante 3,2 dias en total.

La version de Xylolabs aplica cuantizacion de 6 bits con OBS (quantization-aware / observation-based scaling) sobre los pesos del LM, dejando el codificador de vision en BF16. La model card reporta mediciones de fidelidad frente a BF16 des-cuantizando los pesos MLX al modelo PyTorch y evaluando en NVIDIA H200 sobre WikiText-2, chat en texto plano y texto retenido.

## Capacidades

- Razonamiento multimodal sobre capturas de pantalla de Android: interpreta la interfaz y decide la siguiente accion.
- Generacion de acciones estructuradas en JSON etiquetado en XML (tap, type, scroll, navigate, answer).
- Bloque de razonamiento previo a la accion (etiquetas think) y resumen de paso.
- Soporte de tool calling / function calling mediante el bloque de accion JSON.
- Ejecucion de tareas de varios pasos con memoria de pasos previos (resumenes de pasos anteriores como entrada).
- Contexto muy largo (262.144 tokens), adecuado para trayectorias extensas.
- Capacidad de vision integrada (image-text-to-text).
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo actua como agente que navega la app a partir de capturas, util para generar trayectorias de prueba end-to-end sin scripts manuales.
- Asistentes de accesibilidad en movil: traduce una tarea en lenguaje natural ("envia un mensaje a X") en una secuencia de acciones sobre la pantalla, aprovechando el contexto largo para mantener el estado de la conversacion y de la tarea.
- Automatizacion de tareas repetitivas en telefono (ajustes, formularios, navegacion entre menus): el modelo emite acciones estructuradas que un runner ejecuta sobre el dispositivo.
- Generacion de datos de entrenamiento para agentes GUI: al ejecutar tareas y registrar trayectorias, sirve como generador de ejemplos para el bucle de co-evolucion descrito por Microsoft.
- Prototipado local en Apple Silicon: al estar en MLX 6 bits, permite probar un agente GUI multimodal en un Mac con memoria unificada sin GPU dedicada, usando `mlx_lm` y `mlx-vlm`.
- Evaluacion comparativa de cuantizaciones: las variantes 3/4/6/8 bits del mismo autor permiten medir el compromiso entre tamano (1,75-2,66 GB) y fidelidad (KL y top-1) para elegir el punto de despliegue.
- Investigacion en agentes multimodales: base ligera para experimentar con politicas de accion, formatos de tool call y estrategias de planificacion multi-paso.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas). Se midieron en NVIDIA H200 frente a BF16, des-cuantizando los pesos MLX al modelo PyTorch:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Plain-text chat KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

La model card del modelo base menciona evaluacion de tasa de exito en AndroidWorld (116 tareas), pero no incluye cifras en la informacion disponible. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repo ocupa 2,2 GB en disco; en inferencia hay que sumar la cache KV para el contexto usado. Con 262.144 tokens de contexto maximo, la cache KV puede crecer mucho, por lo que en la practica conviene limitar la longitud efectiva.
- Entorno objetivo: Apple Silicon con MLX (`mlx-lm`, `mlx-vlm`). La model card indica que se ejecuta con `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-6bit --prompt "Hello"`.
- GPU recomendadas: no aplica para MLX (pensado para Apple Silicon); para la evaluacion de fidelidad el autor uso NVIDIA H200. No hay datos de despliegue en CUDA para estos pesos MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (orientativamente 8 GB o mas, segun longitud de contexto); no hay datos para GPUs NVIDIA consumer con estos pesos.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | MLX 6 bits (vision en BF16) | MIT | Cuantizacion de Sico-GUI-2B; top-1 95,31 % frente a BF16 |
| microsoft/Sico-GUI-2B | 2B | 262.144 | BF16 (modelo base) | MIT | Agente GUI Android original; referencia de fidelidad |
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 | MLX 8 bits | MIT | Mayor fidelidad (top-1 97,77 %), 2,66 GB |
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX 4 bits | MIT | Menor tamano (1,88 GB), top-1 88,77 % |
| microsoft/Sico-GUI-0.8B / 4B / 9B | 0,8B / 4B / 9B | no disponible | BF16 | MIT | Misma familia Sico-GUI en otros tamanos |

## Limitaciones y advertencias

- Dominio restringido: es un agente GUI para Android; no es un modelo generalista de chat ni de codigo.
- Riesgo de alucinacion de acciones: puede emitir acciones JSON validas pero incorrectas sobre la interfaz; requiere un runner con validacion y manejo de errores.
- La cuantizacion a 6 bits introduce degradacion medible (KL 0,005921 y top-1 95,31 % frente a BF16); para tareas sensibles puede ser preferible la variante de 8 bits.
- Pesos en formato MLX: no son directamente utilizables en ecosistemas CUDA/PyTorch sin conversion; la evaluacion del autor requirio des-cuantizar al modelo PyTorch.
- El codificador de vision permanece en BF16, por lo que el ahorro de memoria es menor de lo que sugiere el tamano del LM.
- Contexto de 262.144 tokens: la cache KV a longitudes maximas puede consumir mas memoria que los propios pesos.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar los avisos de la model card del modelo base.
- El recuento de parametros no esta verificado por Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 3 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
