# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal microsoft/Sico-GUI-9B, desarrollada por Xylolabs para su uso con las librerias `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo original, publicado por Microsoft Sico el 4 de diciembre de 2026, es un agente GUI para Android que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version reduce el peso del repositorio a 5,89 GB manteniendo el codificador visual en BF16, lo que permite ejecutar un agente multimodal de 9B en equipos con memoria unificada moderada.

El modelo base deriva de Qwen3.5-9B y se entrena mediante un bucle de co-evolucion datos-modelo a lo largo de siete rondas, con una longitud de contexto de 262.144 tokens. La cuantizacion de Xylolabs emplea cuantizacion OBS (Optimal Brain Surgeon) sobre los pesos de lenguaje, y publica metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite evaluar la perdida de fidelidad respecto al modelo original.

Esta ficha es relevante porque documenta una de las pocas alternativas practicas para desplegar un agente GUI multimodal de 9B en local sobre macOS, con licencia MIT y pesos ya convertidos a un formato optimizado para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto), fine-tune de Qwen3.5-9B |
| Parametros totales | 9B (segun model card del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (pesos de lenguaje, OBS); codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`) |
| Tamano del repositorio | 5,89 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/Sico-GUI-9B |
| Fecha de creacion | 5 de diciembre de 2026 |
| Ultima actualizacion | 14 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un transformer multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y emite un bloque de razonamiento seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se entrena a partir de Qwen3.5-9B mediante siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora trayectorias, actualiza el State Machine Graph (SMG) de cada aplicacion y genera tareas de correccion y cobertura que alimentan la siguiente iteracion. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 4,5 dias en total.

Esta version concreta es una cuantizacion de 3 bits realizada por Xylolabs con el metodo OBS sobre los pesos de lenguaje, manteniendo el codificador visual en BF16. El autor publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con `mlx-lm`: divergencia KL de 0,084763 en WikiText-2 (86,85% de acuerdo top-1), 0,089093 en chat (87,86% top-1) y 0,080437 en texto reservado (87,86% top-1). La model card no detalla la composicion exacta del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones GUI estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento por pasos con bloque de pensamiento y resumen de paso antes de cada accion.
- Llamada a herramientas mediante bloque JSON etiquetado en XML.
- Ejecucion de tareas de extremo a extremo en aplicaciones Android a partir de una instruccion en lenguaje natural.
- Capacidad multimodal imagen-texto (pipeline image-text-to-text).
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion y multiples capturas.
- Capacidades multilingues: no disponible (la model card no especifica idiomas).
- No se documentan capacidades de audio ni de vision general fuera del dominio GUI.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recibir capturas de pantalla y ejecutar secuencias de acciones para validar flujos de UI de extremo a extremo, sustituyendo scripts fragiles de coordenadas fijas por un agente que interpreta la pantalla.
- Asistentes de accesibilidad en movil: un agente local que traduce instrucciones en lenguaje natural a acciones concretas sobre la pantalla, util para usuarios con dificultades motoras, con la ventaja de ejecutarse en el propio dispositivo Apple Silicon sin enviar capturas a la nube.
- Prototipado de agentes GUI en equipos de desarrollo con Mac: gracias al formato MLX y a los 5,89 GB de pesos, un desarrollador puede iterar sobre prompts y flujos de agente en un MacBook con memoria unificada sin depender de GPU dedicadas.
- Investigacion en co-evolucion datos-modelo: el modelo permite reproducir y extender el bucle SMG descrito por Microsoft, generando trayectorias sobre apps propias y evaluando como mejoran las rondas de entrenamiento.
- Extraccion de datos estructurados desde interfaces moviles: el agente puede navegar una app, leer estados y emitir respuestas JSON con la informacion solicitada, integrable en pipelines de scraping controlado sobre apps propias.
- Demostraciones y evaluacion offline de agentes GUI: al ser una cuantizacion ligera con licencia MIT, sirve para comparar el comportamiento de un agente de 9B frente a alternativas mayores en entornos sin conectividad.
- Formacion y benchmarking interno: util para medir la degradacion de un agente GUI bajo cuantizacion agresiva (3 bits) antes de decidir el nivel de cuantizacion para produccion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `mlx-lm`. No se han publicado resultados de benchmarks de tarea (AndroidWorld) para esta version cuantizada en la informacion disponible; la model card solo incluye el resultado del modelo base Sico-GUI-0.8B en AndroidWorld (29,0% frente a 12,4% del base).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Texto reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs 3 bits | 5,89 GB | 0,084763 | 86,85% | 0,089093 | 87,86% | 0,080437 | 87,86% |
| Xylolabs MLX 4 bits | 6,57 GB | 0,027531 | 92,18% | 0,026796 | 92,83% | 0,026708 | 92,83% |
| Xylolabs MLX 6 bits | 8,19 GB | 0,003467 | 97,21% | 0,002962 | 97,55% | 0,003047 | 97,55% |
| Xylolabs MLX 8 bits | 10,43 GB | 0,001109 | 98,39% | 0,001074 | 98,60% | 0,000842 | 98,60% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 5,89 GB; se recomienda al menos 8 GB de memoria unificada libre para cargar pesos y overhead de inferencia, y 12-16 GB para trabajar comodamente con contexto largo y capturas de pantalla.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. Las metricas de fidelidad se midieron en NVIDIA H200, pero el formato MLX esta pensado para ejecucion en Apple.
- GPU dedicadas: no aplica de forma nativa; para CUDA seria necesario reconvertir o usar el modelo base en otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior; en Mac con 8 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-3bit --prompt "Hello"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9B | 262.144 | MLX safetensors 3 bits | MIT | Cuantizacion agresiva, codificador visual en BF16, 5,89 GB |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX safetensors 4 bits | MIT | Mejor fidelidad (92,18% top-1 en WikiText-2), 6,57 GB |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX safetensors 8 bits | MIT | Casi sin perdida (98,39% top-1), 10,43 GB |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors BF16 | MIT | Modelo original, referencia de calidad y tamano mayor |
| microsoft/Sico-GUI-4B | 4B | no disponible | safetensors | MIT | Alternativa mas pequena de la misma familia |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: el acuerdo top-1 cae al 86,85% en WikiText-2 frente al 98,39% del 8 bits, con divergencia KL de 0,084763. Para tareas GUI donde un solo paso erroneo rompe el flujo, esto puede traducirse en fallos de tarea.
- No se han publicado resultados de AndroidWorld para esta version cuantizada; el rendimiento real como agente GUI no esta verificado en la informacion disponible.
- El modelo esta especializado en GUI de Android; no es un modelo generalista de vision ni de texto.
- Riesgo de alucinacion en la generacion de acciones JSON: puede emitir acciones no validas o coordenadas incorrectas, por lo que requiere validacion y manejo de errores en produccion.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue fuera del ingles.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA sin reconversion.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base microsoft/Sico-GUI-9B y de Qwen3.5-9B.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse VRAM a partir de el.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de evolucion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantizacion MLX 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Cuantizacion MLX 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Cuantizacion MLX 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
