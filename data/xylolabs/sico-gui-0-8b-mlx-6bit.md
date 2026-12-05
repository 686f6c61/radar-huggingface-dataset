# Xylolabs/Sico-GUI-0.8B-MLX-6bit

## Resumen

Sico-GUI-0.8B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Sico-GUI-0.8B de Microsoft, publicada por Xylolabs para su uso con el framework MLX de Apple. El modelo original es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version cuantizada reduce el peso de los pesos a 0,81 GB manteniendo un 94,52% de acuerdo top-1 con la referencia BF16 en WikiText-2.

El modelo subyacente se construye sobre Qwen3.5-0.8B mediante un proceso de co-evolucion datos-modelo a lo largo de siete rondas de entrenamiento, con un contexto de 262.144 tokens. La relevancia de esta publicacion radica en que permite ejecutar un agente GUI multimodal en hardware Apple Silicon con un coste de memoria muy reducido, manteniendo una fidelidad alta respecto al modelo original.

La cuantizacion emplea una tecnica de refit Gauss-Seidel con observacion OBS en dos pasadas sobre el encoder de vision en BF16, lo que preserva la calidad del encoder mientras comprime el resto del modelo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto), base Qwen3.5-0.8B |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 0,8 GB |
| Encoder de vision | BF16 (no cuantizado) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa tres entradas: la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. La salida consiste en un bloque de razonamiento y resumen del paso, seguido de un bloque de tool-call con una accion JSON etiquetada en XML. Se fine-tunea desde Qwen3.5-0.8B a lo largo de siete rondas de co-evolucion datos-modelo, un bucle cerrado en el que las interacciones del modelo generan nuevos datos de entrenamiento que refinan el modelo en la siguiente ronda.

El entrenamiento se realizo entre septiembre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 1,5 dias en total a lo largo de las siete rondas. La cuantizacion de esta version concreta aplica una tecnica de refit Gauss-Seidel con observacion OBS en dos pasadas, manteniendo el encoder de vision en BF16 para no degradar la percepcion visual.

## Capacidades

- Percepcion visual de capturas de pantalla de Android y comprension del estado de la interfaz.
- Generacion de acciones estructuradas en JSON: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos para mantener el contexto de la tarea.
- Tool calling mediante bloques XML etiquetados con la accion a ejecutar.
- Capacidad de agente autonomo end-to-end para completar tareas en aplicaciones Android.
- Contexto largo de 262.144 tokens para tareas con muchas interacciones acumuladas.
- Modo de razonamiento explicito antes de emitir cada accion.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede navegar por una app emitiendo taps y scrolls sobre capturas reales, util para generar tests end-to-end sin scripts manuales.
- Asistente de accesibilidad: interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a gestos concretos.
- Agente de rellenado de formularios: dado un objetivo en texto y la captura del formulario, emite secuencias de type y tap para completar campos de forma secuencial.
- Automatizacion de tareas repetitivas en movil: con 262.144 tokens de contexto puede encadenar decenas de pasos manteniendo el resumen de lo ejecutado, adecuado para flujos largos como configuracion de apps.
- Prototipado en Apple Silicon: al estar en formato MLX 6-bit (0,81 GB), permite iterar sobre agentes GUI en un Mac sin GPU dedicada, con un 94,52% de acuerdo top-1 respecto a BF16.
- Investigacion en co-evolucion datos-modelo: sirve como punto de partida para experimentar con el bucle SMG (State Machine Graph) descrito en el paper, recolectando trayectorias y generando datos de correccion.
- Despliegue en dispositivos con memoria limitada: la version 3-bit (0,66 GB) permite ejecucion en entornos muy restringidos cuando la fidelidad no es critica.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Metricas de fidelidad de la cuantizacion respecto a la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 0,66 GB | 0,179535 | 78,05% | 0,247400 | 0,187169 | 78,07% |
| 4 bits | 0,70 GB | 0,063494 | 86,38% | 0,086914 | 0,066821 | 86,71% |
| 6 bits | 0,81 GB | 0,007760 | 94,52% | 0,009385 | 0,009140 | 94,66% |
| 8 bits | 1,00 GB | 0,001632 | 97,57% | 0,001728 | 0,001879 | 97,46% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,81 GB para los pesos en 6 bits, mas overhead del runtime MLX y del encoder de vision en BF16; en la practica conviene reservar 2-3 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPU NVIDIA en este formato.
- Cabe en cualquier Mac con Apple Silicon; el modelo original en BF16 requiere una GPU con memoria suficiente para 0,8B en bf16 (segun la model card, vLLM 0.24.0).
- Opciones de despliegue: runtime MLX con soporte para la arquitectura de microsoft/Sico-GUI-0.8B. Para la version BF16 original, vLLM 0.24.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Sico-GUI-0.8B-MLX-6bit | 0,8B | 262.144 | 29,0% (BF16 base) | MIT | MLX 6-bit |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | BF16 |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | BF16 |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | BF16 |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en GUI de Android; no es un modelo de proposito general.
- La cuantizacion a 6 bits introduce una divergencia de KL de 0,007760 en WikiText-2 y un 94,52% de acuerdo top-1 respecto a BF16; para tareas que requieran maxima fidelidad conviene usar la version de 8 bits o el modelo original.
- Los resultados de AndroidWorld corresponden al modelo BF16; no se han publicado tasas de exito especificas para esta version cuantizada.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz: una accion mal dirigida puede producir efectos no deseados en el dispositivo.
- Idiomas soportados no disponibles; el rendimiento multilingue no esta documentado.
- Aunque la licencia es MIT, el uso en produccion de un agente que controla un dispositivo requiere supervision y mecanismos de recuperacion ante fallos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en comunidad ni validacion independiente.
- Requiere un runtime MLX que soporte la arquitectura concreta de Sico-GUI-0.8B; la compatibilidad con versiones antiguas de MLX no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
