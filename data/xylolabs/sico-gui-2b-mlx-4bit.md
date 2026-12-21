# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX (Apple Silicon) del modelo multimodal microsoft/Sico-GUI-2B, un agente GUI para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs, reduce el peso del modelo a 1,88 GB manteniendo el codificador de vision en BF16, lo que permite ejecutar un agente GUI multimodal en equipos con memoria unificada de Apple.

El modelo base parte de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las trayectorias de interaccion del agente alimentan la generacion de nuevas tareas y datos de entrenamiento. Con 2.000 millones de parametros y una ventana de contexto de 262.144 tokens, Sico-GUI-2B esta disenado para tareas de automatizacion movil de multiples pasos. La relevancia de esta ficha radica en que ofrece una version cuantizada ejecutable localmente en Mac, con metricas de degradacion frente a BF16 medidas en WikiText-2, chat y texto reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), base Qwen3.5-2B |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit (MLX), codificador de vision en BF16; variantes 3-bit, 6-bit y 8-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 1,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. Se afino desde Qwen3.5-2B durante siete rondas de co-evolucion datos-modelo entre octubre y diciembre de 2026, con un coste de computo de 8 x NVIDIA H20 durante 3,2 dias en total. Cada ronda actualiza un State Machine Graph (SMG) por aplicacion a partir de las trayectorias recogidas, genera tareas de correccion y cobertura, y sintetiza datos de capacidad para la siguiente iteracion.

La variante MLX-4bit fue cuantizada por Xylolabs con OBS (quantizacion basada en observacion de pesos) y mantiene el codificador de vision en BF16. La model card reporta metricas de fidelidad frente a BF16 medidas con `mlx-lm` en NVIDIA H200: KL de 0,044413 en WikiText-2 (top-1 88,77 %), KL de 0,064657 en chat y KL de 0,045332 en texto reservado (top-1 89,16 %). Para comparar, la variante 8-bit del mismo autor alcanza un KL de 0,001369 en WikiText-2 con un tamano de 2,66 GB.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON con etiquetas XML.
- Razonamiento multi-paso con bloque de razonamiento y resumen de paso antes de cada accion.
- Soporte de tool calling / function calling mediante el formato de accion estructurada.
- Operacion como agente autonomo de extremo a extremo en tareas GUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think) segun la descripcion del formato de salida.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede ejecutar tareas de extremo a extremo sobre capturas reales y emitir acciones verificables, lo que permite generar trayectorias reproducibles para validar builds de aplicaciones.
- Agente de asistencia movil en local: al ejecutarse en MLX sobre Apple Silicon con 1,88 GB de pesos, permite prototipar un asistente que opera el telefono sin enviar capturas a la nube.
- Generacion de datos de entrenamiento para agentes GUI: sus trayectorias y resumenes de paso sirven para alimentar el State Machine Graph y sintetizar nuevas tareas en el bucle de co-evolucion.
- Investigacion en agentes multimodales: la ventana de 262.144 tokens permite mantener historiales largos de interaccion y resumenes de pasos sin truncar el contexto.
- Evaluacion comparativa de cuantizacion: las metricas KL y top-1 frente a BF16 permiten medir el impacto de 4 bits en tareas de agente antes de desplegar en produccion.
- Prototipado de flujos de automatizacion en macOS: con `mlx-lm` y `mlx-vlm` se puede integrar el modelo en scripts locales de prueba de concepto para tareas de navegacion y rellenado de formularios.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

La model card del modelo base menciona evaluacion de tasa de exito en AndroidWorld (116 tareas), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks de tareas GUI completos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,88 GB de pesos en 4 bits; el codificador de vision permanece en BF16, por lo que el consumo real en inferencia es superior al tamano del repositorio.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (memoria unificada); las metricas de la model card se midieron en NVIDIA H200 con `mlx-lm`, pero el despliegue previsto es en Mac.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifica el minimo exacto.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-4bit --prompt "Hello"`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 | 4-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-2B-MLX-3bit | 2B | 262.144 | 3-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-2B-MLX-6bit | 2B | 262.144 | 6-bit MLX | MIT | Hugging Face |
| Xylolabs/Sico-GUI-2B-MLX-8bit | 2B | 262.144 | 8-bit MLX | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | 262.144 | BF16 | MIT | Hugging Face |

No se dispone de comparativas con otros agentes GUI de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en GUI de Android; su uso fuera de ese dominio no esta validado.
- La cuantizacion a 4 bits introduce degradacion medible frente a BF16 (KL de 0,044413 en WikiText-2, top-1 de 88,77 %), que puede afectar a la precision de acciones estructuradas.
- El codificador de vision no se cuantiza (permanece en BF16), por lo que el ahorro de memoria es menor que el sugerido por el tamano del repositorio.
- Riesgo de alucinacion en la generacion de acciones JSON: no se reportan tasas de error de formato en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los avisos de licencia del modelo base microsoft/Sico-GUI-2B.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse VRAM a partir de el.
- Requiere el ecosistema MLX y, por tanto, hardware Apple Silicon para el despliegue previsto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- AndroidWorld: https://github.com/google-research/android_world
