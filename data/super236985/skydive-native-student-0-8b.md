# super236985/skydive-native-student-0.8b

## Resumen

`skydive-native-student-0.8b` es un adaptador LoRA publicado por el usuario `super236985` sobre el modelo base `Qwen/Qwen3.5-0.8B`, orientado a tareas de computer-use y agentes GUI en macOS. El adaptador se distribuye en formato MLX (pensado para Apple Silicon) y se ha entrenado con un bucle de destilación desde un "teacher" online a partir de 796 filas (`online_v5`), con una sola época, pérdida final de 0.1256 y una precisión de token del 0.955.

El modelo recibe como entrada una mosaico 2x2 de cuatro fotogramas JPEG (teselas de 160x90, salida de 320x180 extraída de un anillo a 30 fps), un objetivo en lenguaje natural, el historial de acciones propias y, opcionalmente, etiquetas OCR visibles. La salida son acciones JSON genéricas (click por etiqueta, escribir, pulsar tecla, scroll, done), entre 1 y 8 por turno. No usa texto de árbol de accesibilidad ni DOM, ni plan precargado, ni tokens de audio.

Su relevancia es limitada pero concreta: es un ejemplo de estudiante de menos de 1000 millones de parámetros para control de interfaz por visión pura, con métricas autoinformadas y una capa determinista de restricciones (`pv_constraints.py`) que, según el propio autor, aporta aproximadamente la mitad del éxito en tareas web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B) con adaptador LoRA r8 / alpha 32 en capas de lenguaje |
| Parametros totales | No disponible (base Qwen3.5-0.8B; adaptador con 5.41M parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base convertida a 4 bits en MLX (`mlx-community/Qwen3.5-0.8B-4bit`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX: `adapters.safetensors`, `0000250_adapters.safetensors`, `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-0.8B`, convertido a 4 bits mediante MLX (`mlx-community/Qwen3.5-0.8B-4bit`). El LoRA tiene rango 8 y alpha 32, con 5.41 millones de parámetros entrenables en las capas de lenguaje. El entrenamiento se realizó en una sola época sobre 796 filas del conjunto `online_v5`, generadas a partir de un bucle de destilación con un teacher online, y se ejecutó en un Apple M1 Max de 32 GB con la librería MLX.

La entrada del modelo es multimodal pero restringida: un mosaico 2x2 de cuatro fotogramas JPEG (teselas de 160x90 que forman una imagen de 320x180, muestreada de un anillo a 30 fps), junto con el objetivo, el historial de acciones propias y, opcionalmente, etiquetas OCR visibles. No se emplean tokens de audio, texto de árbol de accesibilidad ni DOM, ni un plan precargado. La salida es un conjunto de 1 a 8 acciones JSON genéricas por turno (click por etiqueta, type, key, scroll, done). El autor indica que no se trata de un flujo continuo de tokens multimodales.

## Capacidades

- Generación de acciones JSON para control de interfaz gráfica: click por etiqueta, escritura de texto, pulsación de teclas, scroll y marcador de finalización.
- Comprensión de capturas de pantalla mediante un mosaico de cuatro fotogramas, sin depender de árbol de accesibilidad ni DOM.
- Uso opcional de etiquetas OCR visibles proporcionadas en la entrada.
- Gestión de historial de acciones propias entre turnos.
- Control de agentes multi-paso limitado a 1-8 acciones por turno.
- No se documentan capacidades de tool calling genérico, razonamiento extendido, matemáticas, visión de alta resolución ni audio.

## Casos de uso

- Automatización de tareas web repetitivas en macOS: el modelo puede recibir el objetivo en lenguaje natural y el mosaico de capturas para emitir clics y escritura sobre etiquetas visibles, integrándose con la capa determinista `pv_constraints.py` para filtrar acciones inválidas.
- Asistente de escritorio para flujos guiados: dado un objetivo acotado (por ejemplo, rellenar un formulario o navegar a una sección), el estudiante produce secuencias cortas de acciones JSON que un orquestador ejecuta sobre el sistema.
- Evaluación de investigación en computer-use de bajo coste: al ser un adaptador de menos de 1000 millones de parámetros en formato MLX, sirve como línea base reproducible para comparar estrategias de destilación desde un teacher online.
- Prototipado en Apple Silicon: el formato MLX y el tamaño reducido permiten iterar en un M1 Max de 32 GB sin necesidad de GPU dedicada, útil para experimentos de agentes GUI en local.
- Extracción de acciones a partir de OCR: en escenarios donde el sistema ya proporciona etiquetas OCR visibles, el modelo puede mapear el objetivo a acciones sobre esas etiquetas sin necesidad de un parser de DOM.
- Benchmark interno de destilación: el conjunto `skydive-native-distill` y las métricas autoinformadas permiten reproducir el bucle de entrenamiento y medir la contribución de la capa de restricciones frente al modelo bruto.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (repositorio principal, carpeta `benchmarks/student/`):

| Prueba | Resultado |
|---|---|
| Grupo de sitios web (16 tareas reales x2, visión pura + capa de restricciones), ejecución 1 | 31/32 (96.9%) |
| Grupo de sitios web, ejecución 2 | 28/32 (87.5%) |
| Grupo de sitios web, ejecución 3 | 28/32 (87.5%) |
| Subconjunto de 12 ejecuciones | Habitualmente 12/12 |
| Tareas retenidas no vistas (cross-task) | 8/8 |
| Precisión bruta del modelo | Aproximadamente 51.1% |
| TTFT p50 del modelo | 272 ms |

El autor indica explícitamente que el resto del éxito en tareas web proviene de `pv_constraints.py`, una capa de reglas deterministas divulgada en el repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base está en 4 bits y el adaptador ocupa 5.41M parámetros, por lo que la huella es reducida y cabe en memoria unificada de Apple Silicon.
- GPU recomendadas: el autor entrenó y evaluó en un Apple M1 Max de 32 GB con MLX. No se documentan pruebas en GPU NVIDIA.
- Compatibilidad con GPU de consumo: el formato MLX está orientado a Apple Silicon; para GPU NVIDIA sería necesario convertir el adaptador a otro formato, lo cual no está documentado.
- Opciones de despliegue: MLX (librería declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 272 ms según el autor; no se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skydive-native-student-0.8b | Base Qwen3.5-0.8B + LoRA 5.41M | No disponible | Agente GUI por visión pura en macOS | MIT | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Alternativas de computer-use de menos de 1000M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de computer-use de tamaño similar.

## Limitaciones y advertencias

- No es un flujo continuo de tokens multimodales; la entrada se limita a un mosaico de cuatro fotogramas.
- La evaluación se realizó solo mediante TTS-replay; no se ha ejecutado el benchmark OSWorld.
- La capa de restricciones `pv_constraints.py` aporta aproximadamente la mitad del éxito en tareas web, por lo que el rendimiento bruto del modelo es de alrededor del 51.1%.
- El modelo está especializado en macOS y en un bucle de voz concreto; su generalización a otros sistemas operativos o dominios no está documentada.
- No se documentan sesgos, idiomas soportados ni longitud de contexto.
- El repositorio muestra 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el repositorio es muy reciente; conviene verificar los ficheros antes de usarlo en producción.
- Aunque la licencia es MIT, el uso comercial debe revisarse también frente a la licencia del modelo base `Qwen/Qwen3.5-0.8B`, no incluida en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/super236985/skydive-native-student-0.8b
- Repositorio de código: https://github.com/a2783187493-boop/skydive-native
- Dataset: https://huggingface.co/datasets/super236985/skydive-native-distill
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
