# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen

Sico-GUI-9B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal Sico-GUI-9B de Microsoft, un agente GUI para Android que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo original deriva de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de un bucle de co-evolucion dato-modelo desarrollado en el proyecto Sico de Microsoft Research.

Esta variante concreta la publica Xylolabs y esta pensada para ejecutarse con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon, manteniendo el codificador de vision en BF16 mientras el resto de pesos se cuantiza a 4 bits mediante OBS (Optimal Brain Surgeon). El repositorio ocupa 6,6 GB y el archivo de pesos principal 6,57 GB, lo que permite desplegar un agente GUI de 9B en equipos con memoria unificada moderada.

Su relevancia actual radica en que combina tres elementos poco frecuentes: un contexto de 262.144 tokens, un pipeline de entrenamiento con refuerzo iterativo sobre grafos de maquinas de estados de aplicaciones y una cuantizacion de 4 bits con perdida de fidelidad medida (KL de 0,0275 en WikiText-2 frente a BF16, con un 92,18 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-9B |
| Parametros totales | 9B (segun la model card del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (MLX, cuantizacion OBS); el codificador de vision permanece en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un LM decoder-only multimodal que recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se afino a partir de Qwen3.5-9B durante siete rondas de co-evolucion dato-modelo entre octubre y noviembre de 2026, con un coste de computo de 8 GPU NVIDIA H20 durante 4,5 dias en total.

El mecanismo de entrenamiento es el aspecto mas distintivo: en cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento para la ronda siguiente. En paralelo, la evolucion del modelo recolecta trayectorias, extrae ejemplos y afina sobre los datos acumulados, mientras la evolucion de datos actualiza el SMG y sintetiza tareas de correccion y cobertura. La cuantizacion a 4 bits de esta variante se realizo con OBS y se evaluo contra BF16 en WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa capturas de pantalla junto con instrucciones en lenguaje natural.
- Control de interfaz grafica en Android: emite acciones estructuradas tap, type, scroll, navigate y answer en JSON etiquetado en XML.
- Razonamiento multi-paso: produce un bloque de razonamiento y un resumen de paso antes de cada accion, lo que permite planificacion encadenada.
- Soporte de tool calling: la salida se estructura como bloque de llamada a herramienta, integrable en un harness de ejecucion.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de pasos y resumenes acumulados.
- Capacidad de vision: el codificador de vision se mantiene en BF16 para preservar la calidad de interpretacion de la pantalla.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de prueba end-to-end sobre emuladores o dispositivos reales interpretando la pantalla, lo que reduce el mantenimiento de scripts de UI fragiles.
- Asistentes de accesibilidad para movil: un usuario con dificultades motoras dicta una tarea en lenguaje natural y el agente traduce la intencion en secuencias de tap y type sobre la interfaz.
- RPA movil en operaciones empresariales: automatizacion de tareas repetitivas como rellenar formularios, consultar estados de pedidos o navegar menus de aplicaciones internas sin API.
- Agentes de soporte que reproducen incidencias: dado un informe de error, el agente navega la aplicacion hasta el punto de fallo y registra los pasos, aprovechando el contexto de 262.144 tokens para mantener el historial completo.
- Investigacion en agentes GUI: banco de pruebas para estudiar co-evolucion dato-modelo y comparar estrategias de planificacion sobre AndroidWorld.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el agente pueden alimentar el SMG y servir para sintetizar nuevas tareas de entrenamiento.
- Despliegue local en Apple Silicon: al estar en formato MLX 4 bits con 6,57 GB de pesos, permite prototipar agentes GUI en un Mac sin depender de GPU en la nube.

## Benchmarks y rendimiento

La model card incluye una comparativa de fidelidad frente a BF16 medida con `mlx-lm` en una NVIDIA H200 (WikiText-2, chat y texto reservado). No se han publicado resultados de tareas AndroidWorld en la informacion disponible (la tabla de evaluacion aparece truncada en el material proporcionado).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4bit | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| Xylolabs MLX 3-bit | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |
| Xylolabs MLX 6-bit | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| Xylolabs MLX 8-bit | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 6,57 GB de pesos en 4 bits; con overhead de ejecucion y cache KV para contexto largo, se recomienda al menos 12-16 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (serie M con memoria unificada); la evaluacion de fidelidad se realizo en NVIDIA H200, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA de consumo en formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-4bit --prompt "Hello"`) y `mlx-vlm` (Neywa-Labs/mlx-vlm) para la parte de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-4bit (este) | 9B | 262.144 | MLX safetensors 4 bits | MIT | Agente GUI Android, codificador de vision en BF16 |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors (BF16) | MIT | Modelo base sin cuantizar; mayor fidelidad, mayor huella |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B | 262.144 | MLX safetensors 8 bits | MIT | 10,43 GB, top-1 98,60 %, mayor calidad a costa de memoria |
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9B | 262.144 | MLX safetensors 3 bits | MIT | 5,89 GB, top-1 86,85 %, menor huella y mayor perdida |

## Limitaciones y advertencias

- El modelo esta especializado en control de GUI Android; su uso fuera de ese dominio no esta respaldado por la documentacion.
- La cuantizacion a 4 bits introduce una perdida medible frente a BF16 (KL de 0,0275 en WikiText-2, top-1 del 92,18 %), que puede degradar la precision en tareas de planificacion largas.
- El codificador de vision permanece en BF16, por lo que el ahorro de memoria es parcial respecto a una cuantizacion completa.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones JSON; se recomienda validacion estricta de la salida antes de ejecutarla sobre un dispositivo real.
- El contexto de 262.144 tokens es amplio, pero la cache KV crece con el historial; en equipos con memoria limitada habra que truncar o resumir pasos.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue fuera del ingles.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de Microsoft Sico-GUI-9B.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B procede de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-4bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- AndroidWorld: https://github.com/google-research/android_world
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
