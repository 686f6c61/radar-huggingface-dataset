# Xylolabs/Sico-GUI-4B-MLX-4bit

## Resumen

Sico-GUI-4B-MLX-4bit es una cuantización en 4 bits para el framework MLX del modelo multimodal Sico-GUI-4B de Microsoft, un agente GUI especializado en Android que observa la pantalla del teléfono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original se construye sobre Qwen3.5-4B y se ha afinado mediante siete rondas de un bucle de "evolución datos-modelo" (Data-Model Co-Evolution) en el que las trayectorias de interacción alimentan la siguiente ronda de entrenamiento.

Esta variante, publicada por Xylolabs, convierte los pesos originales a formato MLX cuantizado a 4 bits con cuantización OBS, manteniendo el codificador de visión en BF16. El resultado ocupa 3,25 GB en disco, lo que permite ejecutar un agente multimodal de 4B parámetros y 262 144 tokens de contexto en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`, algo relevante para desarrolladores que quieran probar agentes GUI en local sin depender de GPUs NVIDIA.

La licencia MIT del modelo base se mantiene en esta conversión, lo que facilita su uso comercial y su integración en herramientas de automatización de pruebas o asistentes de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | 4-bit (MLX, cuantización OBS); codificador de visión en BF16. Existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (repo de 3,3 GB; archivo cuantizado de 3,25 GB) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y produce un bloque de razonamiento seguido de una llamada a herramienta con una acción JSON etiquetada en XML. Está afinado sobre Qwen3.5-4B y entrenado durante octubre y noviembre de 2026 en 8 × NVIDIA H20 (3,4 días en total repartidos en siete rondas).

La innovación principal del proyecto Sico es el bucle de co-evolución datos-modelo: en cada ronda un modelo más fuerte explora trayectorias adicionales, que enriquecen el State Machine Graph (SMG) de cada aplicación y generan nuevas tareas de corrección y cobertura para la ronda siguiente. Esta variante MLX-4bit no modifica el entrenamiento: aplica cuantización OBS a los pesos del modelo original y conserva el codificador visual en BF16 para preservar la calidad de la percepción de pantalla.

## Capacidades

- Generación de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer.
- Razonamiento multimodal: interpreta capturas de pantalla junto con la instrucción del usuario y el historial de pasos.
- Emisión de un bloque de razonamiento y resumen de paso antes de la acción, con el formato de tool-call JSON etiquetado en XML.
- Ejecución de tareas de extremo a extremo en múltiples pasos (agente multi-step).
- Ventana de contexto de 262 144 tokens, adecuada para historiales largos de interacción y resúmenes acumulados.
- Soporte de tool calling mediante el esquema de acciones JSON del propio modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede ejecutar guiones de prueba sobre un emulador o dispositivo real interpretando capturas de pantalla y emitiendo taps y escrituras, reduciendo el mantenimiento de scripts basados en selectores frágiles.
- Asistentes de dispositivo en local para Apple Silicon: gracias al formato MLX y a los 3,25 GB de pesos, se puede desplegar un agente GUI en un Mac sin GPU dedicada para prototipos y demos.
- Evaluación de agentes GUI en investigación: sirve como referencia cuantizada para comparar el impacto de la precisión numérica (4-bit frente a 6-bit u 8-bit) en tareas de AndroidWorld.
- Automatización de tareas repetitivas de configuración en Android: navegación por ajustes, gestión de permisos o instalación de aplicaciones guiadas por instrucciones en lenguaje natural.
- Generación de datos de entrenamiento: las trayectorias producidas por el agente pueden alimentar bucles de mejora propios, siguiendo el enfoque de co-evolución datos-modelo del proyecto Sico.
- Integración en pipelines de CI para pruebas de UI: el modelo puede actuar como oráculo que verifica si una pantalla cumple un objetivo descrito en texto y ejecuta la acción correctiva.
- Asistencia a usuarios con movilidad reducida: interpretación de la pantalla y ejecución de acciones dictadas en lenguaje natural sobre el dispositivo.

## Benchmarks y rendimiento

La model card de esta cuantización publica métricas de fidelidad frente a BF16 (medidas en NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch), no resultados de tareas GUI.

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat texto plano KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| Xylolabs 3-bit | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| Xylolabs 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| Xylolabs 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

La model card del modelo base menciona evaluación de tasa de éxito en AndroidWorld (116 tareas), pero no incluye cifras en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 3,25 GB de pesos en 4-bit más overhead de KV cache; con 262 144 tokens de contexto el coste de caché puede ser significativo y conviene limitar la ventana en la práctica.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX; el repo indica que la evaluación de precisión se hizo en NVIDIA H200, pero el formato MLX está pensado para chips Apple.
- Cabe en Mac con 8 GB de memoria unificada para contextos cortos; para ventanas largas se recomienda 16 GB o más.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-4bit`) y `mlx-vlm` (fork Neywa-Labs/mlx-vlm) para la parte multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262 144 | MLX 4-bit | MIT | Cuantización OBS, visión en BF16 |
| Xylolabs/Sico-GUI-4B-MLX-8bit | 4B | 262 144 | MLX 8-bit | MIT | 5,14 GB, top-1 98,24 % frente a BF16 |
| microsoft/Sico-GUI-4B | 4B | 262 144 | safetensors (BF16) | MIT | Modelo base original |
| microsoft/Sico-GUI-2B / 9B | 2B / 9B | no disponible | safetensors | MIT | Misma familia, otros tamaños |

## Limitaciones y advertencias

- El modelo está especializado en control de GUI Android; fuera de ese dominio su comportamiento no está caracterizado.
- La cuantización 4-bit introduce divergencia frente a BF16 (KL de 0,04 en WikiText-2 y top-1 del 90,58 %), lo que puede degradar la precisión en tareas GUI sensibles a detalles finos de pantalla.
- El codificador de visión se mantiene en BF16, por lo que el ahorro de memoria es menor que si se cuantizara también.
- Riesgo de alucinación en la interpretación de capturas ambiguas o interfaces no vistas durante el entrenamiento.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe homogéneo.
- Licencia MIT: uso comercial permitido, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de las dependencias de MLX.
- El contexto de 262 144 tokens es teórico; en MLX con memoria unificada limitada, usar ventanas muy largas puede provocar consumo excesivo de RAM.
- El recuento de parámetros de la ficha de Hugging Face está sin verificar; el dato de 4B procede de la model card del modelo base.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variantes del mismo autor: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit · https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit · https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-4bit/
- mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- AndroidWorld: https://github.com/google-research/android_world
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
