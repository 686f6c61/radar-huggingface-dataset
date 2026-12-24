# Xylolabs/Sico-GUI-2B-MLX-8bit

## Resumen

Sico-GUI-2B-MLX-8bit es una cuantización en 8 bits para MLX del modelo multimodal Sico-GUI-2B de Microsoft Research, un agente GUI especializado en Android que observa la pantalla del dispositivo mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base deriva de Qwen3.5-2B y se ha afinado a lo largo de siete rondas de un bucle de co-evolución datos-modelo, con una ventana de contexto de 262.144 tokens.

Esta variante, mantenida por Xylolabs, convierte los pesos originales a formato MLX cuantizado a 8 bits mediante OBS, dejando el codificador visual en BF16. El resultado ocupa 2,66 GB en disco y está pensado para ejecutarse en Apple Silicon con `mlx-lm` y `mlx-vlm`, lo que permite desplegar un agente GUI multimodal de 2B parámetros en hardware de consumo sin depender de GPUs NVIDIA.

Su relevancia radica en que ofrece una alternativa ligera y con licencia MIT para automatización de interfaces Android, con métricas de fidelidad frente al modelo BF16 publicadas por el autor de la cuantización (KL de 0,001369 en WikiText-2 y 97,77 % de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), familia Qwen3.5 |
| Parametros totales | 2B (según model card del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX, cuantización OBS); el codificador visual permanece en BF16. Existen variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (librería `mlx`, 2,66 GB) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un LM multimodal decoder-only derivado de Qwen3.5-2B, con entradas de texto (tarea del usuario, resúmenes de pasos previos) e imagen (captura de pantalla actual) y salidas compuestas por un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una acción JSON etiquetada en XML. El entrenamiento se realizó entre octubre y diciembre de 2026 sobre 8 × NVIDIA H20 durante 3,2 días en total, repartidos en siete rondas de co-evolución datos-modelo: en cada ronda, un modelo más fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicación y generan nuevas tareas y datos de entrenamiento para la siguiente iteración.

La cuantización de esta variante la realiza Xylolabs con MLX y el método OBS (Optimal Brain Surgeon), partiendo del checkpoint `35e4b1941e5b` de `microsoft/Sico-GUI-2B`. La evaluación de fidelidad se midió en una NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparando frente a BF16 en WikiText-2, chat en texto plano sin plantilla y texto retenido.

## Capacidades

- Generación de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como llamadas a herramienta con JSON etiquetado en XML.
- Razonamiento multimodal: procesa capturas de pantalla junto con la instrucción del usuario y resúmenes de pasos anteriores.
- Soporte de tool calling / function calling mediante el bloque de acción JSON.
- Ejecución de agentes multi-paso: mantiene el estado de la tarea a lo largo de varios turnos gracias a la ventana de 262.144 tokens.
- Bloque de razonamiento explícito antes de la acción (etiquetas think en el formato de salida del modelo base).
- Comprensión de texto en pantalla y contexto visual de interfaces Android.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información del repo).

## Casos de uso

- Automatización de tareas en Android: el agente recibe la instrucción en lenguaje natural y la captura actual, y emite acciones secuenciales para completar flujos como reservar, configurar ajustes o rellenar formularios. La ventana de 262.144 tokens permite arrastrar el historial completo de pasos sin truncar.
- Testing de aplicaciones móviles: integrado en pipelines de QA, el modelo puede recorrer pantallas y verificar estados esperados emitiendo acciones y respuestas (`answer`) sobre lo observado.
- Asistentes de accesibilidad: traducir instrucciones verbales del usuario en secuencias de toques y desplazamientos sobre la interfaz, con el bloque de razonamiento como traza auditable.
- Ejecución local en Mac con Apple Silicon: al estar en formato MLX 8 bits (2,66 GB), se puede desplegar en un portátil con memoria unificada para prototipos y demos sin GPU dedicada.
- Generación de datos de entrenamiento para agentes: usar el modelo como recolector de trayectorias en el bucle de co-evolución datos-modelo descrito por Microsoft, alimentando el SMG de cada aplicación.
- Investigación en agentes GUI: reproducir experimentos sobre AndroidWorld (116 tareas) con un modelo de 2B parámetros y licencia MIT, comparando fidelidad entre cuantizaciones de 3, 4, 6 y 8 bits.
- Automatización de flujos internos en dispositivos gestionados: el modelo puede operar sobre apps corporativas emitiendo acciones estructuradas que un harness externo valida antes de ejecutar.

## Benchmarks y rendimiento

Evaluación de fidelidad de la cuantización frente a BF16, medida en NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch (datos del autor de la cuantización):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat texto plano KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 8-bit (este modelo) | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |

La model card del modelo base menciona evaluación de tasa de éxito en AndroidWorld (116 tareas), pero no se incluyen los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,66 GB de pesos en 8 bits; con overhead de MLX y el codificador visual en BF16, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada); el formato MLX está diseñado para Metal, no para CUDA.
- Cabe en hardware de consumo: sí, en Mac con 8 GB o más de memoria unificada; no es ejecutable directamente en GPUs NVIDIA sin reconvertir los pesos.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-8bit --prompt "Hello"`); el autor referencia también la guía de Model Zoo de Xylolabs y el repo `Neywa-Labs/mlx-vlm`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-2B-MLX-8bit (este) | 2B | 262.144 | MLX 8-bit | MIT | Cuantización OBS para Apple Silicon, 2,66 GB |
| microsoft/Sico-GUI-2B | 2B | 262.144 | Safetensors BF16 | MIT | Modelo base original, sin cuantizar |
| Xylolabs/Sico-GUI-2B-MLX-4bit | 2B | 262.144 | MLX 4-bit | MIT | 1,88 GB, top-1 88,77 % |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | Safetensors | MIT | Variante menor de la misma familia |

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; fuera de ese dominio su comportamiento no está garantizado.
- Riesgo de alucinación en la identificación de elementos de pantalla y en las acciones propuestas; conviene validar las acciones en un harness antes de ejecutarlas.
- La cuantización introduce una pérdida medible de fidelidad (KL de 0,001369 en WikiText-2 frente a BF16), pequeña en 8 bits pero no nula.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- El formato MLX limita el despliegue a Apple Silicon; para GPUs NVIDIA hay que usar el modelo base en PyTorch o reconvertir.
- El recuento de parámetros de 2B procede de la model card del modelo base y no está verificado en el repo de esta cuantización.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de Qwen3.5-2B.
- El modelo emite etiquetas think y bloques XML; los consumidores deben parsear correctamente ese formato.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-8bit/
- Repo mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repo Sico: https://github.com/microsoft/Sico
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Familia Sico-GUI: https://huggingface.co/microsoft/Sico-GUI-0.8B · https://huggingface.co/microsoft/Sico-GUI-4B · https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- AndroidWorld: https://github.com/google-research/android_world
