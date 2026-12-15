# tsqn/Qwen4-35B-A3B-Uncensored-nvfp4

## Resumen

`tsqn/Qwen4-35B-A3B-Uncensored-nvfp4` es una cuantizacion en precision mixta del checkpoint comunitario Atomic Chat Qwen4-35B-A3B-Uncensored 1.8, derivado a su vez del modelo base `Qwen/Qwen4-35B-A3B`. Se distribuye como safetensors en formato NVFP4 y esta pensada para ejecutar un modelo MoE de gran tamano en hardware con soporte de FP4 (principalmente GPUs NVIDIA Blackwell), reduciendo el peso en disco a 46,9 GB.

El modelo conserva la arquitectura MoE del base (35B parametros totales, 3B activos segun la nomenclatura A3B) y anade una variante "Uncensored" con el filtrado de seguridad reducido. La relevancia actual es doble: por un lado demuestra el flujo de cuantizacion NVFP4 con escalas por bloque de 16 y escalas de activacion estaticas para expertos enrutados; por otro, permite desplegar un modelo multimodal image-text-to-text de 35B en un unico nodo con VRAM limitada.

La ficha se ha redactado unicamente con los metadatos de Hugging Face y la model card del autor; no hay informacion publicada sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo `qwen4_moe`), transformer con expertos enrutados |
| Parametros totales | 35B (segun nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos de lenguaje, FP8 E4M3 en tabla PLE, resto de tensores en precision original (precision mixta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB) |
| Pipeline | image-text-to-text (multimodal) |
| Escalas | Escalas por bloque de 16 y escalas de activacion estaticas en expertos |
| Herramienta de cuantizacion | modelopt (tag del repo) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Checkpoint de origen | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (rama bf16, commit 95e7771) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE identificado en los tags como `qwen4_moe`, con 35B parametros totales y 3B activos por token. La cuantizacion aplicada por el autor es de precision mixta: los expertos de lenguaje enrutados usan NVFP4 con formato W4A4, escalas por bloque de 16 y escalas de activacion estaticas; la tabla PLE (probablemente embeddings posicionales o de capa, segun la nomenclatura del autor) se mantiene en FP8 E4M3; el resto de tensores conserva los bytes de origen del checkpoint BF16. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de ajuste aplicadas por Atomic Chat para producir la variante "Uncensored". Tampoco hay datos sobre innovaciones tecnicas especificas del base Qwen4-35B-A3B. La model card indica que la validacion en el runtime Basalt esta pendiente, lo que sugiere que la cuantizacion NVFP4 no ha sido verificada end-to-end en ese runtime.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto), segun el pipeline declarado.
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen, aunque no verificada en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repo esta vacio).
- Modo "uncensored": filtrado de seguridad reducido respecto al modelo base, segun el nombre del checkpoint.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia multimodal local en GPU Blackwell: el formato NVFP4 W4A4 permite cargar un modelo de 35B en un espacio de 46,9 GB, adecuado para estaciones de trabajo con una RTX 5090 o GPUs de centro de datos con soporte FP4, donde un BF16 equivalente no cabria.
- Analisis de imagenes y documentos con descripcion textual: al ser un pipeline image-text-to-text, puede usarse para generar descripciones, extraer informacion de capturas o responder preguntas sobre imagenes en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Asistente de codigo en IDE con requisitos de baja latencia: los 3B parametros activos reducen el coste por token frente a un modelo denso de 35B, lo que favorece respuestas interactivas en completado y revision de codigo.
- Generacion de contenido creativo sin filtros: la variante "Uncensored" esta orientada a casos donde el filtrado del modelo base resulta restrictivo (ficcion, guiones, roleplay), siempre que el despliegue cumpla la normativa aplicable.
- Prototipado de pipelines de cuantizacion NVFP4: el repo sirve como referencia para validar el flujo modelopt con escalas por bloque de 16 y escalas estaticas en expertos MoE antes de aplicarlo a otros modelos.
- Evaluacion comparativa de calidad tras cuantizacion: util para medir la degradacion de un checkpoint BF16 a NVFP4 en tareas de razonamiento y generacion, aunque el autor no publica datos al respecto.
- Despliegue en servidores con VRAM limitada para un solo nodo: 46,9 GB de pesos deja margen para cache KV en GPUs de 80 GB o en configuraciones de 48 GB, permitiendo servir un modelo MoE grande sin paralelismo tensorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 46,9 GB en disco; se necesita al menos esa cantidad de VRAM mas margen para cache KV y activaciones. Con contexto largo, una GPU de 80 GB es el escenario comodo; en 48 GB el margen sera ajustado.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) por el soporte nativo de FP4/NVFP4. Las GPUs Hopper (H100, H200) y Ada (RTX 4090) no ejecutan NVFP4 de forma nativa y requeririan de-cuantizacion o kernels emulados, con la perdida de rendimiento correspondiente.
- Cabe en consumer GPU: solo en RTX 5090 (32 GB) si se aplica una cuantizacion adicional o se acepta offload; en RTX 4090 (24 GB) no cabe en NVFP4 sin offload a RAM.
- Opciones de despliegue: el runtime Basalt se menciona en la model card con validacion pendiente; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI para este formato NVFP4 concreto.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsqn/Qwen4-35B-A3B-Uncensored-nvfp4 | 35B (3B activos) | no disponible | NVFP4 safetensors | Apache 2.0 | Hugging Face, 50 descargas |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16/FP8/NVFP4) | 35B (3B activos) | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | safetensors | Apache 2.0 | Hugging Face |

La diferencia principal frente al checkpoint de Atomic Chat es el formato: este repo entrega safetensors NVFP4 en lugar de GGUF, lo que facilita la carga en runtimes que consumen safetensors pero puede limitar la compatibilidad con herramientas tipo llama.cpp. Frente al base Qwen4-35B-A3B, la variante "Uncensored" reduce el filtrado de seguridad y la cuantizacion NVFP4 reduce el peso a costa de precision en los expertos.

## Limitaciones y advertencias

- La cuantizacion NVFP4 W4A4 introduce perdida de precision frente al BF16 de origen; no hay evaluacion publicada de la degradacion en tareas de razonamiento o codigo.
- La validacion en el runtime Basalt esta pendiente segun la model card, por lo que el soporte de ejecucion no esta confirmado.
- El recuento de parametros del repo esta marcado como no verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de la nomenclatura del ID.
- La variante "Uncensored" reduce las salvaguardas del modelo base; el despliegue debe acompanarse de politicas de moderacion propias y cumplir la normativa aplicable en el territorio de uso.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni comportamiento en contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y del checkpoint Atomic Chat de origen.
- El repo tiene 50 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- El formato NVFP4 depende de hardware Blackwell; en GPUs anteriores el rendimiento puede degradarse o requerir conversion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tsqn/Qwen4-35B-A3B-Uncensored-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de origen (Atomic Chat GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Rama BF16 del checkpoint de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Rama FP8 del checkpoint de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Rama NVFP4 del checkpoint de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Guia de ejecucion local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
