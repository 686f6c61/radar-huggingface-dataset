# Xylolabs/Nanbeige4.3-3B-MLX-3bit

## Resumen

Nanbeige4.3-3B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base lo desarrolla Nanbeige y tiene 3.000 millones de parametros; esta variante reduce el peso del repositorio a 2,36 GB, lo que permite ejecutar un modelo de 3B en equipos con memoria unificada limitada.

La cuantizacion se ha realizado con OBS (Optimal Brain Surgeon) de dos bucles conjuntos, segun indica el autor en la model card. Es relevante porque demuestra que la cuantizacion a 3 bits con tecnicas de segundo orden mantiene una fidelidad razonable frente a BF16: el acuerdo top-1 medio ronda el 80 % y la KL media es de 0,252, aunque con una perdida notable respecto a las variantes de 4, 6 y 8 bits del mismo catalogo.

El modelo esta pensado para generacion de texto conversacional en local, con licencia Apache 2.0 y soporte de `trust_remote_code` por requerir codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B, codigo personalizado) |
| Parametros totales | 3B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (OBS, 2-loop joint OBS); existen variantes 4, 6 y 8 bits y GGUF/NVFP4 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Nanbeige4.3-3B en la informacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. La model card de esta variante solo indica que se trata de una conversion a MLX del modelo base y que la cuantizacion se ha aplicado con OBS (Optimal Brain Surgeon) de dos bucles conjuntos, una tecnica de cuantizacion post-entrenamiento basada en correccion de segundo orden.

Tampoco se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La evaluacion publicada se ha realizado en una NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) comparando frente a BF16 en WikiText-2, conversacion y texto reservado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Plantilla de chat aplicable mediante `tokenizer.apply_chat_template`.
- Razonamiento y codigo: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado (`custom_code`).

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede cargarse con `mlx-lm` en un Mac con Apple Silicon y gestionar conversaciones de chat mediante la plantilla de chat incluida, con un peso en disco de 2,36 GB.
- Prototipado rapido de aplicaciones de texto en portatiles: al caber en memoria unificada de equipos consumer, permite iterar sobre prompts y plantillas sin GPU dedicada.
- Evaluacion de cuantizacion en pipelines de investigacion: sirve como punto de comparacion a 3 bits frente a las variantes 4, 6 y 8 bits del mismo autor, con metricas KL y top-1 publicadas.
- Generacion de texto offline en entornos sin conexion: al ser un modelo local sin dependencia de API, es adecuado para demos y pruebas de concepto en dispositivos Apple.
- Clasificacion y resumen de texto corto: con 3B de parametros y cuantizacion agresiva, es util para tareas de baja exigencia donde prima el consumo de memoria sobre la precision.
- Integracion en aplicaciones Swift/Python sobre MLX: el formato MLX permite cargar el modelo directamente desde `mlx-lm` o desde el ecosistema MLX en apps nativas de Apple.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 (KL y acuerdo top-1) para las cuatro variantes MLX del mismo autor, medidas en NVIDIA H200 con MLX CUDA:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |
| MLX 3-bit | 2,36 GB | 0,299767 | 78,58 % | 0,166858 | 83,90 % | 0,289334 | 78,40 % | 0,251986 | 24/33 + 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad de la cuantizacion, no calidad absoluta del modelo.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 2,36 GB en disco; en inferencia se necesita aproximadamente esa cantidad mas la cache KV y overhead de runtime, por lo que encaja en equipos con 8 GB o mas de memoria unificada.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1, M2, M3, M4). El autor ha medido en NVIDIA H200 con MLX CUDA, pero el caso de uso principal es Mac.
- Cabe en GPU consumer: si, en Mac con Apple Silicon y memoria unificada de 8 GB o superior; en GPU NVIDIA consumer no es el formato nativo (habria que usar la variante GGUF o NVFP4 del mismo autor).
- Opciones de despliegue: `mlx-lm` (libreria principal), y para otros entornos las variantes GGUF (llama.cpp/Ollama) y NVFP4 publicadas por Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-3bit (este) | 3B | no disponible | 3 bits MLX | Apache 2.0 | Hugging Face, `mlx-lm` |
| Nanbeige4.3-3B-MLX-4bit | 3B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, `mlx-lm` |
| Nanbeige4.3-3B-MLX-8bit | 3B | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face, `mlx-lm` |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida significativa de fidelidad: KL media de 0,252 y acuerdo top-1 del 78-84 %, muy por debajo de las variantes de 4, 6 y 8 bits.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado, lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de usarlo en produccion.
- El formato MLX esta orientado a Apple Silicon; en otros entornos hay que recurrir a las variantes GGUF o NVFP4 del mismo autor.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible, por lo que no pueden evaluarse riesgos de alucinacion ni cobertura linguistica.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- El modelo base es de 3B parametros: no es adecuado para tareas que requieran razonamiento complejo o contextos muy largos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
