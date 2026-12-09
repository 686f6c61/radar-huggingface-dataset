# Xylolabs/ETA0-preview-27B-1204-MLX-4bit

## Resumen

ETA0-preview-27B-1204-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal ETA0-preview-27B-1204, desarrollado por el equipo OpenMOSS y publicado por Xylolabs. El modelo base es un derivado afinado de Qwen3.8-27B que continua el entrenamiento del checkpoint step6000 de ETA0-preview-27B con 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en XML. La version aqui descrita es la conversion a MLX 4-bit realizada por Xylolabs mediante una tecnica propietaria de cuantizacion (Full-Hessian OBS con refit de escalas y sesgos por Gauss-Seidel), pensada para ejecucion en Apple Silicon.

El modelo resuelve tareas de generacion de texto e imagen-a-texto (pipeline image-text-to-text), con soporte para tool calling en formato XML y una ventana de contexto declarada de 262.144 tokens. Con 27.356 millones de parametros totales y un peso de repositorio de 17,4 GB, esta pensado para desarrolladores que quieren desplegar un modelo multimodal de ~27B en equipos con memoria unificada de Apple, sin GPU dedicada.

Su relevancia actual radica en que ofrece una alternativa cuantizada de alta fidelidad (KL de 0,016 en WikiText-2 respecto a la referencia BF16) para un modelo multimodal con contexto muy largo y soporte de herramientas, manteniendo la torre de vision en BF16 sin perdida. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 18 shards en el modelo base; repo de 17,4 GB |

## Arquitectura y entrenamiento

El modelo base emplea la clase `Qwen3_5ForConditionalGeneration` de Transformers (version registrada 5.12.1), lo que indica una arquitectura transformer multimodal con torre de vision y modelo de lenguaje, derivada de Qwen3.8-27B. Incluye 333 tensores de vision de 27 capas (`qwen3_5_vision`) que en esta cuantizacion MLX se conservan en BF16 sin perdida. El checkpoint publicado corresponde a `hf-step-0001575` de una ejecucion de continuacion sobre el step6000 original, con 1.575 pasos adicionales entrenados especificamente con datos de tool calling en XML.

La cuantizacion aplicada por Xylolabs usa Full-Hessian OBS (Optimal Brain Surgeon) combinado con un refit de escalas y sesgos por Gauss-Seidel, y una reconstruccion por bloques. El autor reporta que el resultado mantiene una divergencia KL de 0,016096 frente a la referencia BF16 en WikiText-2, con una concordancia top-1 del 94,54%, y que el tool calling en XML funciona correctamente. No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen a texto (pipeline image-text-to-text), con torre de vision conservada en BF16.
- Tool calling / function calling en formato XML, reforzado mediante los 1.575 pasos de entrenamiento adicionales.
- Razonamiento multi-paso y uso en agentes, segun el enfasis del entrenamiento en tool calling.
- Contexto largo de hasta 262.144 tokens configurados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes con tool calling en produccion: el entrenamiento adicional sobre datos XML y la verificacion de tool-call OK del autor lo hacen adecuado para orquestar APIs y funciones en flujos automatizados.
- Asistentes multimodales en local para Apple Silicon: al estar en MLX 4-bit y ocupar 17,4 GB, permite desplegar un modelo de 27B con vision en un Mac con memoria unificada suficiente, sin GPU dedicada.
- Analisis de documentos e imagenes: la torre de vision en BF16 sin perdida permite extraer texto y describir contenido de capturas, diagramas o formularios en pipelines de digitalizacion.
- Procesamiento de contextos largos: con 262.144 tokens configurados se puede usar para resumir o consultar repositorios de documentacion extensos, siempre que la memoria del runtime lo permita.
- Prototipado de agentes de investigacion: la combinacion de razonamiento multi-paso y tool calling facilita construir asistentes que consultan fuentes externas y encadenan acciones.
- Chat de soporte tecnico con historial extenso: el contexto largo y la generacion conversacional permiten mantener conversaciones multi-turno con mucho historial previo.
- Evaluacion comparativa de cuantizaciones: las variantes 3, 4, 6 y 8 bits publicadas por el autor permiten medir el compromiso entre tamano y fidelidad (KL) para elegir el nivel adecuado en cada despliegue.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor, medidos frente a la referencia BF16 en GPU (control self-KL 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 |
| MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 |
| MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 |
| MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que las puntuaciones de evaluacion del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada.

## Requisitos de hardware

- VRAM/memoria estimada: 17,4 GB para los pesos 4-bit; se requiere memoria adicional para el contexto y el runtime de MLX.
- Plataforma: Apple Silicon con `mlx-lm` 0.32.2 o superior; no es un formato para GPU NVIDIA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este formato MLX; para esas GPUs habria que usar el modelo base BF16 o convertirlo a otro formato.
- Cabe en equipos Apple con memoria unificada de 24 GB o superior en la practica; con 32 GB o mas se dispone de margen para contexto largo.
- Opciones de despliegue: `mlx-lm` 0.32.2+; no se indica soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| ETA0-preview-27B-1204-MLX-4bit (este) | 27,36B | 262.144 | MLX 4-bit | Apache 2.0 | 17,4 GB, vision BF16, tool calling XML |
| ETA0-preview-27B-1204-MLX-3bit | 27,36B | 262.144 | MLX 3-bit | Apache 2.0 | 14,6 GB, KL 0,061, para memoria limitada |
| ETA0-preview-27B-1204-MLX-6bit | 27,36B | 262.144 | MLX 6-bit | Apache 2.0 | 23,4 GB, KL 0,0018 |
| ETA0-preview-27B-1204-MLX-8bit | 27,36B | 262.144 | MLX 8-bit | Apache 2.0 | 29,7 GB, KL 0,0005 |
| OpenMOSS-Team/ETA0-preview-27B-1204 (base) | 27,36B | 262.144 | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar, 18 shards |

No se dispone de datos de benchmarks de tareas para comparar con modelos de la competencia de la misma categoria; la comparativa se limita a las variantes de cuantizacion del mismo modelo.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: aunque la fidelidad es alta (KL 0,016 en WikiText-2), existe degradacion medible frente a BF16, especialmente en tareas de chat (KL 0,216).
- El autor advierte explicitamente que las evaluaciones del checkpoint step6000 original no deben atribuirse a este modelo sin una evaluacion separada; no hay benchmarks de tareas publicados.
- El limite de contexto de 262.144 tokens es una configuracion, no una garantia de comportamiento correcto en todas las longitudes; la capacidad real depende del runtime y la memoria.
- Formato MLX exclusivo para Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE y las condiciones del modelo base y de Qwen3.8-27B del que deriva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit/blob/main/BENCHMARKS.md
