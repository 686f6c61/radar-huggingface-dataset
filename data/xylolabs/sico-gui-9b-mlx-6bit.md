# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es una cuantizacion en 6 bits para el framework MLX de Apple del modelo multimodal microsoft/Sico-GUI-9B, un agente de interfaz grafica para Android desarrollado por Microsoft dentro del proyecto Sico. El modelo observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs, convierte los pesos originales a formato MLX con cuantizacion de 6 bits mediante OBS, manteniendo el codificador de vision en BF16.

El modelo base deriva de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de "co-evolucion datos-modelo", un bucle cerrado en el que las trayectorias de interaccion alimentan un grafo de maquinas de estados por aplicacion que genera nuevas tareas y datos de entrenamiento. Con 9.000 millones de parametros y una ventana de contexto de 262.144 tokens, esta cuantizacion de 6 bits ocupa 8,19 GB y conserva una fidelidad muy alta respecto al BF16 original (KL de 0,003467 en WikiText-2 y 97,21 % de acuerdo top-1), lo que la hace relevante para ejecutar agentes GUI en hardware Apple con perdida minima de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), basado en Qwen3.5-9B |
| Parametros totales | 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (OBS); el codificador de vision permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria mlx, compatible con mlx-lm y mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento del Sico-GUI-9B original se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total, repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando tareas de correccion y cobertura y datos sinteticos de capacidad para la siguiente iteracion.

La cuantizacion de esta variante la realiza Xylolabs con OBS (Optimal Brain Surgeon) a 6 bits, dejando el codificador de vision en BF16. La model card reporta mediciones de fidelidad frente a BF16 realizadas en una NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado. No se detalla la composicion exacta del dataset de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Control de interfaz grafica en Android: emite acciones estructuradas tap, type, scroll, navigate y answer a partir de capturas de pantalla.
- Razonamiento multimodal imagen-texto: interpreta la pantalla y planifica el siguiente paso.
- Bloque de razonamiento explicito antes de cada accion, con resumen de paso.
- Llamada a herramientas mediante JSON etiquetado en XML.
- Ejecucion de tareas de multiples pasos de extremo a extremo (agente GUI).
- Ventana de contexto de 262.144 tokens para mantener historial largo de interacciones y resumenes de pasos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo taps y scrolls sobre capturas reales, util para generar pruebas de regresion end-to-end sin scripts fragiles.
- Asistentes de accesibilidad en movil: interpreta la pantalla y ejecuta ordenes del usuario (navegar, escribir, responder) para personas con dificultades motoras.
- RPA movil en empresas: automatiza tareas repetitivas entre aplicaciones (rellenar formularios, consultar estados, copiar datos) usando el historial de pasos dentro de la ventana de 262.144 tokens.
- Agentes de soporte que reproducen incidencias: ante un informe de error, el agente navega por la app para reproducir el fallo y devuelve una traza estructurada de acciones.
- Entrenamiento de datos para agentes: las trayectorias generadas pueden alimentar el bucle de co-evolucion datos-modelo descrito por Microsoft, ampliando el SMG de cada aplicacion.
- Despliegue local en macOS con Apple Silicon: la cuantizacion MLX de 6 bits (8,19 GB) permite ejecutar el agente en equipos Apple sin GPU dedicada, con mlx-lm y mlx-vlm.
- Investigacion en agentes GUI: base para experimentos de planificacion multimodal y evaluacion en AndroidWorld.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de cuantizacion frente a BF16, medida en NVIDIA H200 con mlx-lm. No se publican resultados de tareas (por ejemplo, tasa de exito en AndroidWorld) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 6bit | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,2 GB; con overhead de ejecucion se recomienda al menos 10-12 GB de memoria unificada o VRAM.
- GPU recomendadas: en el ecosistema MLX, equipos Apple Silicon (M-series); las mediciones de fidelidad se hicieron en NVIDIA H200, pero el formato MLX esta orientado a Apple.
- Cabe en GPU de consumo: si, en Apple Silicon con 16 GB o mas de memoria unificada; en GPU NVIDIA consumer no es el formato nativo (habria que usar la version original o GGUF).
- Opciones de despliegue: mlx-lm y mlx-vlm (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-6bit --prompt "Hello"`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B | 262.144 | MLX 6-bit | MIT | Cuantizacion OBS, vision en BF16, 8,19 GB |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors (BF16) | MIT | Modelo base original |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B | 262.144 | MLX 4-bit | MIT | 6,57 GB, top-1 92,18 % |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX 8-bit | MIT | 10,43 GB, top-1 98,39 % |

## Limitaciones y advertencias

- Orientado exclusivamente a Android: no cubre otras plataformas moviles ni escritorio.
- Riesgo de alucinacion en la interpretacion de pantallas y en la planificacion de acciones; en produccion conviene validar cada accion antes de ejecutarla.
- La cuantizacion de 6 bits introduce una perdida pequena pero no nula (KL 0,003467 en WikiText-2); para tareas criticas puede preferirse la version 8-bit o BF16.
- Requiere el ecosistema MLX (Apple Silicon); no es directamente desplegable en vLLM, TGI o llama.cpp.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia MIT permisiva, sin restricciones conocidas para uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 9B procede de la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
