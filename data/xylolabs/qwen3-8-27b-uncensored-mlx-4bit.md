# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo Qwen/Qwen3.8-27B al que se le han eliminado los rechazos mediante una proyeccion sin entrenamiento. El modelo base es un modelo denso de 27.000 millones de parametros desarrollado por Qwen (Alibaba), de tipo vision-lenguaje nativo, y esta publicado en el repositorio de Hugging Face de Xylolabs con licencia Apache 2.0. El formato y la libreria (MLX, `mlx-vlm`) implican que la inferencia esta orientada a equipos Apple Silicon con memoria unificada.

El modelo resulta relevante porque combina tres factores poco habituales: un contexto nativo de 262.144 tokens extensible hasta 1.000.000, capacidad multimodal de imagen y video, y un modo de razonamiento configurable por peticion (`reasoning_effort`, `preserve_thinking`). Esta variante concreta anade la supresion de negativas del modelo de lenguaje, manteniendo intacta la torre de vision en BF16, y reduce el peso total del repositorio a 17,7 GB.

La cuantizacion no es gratuita: segun las mediciones del autor, la version de 4 bits se aleja mas del modelo BF16 original que la version de 8 bits, con una divergencia KL media de 0,0256 frente a 0,0012, y una concordancia top-1 del 93,35% frente al 98,73%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causual language model con encoder de vision, hibrida: Gated DeltaNet (atencion lineal) y Gated Attention, con layout 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B en el modelo base; repo de 17,7 GB en 4 bits |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | 4 bits MLX (tamano de repo 17,7 GB); el encoder de vision permanece en BF16 |
| Idiomas soportados | no disponible (la ficha de Hugging Face indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX, 4 ficheros; precision MLX 4 bits; requiere `mlx-vlm` >= 0.8.6 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con encoder de vision acoplado, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La configuracion del lenguaje incluye 64 capas, dimension oculta de 5120, embedding de 248.320 entradas (con padding), dimension intermedia de FFN de 17.408 y salida LM de 248.320. El bloque Gated DeltaNet usa 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; el bloque Gated Attention usa 24 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. Ademas se entrena con Multi-Token Prediction (MTP) multi-paso.

La variante publicada es una cuantizacion de 4 bits en MLX realizada sobre una version ya "uncensored" del modelo, con los rechazos eliminados mediante una proyeccion que no requiere entrenamiento. Segun la model card, el proceso de eliminacion de rechazos se rehizo el 22 de diciembre de 2026 con un pase que se mantiene mas cerca del modelo original, y esta recompilacion es la que incluye el encoder de vision y funciona en `mlx-vlm`. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activado por defecto y desactivable por peticion.
- Control flexible del pensamiento: `reasoning_effort` para ajustar la profundidad de razonamiento y `preserve_thinking` para conservar el contexto de razonamiento de mensajes historicos.
- Comprension de imagenes y videos de forma nativa (pipeline `image-text-to-text`), desde diagramas tecnicos y documentos hasta videos de horas de duracion, segun la documentacion de Qwen3.8.
- Tareas de codigo, trabajo profesional, investigacion y tareas agenticas de horizonte largo: planificacion autonoma y uso de retroalimentacion del entorno.
- Soporte de ejecucion agentica y multi-paso, con compatibilidad declarada con arneses y herramientas de desarrollo populares.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.
- Soporte de tool calling / function calling: no declarado explicitamente para el modelo base en la informacion disponible; la documentacion citada menciona herramientas integradas solo para la version alojada en Qwen Cloud.

## Casos de uso

- Asistente de analisis de documentos e imagenes en local: el modelo acepta imagen y texto de entrada, por lo que puede extraer informacion de esquemas, capturas o informes escaneados junto con preguntas de texto, sin salida a la nube al ejecutarse en MLX sobre Apple Silicon.
- Procesamiento de video de larga duracion: con un contexto nativo de 262.144 tokens, es viable resumir o consultar videos de hasta horas de duracion junto con transcripciones largas en una misma ventana.
- Razonamiento multimodal sobre diagramas STEM: la combinacion de vision y modo de razonamiento con `reasoning_effort` permite ajustar el coste de razonamiento cuando se trabaja sobre problemas matematicos o de ingenieria con figuras.
- Pipelines de agentes locales en Mac: el agente puede planificar y ejecutar tareas multi-paso con retroalimentacion del entorno; la ejecucion en MLX evita depender de APIs externas y permite conservar el contexto de razonamiento entre turnos con `preserve_thinking`.
- Generacion y revision de codigo en un flujo de desarrollo offline: el modelo base declara mejoras en codigo y compatibilidad con arneses de desarrollo; en cuantizacion de 4 bits encaja en equipos de 32 GB de memoria unificada, escenario habitual para desarrollo en portatiles Apple.
- Analisis de conversaciones y correos con contexto largo: la ventana extensible hasta 1.000.000 de tokens permite cargar historiales extensos y consultar detalles concretos sin troceado agresivo.
- Prototipado de asistentes sin filtros de rechazo: para evaluacion interna de modelos abliterados en investigacion, la variante permite estudiar el efecto de la eliminacion de rechazos manteniendo el encoder de vision sin cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU, HumanEval ni similares para esta cuantizacion concreta en la informacion disponible. La model card publica dos tablas distintas: rendimiento del modelo base en BF16 antes de cuantizar, y fidelidad de la cuantizacion respecto al modelo sin censura en BF16.

Resultados del modelo (BF16, modo pensamiento desactivado):

| Version | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,63% | 88,63% | 72,78% | 76,07% | 80,41% |
| Uncensored | 82,92% | 87,95% | 72,44% | 78,13% | 82,62% |

Fidelidad de la cuantizacion MLX medida en PyTorch sobre NVIDIA H200 frente al modelo sin censura en BF16, con ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out):

| Build | Tamano | Wiki KL | Chat KL | Held-out KL | KL media | Top-1 media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |

Los datos de refusals antes y despues, asi como el metodo, estan segun el autor en `BENCHMARKS.md` y `accuracy-by-size.csv`. No hay resultados de HumanEval ni de benchmarks agenticos en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 17,7 GB, de modo que el autor recomienda un Mac con Apple Silicon y al menos 32 GB de memoria unificada. La cuantizacion es exclusiva de MLX, por lo que la ejecucion se plante sobre Apple Silicon; no se indican cifras de VRAM para GPU NVIDIA.
- GPU recomendadas: no aplica para el formato MLX. El encoder de vision permanece en BF16, por lo que anade una carga adicional sobre la cifra de pesos en 4 bits.
- Cabe en GPU de consumo: no en el sentido habitual (CUDA); si en Mac con 32 GB o mas de memoria unificada. Dentro de la informacion disponible no se detalla compatibilidad con GPU de consumo NVIDIA para este repositorio.
- Opciones de despliegue: `mlx-vlm` (>= 0.8.6) mediante `python -m mlx_vlm.generate`. vLLM, llama.cpp, Ollama y TGI no aplican al formato MLX; el modelo base en Transformers si es compatible con Transformers, vLLM, SGLang y TokenSpeed segun la documentacion de Qwen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B denso, 17,74 GB en 4 bits | 262.144 (hasta 1.000.000) | Imagen y texto | KL media 0,0256 y top-1 93,35% frente a BF16 sin censura | Apache 2.0 | MLX, `mlx-vlm` |
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B denso, 29,50 GB en 8 bits | 262.144 (hasta 1.000.000) | Imagen y texto | KL media 0,0012 y top-1 98,73% frente a BF16 sin censura | Apache 2.0 | MLX, `mlx-vlm` |
| hletrd/Qwen3.8-27B-Uncensored (BF16) | 27B denso | 262.144 (hasta 1.000.000) | Imagen y texto | Referencia sin cuantizar | Apache 2.0 | Pesos BF16 |
| Qwen/Qwen3.8-27B | 27B denso | 262.144 (hasta 1.000.000) | Imagen y texto | MMLU 82,63%, GSM8K 88,63%, IFEval 80,41% | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |

La diferencia fundamental entre el modelo original y la variante sin censura es la supresion de negativas: el modelo sin censura puntua ligeramente por encima en MMLU (82,92% frente a 82,63%) y por debajo en GSM8K (87,95% frente a 88,63%). La eleccion entre 4 bits y 8 bits es un compromiso directo entre 17,74 GB y 29,50 GB de peso frente a un alejamiento del BF16 de orden distinto: la KL media es unas 21 veces mayor en la version de 4 bits.

## Limitaciones y advertencias

- La eliminacion de rechazos es intencionada y afecta al comportamiento del modelo: produce respuestas que el modelo original rechazaria, con responsabilidad de uso sobre quien despliega. Conviene evaluar el comportamiento en los dominios concretos de produccion.
- La cuantizacion de 4 bits degrada la fidelidad respecto a BF16 de forma medible: KL media 0,0256 y top-1 93,35%, frente a 0,0012 y 98,73% en la version de 8 bits. En tareas sensibles a la precision (codigo, matematicas) esa perdida puede ser relevante.
- La medicion de fidelidad se hizo en PyTorch sobre H200 y no ejecutando los pesos MLX, por lo que las cifras no capturan posibles diferencias del backend MLX.
- El campo de idiomas soportados no esta declarado en la ficha del repositorio, de modo que el multilingue no esta verificado para esta publicacion.
- La muestra de evaluacion del modelo minimo es pequena: siete respuestas en el recuento de "Answers" y ventanas de 512 tokens en las mediciones de KL, lo que limita la generalizacion de las cifras.
- Licencia Apache 2.0 compatible con uso comercial, heredada del modelo original; no obstante, el uso de una variante sin filtros de rechazo puede implicar obligaciones de moderacion o cumplimiento en productos orientados al publico.
- El repositorio esta asociado a macOS/Apple Silicon por su formato MLX; no es directamente desplegable en infraestructura CUDA sin una reconversion.
- Riesgo de alucinacion y sesgos: no se publican analisis de sesgo ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Repositorio citado en la model card (MLX 4-bit): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Pesos completos BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentacion de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Documentos citados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE` (en el repositorio)
