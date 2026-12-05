# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen

Sico-GUI-4B-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo multimodal microsoft/Sico-GUI-4B, un agente de interfaz grafica (GUI) para Android desarrollado por Microsoft Sico. El modelo original observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version, publicada por Xylolabs, reduce el peso del repositorio a 2,9 GB manteniendo el codificador de vision en BF16, lo que facilita su ejecucion en hardware Apple Silicon.

El modelo base se construye sobre Qwen3.5-4B mediante un proceso de co-evolucion datos-modelo a lo largo de siete rondas de entrenamiento, con una longitud de contexto de 262.144 tokens. La familia Sico-GUI se publica en cuatro tamanos (0.8B, 2B, 4B y 9B) y esta disenada especificamente para automatizar interacciones en dispositivos Android.

La relevancia de esta ficha radica en que la cuantizacion MLX de 3 bits permite desplegar un agente GUI de 4B parametros en equipos con memoria unificada limitada, con una degradacion medida y documentada respecto a la referencia BF16 en GPU completa. Es la unica cuantizacion publicada por Xylolabs para este modelo en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes 4, 6 y 8 bits en la model card |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Modelo base | microsoft/Sico-GUI-4B (a su vez fine-tune de Qwen/Qwen3.5-4B) |
| Tamano del repositorio | 2,9 GB |
| Codificador de vision | BF16 (no cuantizado) |
| Libreria | mlx |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un transformer decoder-only multimodal que procesa texto e imagenes y genera texto. La entrada consiste en la tarea del usuario, la captura de pantalla actual y resumenes de pasos previos; la salida es un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se entrena sobre Qwen3.5-4B con un proceso de co-evolucion datos-modelo en siete rondas: un modelo mas fuerte explora trayectorias, se actualiza el State Machine Graph (SMG) de cada aplicacion, se generan tareas de correccion y cobertura, y se sintetizan datos de capacidad para la siguiente ronda. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 NVIDIA H20 durante 3,4 dias en total.

La cuantizacion de Xylolabs aplica 3 bits con un esquema de dos pasadas: OBS de H completo y refit Gauss-Seidel, manteniendo el codificador de vision en BF16. Las metricas se miden contra la referencia BF16 en GPU completa con un control de auto-KL de 0,000000.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla.
- Agente GUI para Android: emite acciones estructuradas de tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos en el contexto de entrada.
- Soporte de tool calling mediante bloques JSON etiquetados en XML.
- Comprension de imagen a texto (pipeline image-text-to-text).
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y la tarea del usuario y emite la accion siguiente, permitiendo completar flujos de extremo a extremo en aplicaciones moviles.
- Testing automatizado de aplicaciones Android: se puede usar como agente que navega por la app y verifica estados, aprovechando su entrenamiento en AndroidWorld (116 tareas).
- Asistencia a usuarios con movilidad reducida: el agente puede ejecutar acciones en nombre del usuario a partir de instrucciones en lenguaje natural y el estado de la pantalla.
- Prototipado en equipos Apple Silicon: la cuantizacion 3 bits MLX permite ejecutar el agente en un Mac con memoria unificada, sin GPU dedicada, para desarrollo y demos.
- Investigacion en agentes GUI: sirve como punto de partida reproducible para experimentar con co-evolucion datos-modelo y evaluacion en AndroidWorld.
- Despliegue en entornos con memoria limitada: el repositorio de 2,9 GB reduce los requisitos de almacenamiento y memoria frente a la version BF16, facilitando la integracion en pipelines de CI.
- Generacion de trayectorias sinteticas: el modelo puede producir interacciones etiquetadas que alimenten el State Machine Graph de una aplicacion en un ciclo de mejora continua.

## Benchmarks y rendimiento

Metricas de la cuantizacion publicadas por Xylolabs, medidas contra la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 2,93 GB | 0,114312 | 84,54% | 0,137352 | 0,104636 | 85,06% |
| 4 bits | 3,25 GB | 0,040179 | 90,58% | 0,050589 | 0,036278 | 91,25% |
| 6 bits | 4,08 GB | 0,004768 | 96,45% | 0,005332 | 0,004465 | 96,33% |
| 8 bits | 5,14 GB | 0,001266 | 98,14% | 0,001242 | 0,001087 | 98,24% |

Rendimiento del modelo base en AndroidWorld (tasa de exito, %):

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,9 GB en disco; en MLX la memoria unificada necesaria ronda los 3-4 GB con overhead de ejecucion.
- GPU recomendadas: el modelo base se evaluo con vLLM 0.24.0 sobre GPU con memoria suficiente para 4B en BF16; esta variante MLX esta pensada para Apple Silicon.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada de 8 GB o superior; en GPU NVIDIA consumer la variante MLX no es el formato adecuado.
- Opciones de despliegue: runtime MLX para Apple Silicon; el modelo base soporta vLLM 0.24.0 con Transformers 5.12.1.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-4B-MLX-3bit | 4,54B | 262.144 | no medido en esta cuantizacion (base: 54,3%) | MIT | MLX, 3 bits |
| Sico-GUI-4B (BF16) | 4B | 262.144 | 54,3% | MIT | GPU, BF16 |
| Sico-GUI-9B | 9B | 262.144 | 61,5% | MIT | GPU, BF16 |
| Sico-GUI-2B | 2B | 262.144 | 41,1% | MIT | GPU, BF16 |

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad respecto a BF16: KL de 0,114 en WikiText-2 y top-1 del 84,54%, frente a 98,14% en 8 bits.
- El modelo esta especializado en GUI Android; su uso fuera de ese dominio no esta validado.
- No se han publicado resultados de AndroidWorld para esta cuantizacion concreta, solo para el modelo base BF16.
- Riesgo de alucinacion en la generacion de acciones y en los bloques de razonamiento; conviene validar las acciones antes de ejecutarlas en un dispositivo real.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base microsoft/Sico-GUI-4B y de Qwen3.5-4B.
- El formato MLX limita el despliegue a entornos Apple Silicon; para produccion en GPU NVIDIA debe usarse el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
