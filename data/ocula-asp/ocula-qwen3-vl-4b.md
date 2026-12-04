# Ocula-ASP/Ocula-Qwen3-VL-4B

## Resumen

Ocula-Qwen3-VL-4B es un checkpoint ligero del modelo Ocula, presentado en el articulo "Ocula: Active Sparse Perception Makes Better Visual Encoders" (arXiv:2612.02359) por el grupo Ocula-ASP, con codigo en el repositorio hku-sail/Ocula. Se construye sobre Qwen/Qwen3-VL-4B-Instruct y anade un mecanismo de percepcion visual dispersa y activa, guiada por mirada (gaze-guided foveated sampling), que selecciona un subconjunto reducido de parches de cada par de fotogramas en lugar de procesar la rejilla completa.

El modelo aborda el coste computacional del entendimiento de video en modelos vision-lenguaje: en lugar de codificar todos los parches de cada fotograma, adquiere una representacion del video una sola vez por clip (independiente de la pregunta) con un presupuesto fijo de 64 parches y 16 tokens visuales del LLM por par de fotogramas, con un perfil de densidad de Cauchy mapeado mediante un flujo de densidad de tipo Moser que preserva bordes.

Es relevante porque demuestra que una codificacion visual selectiva y consciente de la mirada mejora la precision en video-QA frente a muestreo uniforme, centrado o aleatorio con el mismo presupuesto visual, y porque el checkpoint de 4B cabe en GPUs de 12-16 GiB, lo que lo hace desplegable en hardware de consumo. La adquisicion es reutilizable entre consultas sucesivas sobre el mismo clip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL-4B-Instruct) con adaptador LoRA en el codificador visual y un modulo GazePredictor; muestreo foveado disperso |
| Parametros totales | 4B (modelo base) mas 2.587.169 parametros del GazePredictor; LoRA de rango 32 sobre 27 bloques visuales y mergers DeepStack |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en PyTorch, no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (`vision_lora.pt`, `predictor.pt`) compatibles con `weights_only=True`; requiere el base Qwen/Qwen3-VL-4B-Instruct en revision fijada |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct y congela el modelo de lenguaje, el patch stem y la codificacion posicional de la rejilla del ViT. Sobre esa base se entrena un LoRA de rango 32 (`lora_alpha = 64`) en los 27 bloques visuales y en los mergers DeepStack (5.188 actualizaciones en la etapa 1). En la etapa 2 se entrena un GazePredictor de 2.587.169 parametros (`feature_dim = 2048`, bloques ViT `[14, 8]`, `pixels = 16384`, `alpha = 0.43`, 10.000 actualizaciones) que predice donde mirar dentro de cada par de fotogramas.

El mecanismo de muestreo usa un perfil de densidad de Cauchy mapeado por un flujo de densidad de tipo Moser que preserva bordes, con un presupuesto de 64 parches y 16 tokens visuales del LLM por par de fotogramas, a un intervalo nominal de 0,6 s entre pares. La adquisicion es independiente de la pregunta: la representacion del clip se calcula una vez y se reutiliza en consultas posteriores. Los pesos se verifican por SHA-256 contra la revision `ebb281ec70b05090aa6165b016eac8ec08e71b17` del modelo base. El conjunto de entrenamiento es Ocula-ASP/Ocula-Train.

## Capacidades

- Comprension de video y respuesta a preguntas sobre video (video question answering) en modo texto a texto.
- Percepcion visual dispersa y activa guiada por mirada, con presupuesto visual fijo y reutilizable por clip.
- Razonamiento sobre acciones, interacciones de objetos y detalles finos en escenas de video.
- Lectura de texto en video (OCR de video), segun el benchmark MME-VideoOCR.
- Comprension de movimiento y de relaciones temporales (MotionBench, TempCompass, NExT-QA).
- Preguntas de opcion multiple con lista de opciones, segun el ejemplo de la model card.
- Capacidades heredadas del base Qwen3-VL-4B-Instruct (generacion de texto, codigo, matematicas, tool calling): no documentadas de forma especifica para este checkpoint.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de videos de vigilancia o industria: el modelo adquiere una representacion del clip una sola vez y permite lanzar multiples preguntas sobre el mismo material sin recodificar, lo que reduce coste en flujos de revision por lotes.
- Video-QA interactivo en aplicaciones de escritorio o asistencia: con 12-16 GiB de VRAM puede ejecutarse en una GPU de consumo y responder preguntas sucesivas sobre un clip ya observado.
- Lectura de etiquetas y texto en video (por ejemplo, cajas y paneles): el rendimiento en MME-VideoOCR (43,75 %) lo hace util para tareas de extraccion de texto en escenas grabadas.
- Descripcion de acciones y deteccion de interacciones de objetos en clips cortos: util para indexado automatico de archivos audiovisuales y generacion de metadatos.
- Preguntas de opcion multiple sobre contenido de video: el pipeline acepta listas de opciones, adecuado para evaluacion automatizada o cuestionarios sobre material grabado.
- Prototipado de investigacion en percepcion visual eficiente: al ser un checkpoint ligero con pesos y digests verificables, sirve para reproducir y comparar estrategias de muestreo (uniforme, centrado, aleatorio) con el mismo presupuesto visual.
- Analisis de movimiento y relaciones temporales en clips deportivos o de manipulacion de objetos, apoyado en los resultados de MotionBench y TempCompass.

## Benchmarks y rendimiento

Precision en video-QA (%) sobre 39.141 preguntas de 12.993 clips, con presupuesto visual por defecto de 64 parches y 16 tokens por par de fotogramas (`alpha = 0.43`, intervalo de 0,6 s). `Uniform` usa los pesos originales de Qwen3-VL-4B-Instruct; `Center`, `Random` y `Ocula` comparten el codificador visual adaptado.

| Metodo | Parches | Tokens | HRVideoBench | MME-VideoOCR | Perception Test | TOMATO | MotionBench | TempCompass | NExT-QA | Video-MME |
| --- | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Uniform | 64 | 1x | 47,00 | 43,06 | 59,60 | 28,77 | 51,73 | **68,29** | 75,54 | 60,48 |
| Center | 64 | 1x | 47,50 | 43,06 | 65,02 | 32,14 | 56,21 | 67,34 | 78,11 | 60,15 |
| Random | 64 | 1x | 46,50 | 42,93 | 65,71 | 32,01 | 55,99 | 66,84 | 77,86 | 60,19 |
| **Ocula** | **64** | **1x** | **48,00** | **43,75** | **66,77** | **33,69** | **56,29** | 67,34 | **78,81** | **60,59** |

Ocula supera a `Center` en 7 de 8 benchmarks (empata en TempCompass), a `Random` en los 8 y a `Uniform` en 7 de 8.

## Requisitos de hardware

- VRAM estimada: cabe en GPUs de 12-16 GiB con `--runtime auto` (CUDA Graphs) o `--runtime reference`, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria indicado, GPUs de 12-16 GiB como RTX 4080, RTX 4090 o A100 son compatibles en principio.
- GPU de consumo: si, segun el rango de 12-16 GiB indicado por el autor.
- Opciones de despliegue: pipeline `OculaPipeline` del repositorio hku-sail/Ocula (Python >= 3.11, PyTorch >= 2.8, transformers == 4.57.6) y script de demo `python -m scripts.demo --model 4B`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque visual | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Ocula-Qwen3-VL-4B | 4B + 2,59M (GazePredictor) | no disponible | Muestreo foveado disperso, 64 parches / 16 tokens por par de fotogramas | Apache-2.0 | Checkpoint LoRA + predictor en HF |
| Ocula-Qwen3-VL-8B | 8B | no disponible | Mismo esquema de muestreo y receta de entrenamiento | Apache-2.0 | Checkpoint en HF |
| Qwen3-VL-4B-Instruct (Uniform) | 4B | no disponible | Rejilla visual uniforme completa | Apache-2.0 | Modelo base en HF |

El 4B se diferencia del 8B por la mitad de parametros del modelo de lenguaje con el mismo presupuesto visual, y del base Uniform por el codificador visual adaptado y el muestreo guiado por mirada, con mejoras de hasta 1,00 puntos en HRVideoBench y 7,17 puntos en Perception Test.

## Limitaciones y advertencias

- El checkpoint no incluye el modelo base: requiere descargar Qwen/Qwen3-VL-4B-Instruct en la revision exacta `ebb281ec70b05090aa6165b016eac8ec08e71b17`; los digests SHA-256 se verifican y cualquier otra revision rompe la carga.
- Dependencia estricta de versiones: Python >= 3.11, PyTorch >= 2.8 y transformers == 4.57.6, lo que limita la integracion con stacks mas recientes.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte en vLLM, llama.cpp, Ollama o TGI.
- El presupuesto visual fijo (64 parches, 16 tokens por par de fotogramas) puede perder informacion en escenas con muchos objetos pequenos o texto fino; el rendimiento en MME-VideoOCR es el mas bajo de la tabla (43,75 %).
- En TempCompass no supera al muestreo uniforme (67,34 frente a 68,29), lo que indica que la seleccion dispersa puede penalizar ciertas tareas de comprension temporal.
- Sesgos conocidos y riesgo de alucinacion: no documentados de forma especifica; hereda los del modelo base Qwen3-VL-4B-Instruct.
- Idiomas soportados: no disponibles.
- Uso comercial: permitido por Apache-2.0, sujeto a los terminos del modelo base, tambien Apache-2.0.
- `inference: false` en los metadatos de la model card; el uso requiere el pipeline del repositorio de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-4B
- Pagina del proyecto: https://ocula-asp.github.io/
- Paper (arXiv:2612.02359): https://arxiv.org/abs/2612.02359
- Codigo (hku-sail/Ocula): https://github.com/hku-sail/Ocula
- Checkpoint 8B: https://huggingface.co/Ocula-ASP/Ocula-Qwen3-VL-8B
- Datos de entrenamiento: https://huggingface.co/datasets/Ocula-ASP/Ocula-Train
- Coleccion: https://huggingface.co/collections/Ocula-ASP/ocula-6b115964a830efa7fab9bd80
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
