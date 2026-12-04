# netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-2.5bit es una compilacion cuantizada para Apple Silicon del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades de vision-lenguaje desarrollado por el equipo Qwen de Alibaba Group. Esta version, publicada por NetProjects el 4 de diciembre de 2026, aplica una cuantizacion selectiva denominada LayerFit que asigna precision variable segun la sensibilidad medida de cada capa, reduciendo el peso de los pesos a 27,8 GB en seis fragmentos.

El modelo base declara 35B parametros con 3B activos por token, e incorpora ademas una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. El repositorio real de safetensors suma 56.823.261.843 parametros, lo que refleja la inclusion de esos componentes adicionales. La cuantizacion emplea 2 bits en los expertos enrutados, 3 bits en las proyecciones descendentes de los 16 expertos mas sensibles y 8 bits en las rutas siempre activas (atencion, expertos compartidos, mezcladores de hiperconexion, embeddings y cabeza de salida).

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de gran tamano en hardware de Apple Silicon consumer o de gama alta, algo inviable con los pesos BF16 originales. El precio es una perdida de fidelidad medible frente al modelo original: 76,7 % de acuerdo top-1 en texto y codigo y 83,8 % en respuestas de chat, con divergencia KL media de 0,283 y 0,353 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje, atencion hibrida (full + linear attention), hiperconexiones y cabeza MTP; cuantizacion LayerFit |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de 20B y cabeza MTP; el modelo base se describe como 35B) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits efectivos: expertos enrutados a 2 bits (grupo 64), down-projections a 3 bits en 16 capas sensibles, rutas siempre activas a 8 bits, tabla n-gram a 4 bits afín (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX), 6 fragmentos, 27,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados de los que se activan 8 por token, lo que da 3B parametros activos sobre 35B totales. Incorpora atencion hibrida que combina atencion completa y atencion lineal, mezcladores de hiperconexion, una tabla de embeddings n-gram de 20B parametros y una cabeza de prediccion multi-token (MTP) nativa. El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen ademas de texto. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta compilacion es la cuantizacion LayerFit: se asignan bits segun la sensibilidad medida de cada capa, con calibracion sobre los pesos BF16 originales usando 1.024 muestras de calibracion de 512 tokens, una capa a la vez, y redondeo mediante matriz de importancia. Se construyo con oMLX 0.8.5 en modo mejorado con calibracion en streaming. La tabla n-gram de 12,8 GB se cuantiza a 4 bits afín con grupo 32 y puede mapearse en memoria. El runtime necesario no esta en mlx-lm ni mlx-vlm estandar; se distribuye con la instalacion Homebrew de oMLX 0.8.5 e incluye un runner offline `run_qwen4.py` con decodificacion greedy y una peticion a la vez.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen (pipeline image-text-to-text): respuesta a preguntas visuales, como identificar formas o colores en una imagen.
- Generacion de codigo, segun el conjunto de evaluacion de texto y codigo reportado por el autor.
- Tool calling / function calling estructurado: la model card confirma que el paquete paso una llamada a herramienta estructurada y el uso del resultado devuelto.
- Uso de resultados de herramientas en el flujo de respuesta.
- Prediccion multi-token mediante cabeza MTP nativa del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en 27,8 GB de pesos y puede servirse con oMLX 0.8.5, lo que permite disponer de un MoE multimodal sin depender de la nube ni de GPUs dedicadas.
- Preguntas y respuestas sobre imagenes en escritorio: con el runner incluido se puede enviar una imagen y una pregunta textual (por ejemplo, identificar la forma azul) para tareas de inspeccion visual sencilla o accesibilidad.
- Automatizacion de flujos con herramientas: al soportar tool calling estructurado, se puede integrar en agentes que consulten APIs, ejecuten comandos o recuperen datos y luego redacten la respuesta con el resultado.
- Prototipado de agentes multi-paso en local: la combinacion de contexto conversacional y llamada a herramientas permite construir bucles de razonamiento y accion sin coste de inferencia por token en la nube.
- Generacion y revision de codigo en entornos de desarrollo sobre macOS: util para autocompletado, explicacion de fragmentos y refactorizacion en un equipo de sobremesa o portatil de gama alta.
- Evaluacion comparativa de cuantizaciones: al existir builds de 2,5, 3, 4 y 5 bits del mismo modelo, sirve para medir el compromiso entre calidad y memoria en hardware Apple antes de fijar una version en produccion.
- Procesamiento por lotes offline: el runner `run_qwen4.py` con decodificacion greedy y una peticion a la vez es adecuado para tareas batch no interactivas donde prima la reproducibilidad sobre el throughput.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica una medicion de fidelidad frente a los pesos BF16 originales con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 76,7 % | 0,283 |
| Respuestas de chat (12 prompts) | 451 | 83,8 % | 0,353 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,8 GB de pesos en 6 fragmentos; se necesita memoria unificada suficiente para pesos, cache KV y overhead del runtime, por lo que en la practica conviene disponer de 32 GB o mas.
- Hardware objetivo: Apple Silicon (MLX). Probado por el autor con oMLX 0.8.5; no se especifica el chip concreto empleado.
- GPU NVIDIA: no soportado por esta compilacion, que depende del runtime MLX y de oMLX.
- Cabe en consumer: si, en equipos Apple Silicon con memoria unificada de 32 GB o superior; no es ejecutable en GPUs consumer NVIDIA con este formato.
- Opciones de despliegue: oMLX 0.8.5 (Homebrew, `jundot/omlx/omlx`) o el runner offline `run_qwen4.py` incluido en el repositorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el soporte Qwen4 no esta en mlx-lm ni mlx-vlm estandar.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2, instaladas en un directorio local y cargadas con PYTHONPATH.
- Latencia y throughput: no disponibles. El runner opera con decodificacion greedy y una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-2.5bit (este) | 56,8B totales / 3B activos | no disponible | 2,5 bits MLX | Apache 2.0 | Hugging Face, requiere oMLX 0.8.5 |
| Qwen4-35B-A3B-LayerFit-MLX-3bit | mismo base | no disponible | 3 bits MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | mismo base | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-LayerFit-MLX-5bit | mismo base | no disponible | 5 bits MLX | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los builds de 3, 4 y 5 bits ni de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad frente al BF16: solo el 76,7 % de acuerdo top-1 en texto y codigo y el 83,8 % en chat, con KL media de 0,283 y 0,353. No es equivalente al modelo completo en tareas sensibles a la precision.
- Riesgo de alucinacion: la cuantizacion agresiva a 2 bits en los expertos enrutados puede aumentar la deriva en dominios poco representados en la calibracion.
- Soporte limitado de runtime: requiere oMLX 0.8.5 y no funciona con mlx-lm, mlx-vlm, vLLM, llama.cpp, Ollama ni TGI. La integracion en produccion depende de un ecosistema reducido.
- Rendimiento: el runner incluido hace decodificacion greedy y una peticion a la vez; no hay datos de throughput ni de latencia para cargas concurrentes.
- Idiomas: no se especifican los idiomas soportados ni la calidad por idioma tras la cuantizacion.
- Contexto: no se indica la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas.
- Sesgos: no hay informacion sobre evaluaciones de sesgo o seguridad del modelo base ni de esta compilacion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group ni al equipo Qwen; conviene conservar el archivo LICENSE y la atribucion incluida.
- Fecha y trazabilidad: el modelo se publica el 4 de diciembre de 2026 y el modelo base se referencia por revision concreta (`849378c8db0d4537b7c6731738147378729d8920`); cambios posteriores en el upstream no estan cubiertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build de 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
