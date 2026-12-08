# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen

Sico-GUI-2B-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs para su uso con la libreria MLX de Apple. El modelo original, desarrollado por Microsoft Sico, es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada reduce el peso a 1,75 GB manteniendo el codificador visual en BF16, lo que permite ejecutar el modelo en hardware Apple Silicon con una perdida de fidelidad medida y documentada.

El modelo base se construye sobre Qwen3.5-2B y ha sido afinado a lo largo de siete rondas de un proceso de co-evolucion datos-modelo, en el que las interacciones del agente alimentan la siguiente generacion de datos de entrenamiento. Con 2.213.241.664 parametros y una ventana de contexto de 262.144 tokens, esta pensado para tareas de automatizacion movil que requieren razonamiento multi-paso sobre capturas de pantalla.

La relevancia de esta ficha concreta reside en la cuantizacion: Xylolabs aplica un esquema de 2 pasadas con OBS full-H y refit Gauss-Seidel, y publica metricas de divergencia KL frente a la referencia BF16 en GPU, lo que permite evaluar con rigor el coste de comprimir un modelo multimodal a 3 bits para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), basado en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX), codificador visual en BF16; existen variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-2B y se entrena en siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora y genera trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, produciendo nuevas tareas y datos de entrenamiento para la siguiente iteracion. El entrenamiento se realizo entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 dias en total.

Esta version concreta es una cuantizacion de Xylolabs: 3 bits para los pesos del modelo de lenguaje con el codificador visual mantenido en BF16, aplicando un esquema de dos pasadas con OBS full-H y refit Gauss-Seidel. El autor reporta las metricas de fidelidad frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000.

## Capacidades

- Percepcion visual de interfaces: interpreta capturas de pantalla de Android y localiza elementos interactivos.
- Generacion de acciones estructuradas: emite JSON con acciones tap, type, scroll, navigate y answer, etiquetado en XML.
- Razonamiento multi-paso: produce un bloque de razonamiento y un resumen del paso antes de cada accion.
- Soporte de tool calling mediante el bloque de llamada a herramienta con accion JSON.
- Comportamiento de agente: completado de tareas de extremo a extremo sobre aplicaciones Android.
- Memoria de contexto: incorpora resumenes de pasos previos dentro de una ventana de 262.144 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de interfaz emitiendo taps y entradas de texto, lo que permite generar suites de pruebas end-to-end sin scripting manual.
- Asistencia de accesibilidad: un usuario con dificultades motoras puede dictar una tarea y el agente ejecuta la secuencia de acciones sobre la pantalla del telefono.
- Rellenado automatizado de formularios: dado un conjunto de datos, el agente navega por la app, localiza campos y escribe la informacion, apoyandose en el resumen de pasos previos para no repetir acciones.
- Extraccion de informacion de apps moviles: el agente navega hasta la pantalla relevante y emite una accion answer con el dato solicitado, util para pipelines de scraping estructurado.
- Despliegue local en Apple Silicon: al ocupar 1,75 GB en 3 bits, permite ejecutar el agente en un portatil Mac para prototipado y evaluacion sin depender de GPU en la nube.
- Investigacion en agentes GUI: la disponibilidad de variantes de cuantizacion con metricas KL publicadas facilita estudiar el impacto de la compresion en tareas de control de interfaz.
- Automatizacion de tareas repetitivas en movil: por ejemplo, navegar por menus de configuracion o gestionar notificaciones, con el modelo decidiendo la siguiente accion en cada paso.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa, publicadas por Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits (esta version) | 1,75 GB | 0,135475 | 81,45% | 0,194375 | 0,135396 | 81,19% |
| 4 bits | 1,88 GB | 0,044413 | 88,77% | 0,064657 | 0,045332 | 89,16% |
| 6 bits | 2,19 GB | 0,005921 | 95,31% | 0,006376 | 0,006089 | 95,29% |
| 8 bits | 2,66 GB | 0,001369 | 97,77% | 0,001343 | 0,001313 | 97,94% |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (por ejemplo, tasa de exito en AndroidWorld) para esta version cuantizada; el modelo base reporta evaluacion en AndroidWorld con 116 tareas, pero los valores numericos no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GB de pesos en 3 bits; el codificador visual en BF16 anade una cantidad no especificada. En la practica, el modelo completo cabe en menos de 3 GB de memoria.
- Hardware objetivo: Apple Silicon mediante MLX (M1, M2, M3, M4 y posteriores), ya que la libreria y el formato de pesos son especificos de MLX.
- GPU NVIDIA: no aplicable directamente, al ser pesos MLX; para CUDA habria que usar las variantes del modelo base o convertir los pesos.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; en el ecosistema NVIDIA seria viable en tarjetas con 4 GB o mas tras conversion.
- Opciones de despliegue: runtime MLX con soporte para microsoft/Sico-GUI-2B; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-2B-MLX-3bit (esta version) | 2,2 B | 262.144 | 3 bits MLX | MIT | Hugging Face |
| Sico-GUI-2B-MLX-4bit | 2,2 B | 262.144 | 4 bits MLX | MIT | Hugging Face |
| Sico-GUI-2B (base) | 2,2 B | 262.144 | BF16 | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8 B | no disponible | BF16 | MIT | Hugging Face |

Las variantes 4, 6 y 8 bits del mismo autor ofrecen mayor fidelidad (top-1 entre 88,77% y 97,94%) a cambio de mas tamano; la version de 3 bits es la mas compacta de la familia publicada. No se dispone de datos de benchmarks de tarea comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: top-1 del 81,19-81,45% frente a la referencia BF16, con divergencia KL de 0,135-0,194. Para produccion sensible a la precision conviene evaluar las variantes de 6 u 8 bits.
- El modelo esta especializado en control de interfaces Android; su uso como modelo de texto general no esta validado y probablemente rinda por debajo de un LLM generalista del mismo tamano.
- Riesgo de alucinacion en la seleccion de acciones: puede emitir taps o entradas sobre elementos inexistentes o incorrectos, especialmente tras la cuantizacion agresiva.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue correcto.
- La licencia MIT del modelo base y de la cuantizacion permite uso comercial, pero debe verificarse la licencia de Qwen3.5-2B, de la que deriva la cadena.
- Los pesos estan en formato MLX y requieren un runtime compatible; no son directamente utilizables en ecosistemas CUDA sin conversion.
- No se han publicado evaluaciones de tasa de exito en AndroidWorld para esta version cuantizada, por lo que el impacto real de la compresion en tareas de agente no esta cuantificado.
- El modelo fue entrenado con datos de interaccion generados por el propio proyecto; pueden existir sesgos derivados de la distribucion de aplicaciones y tareas cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Variante 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit/blob/main/BENCHMARKS.md
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
