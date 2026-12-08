# Xylolabs/Qwen3.5-2B-MLX-8bit

## Resumen

Qwen3.5-2B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion sobre Apple silicon mediante la libreria `mlx-lm`. El modelo base es un transformer de la familia Qwen3.5 con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones), orientado a generacion de texto y conversacion. Esta version conserva unicamente los pesos de texto: el autor indica explicitamente que la torre de vision y el bloque MTP (multi-token prediction) del modelo original quedan fuera de esta conversion.

La relevancia de esta ficha radica en su naturaleza de artefacto derivado: no introduce arquitectura ni entrenamiento nuevos, sino que ofrece una cuantizacion de 8 bits con una fidelidad muy alta respecto a la referencia BF16 (KL de 0,000400 en WikiText-2 y 98,76 % de acuerdo top-1). Para desarrolladores que trabajan en Mac con memoria unificada, esto permite ejecutar un modelo de ~1,9 mil millones de parametros en un fichero de 2,0 GB con perdida de calidad practicamente despreciable frente al original.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para despliegues locales en equipos Apple silicon. La informacion publicada no detalla la composicion del dataset de entrenamiento ni los idiomas soportados por el modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); cuantizacion MLX de 8 bits |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta publicacion); el autor ofrece tambien 3, 4 y 6 bits en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B es un transformer de la familia Qwen3.5 con aproximadamente 1,88 mil millones de parametros. Esta publicacion no entrena ningun modelo: aplica cuantizacion de 8 bits sobre los pesos de texto del original y los empaqueta en el formato nativo de MLX. El autor senala que la torre de vision y el bloque MTP (multi-token prediction) del modelo base no se incluyen en esta conversion, de modo que el artefacto resultante es exclusivamente de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion; estos datos no aparecen en la model card ni en la informacion proporcionada. La innovacion tecnica de esta publicacion es la propia cuantizacion: el autor reporta una divergencia KL muy baja frente a la referencia BF16 (0,000400 en WikiText-2, 0,000457 en el conjunto de chat y 0,000563 en el conjunto held-out), con acuerdos top-1 del 98,76 %, 98,88 % y 98,22 % respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-2B; la model card no las detalla de forma especifica.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en esta publicacion, ya que la torre de vision fue excluida de la conversion.
- Multi-token prediction (MTP): no incluida, el bloque MTP fue excluido.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; depende de las capacidades del modelo base.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto, ejecutandose integramente en memoria unificada de Apple silicon sin depender de la nube, lo que resulta adecuado para prototipos de chatbots privados.
- Generacion de texto en aplicaciones de escritorio para macOS: al usar `mlx-lm`, se integra de forma nativa en herramientas y apps del ecosistema Apple, permitiendo autocompletado, resumenes y redaccion asistida sin conexion.
- Procesamiento por lotes de documentos de hasta 32K tokens: la ventana de contexto permite resumir o extraer informacion de articulos, informes o transcripciones en una sola pasada en equipos con memoria unificada amplia.
- Evaluacion y experimentacion con cuantizacion: investigadores pueden comparar la fidelidad de las variantes de 3, 4, 6 y 8 bits del mismo autor usando las metricas KL y top-1 publicadas, para elegir el equilibrio tamano/calidad adecuado.
- Desarrollo de pipelines de generacion de codigo asistida: aunque no se documenta tool calling, el modelo puede emplearse como motor de autocompletado o generacion de fragmentos de codigo en editores locales sobre Mac.
- Fine-tuning ligero o destilacion sobre el artefacto cuantizado: util para experimentar con adaptadores o tecnicas de post-entrenamiento en entornos con recursos limitados, partiendo de una base de alta fidelidad respecto al BF16.
- Despliegue de demos offline en ferias o entornos sin red: el fichero de 2,0 GB cabe en practicamente cualquier Mac reciente con memoria unificada, facilitando demostraciones sin infraestructura cloud.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,00 GB | 0,000400 | 98,76 % | 0,000457 | 98,88 % | 0,000563 | 98,22 % |
| Xylolabs MLX 6-bit | 1,530 GB | 0,003406 | 95,65 % | 0,003778 | 96,65 % | 0,004244 | 95,57 % |
| Xylolabs MLX 4-bit | 1,078542 GB | 0,044418 | 87,912 % | 0,044917 | 88,216 % | 0,056776 | 86,118 % |
| Xylolabs MLX 3-bit | 0,824 GB | 0,202989 | 75,69 % | 0,234034 | 75,14 % | 0,286883 | 69,39 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de 8 bits ocupa 2,0 GB; con overhead de ejecucion de `mlx-lm` conviene reservar al menos 3-4 GB de memoria unificada para contexto corto, y mas para aprovechar los 32K tokens de contexto.
- GPU recomendadas: exclusivamente Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que MLX no soporta CUDA ni ROCm.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada; la model card indica explicitamente configuraciones de 128 GB, 256 GB y 512 GB con contexto de 32K.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card), con el comando `mlx_lm.generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria. La comparacion mas directa disponible es con las otras cuantizaciones del mismo autor, ya recogidas en la tabla de benchmarks:

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-2B MLX 8-bit | ~1,88 B | 32K | 2,00 GB | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.5-2B MLX 6-bit | ~1,88 B | 32K | 1,530 GB | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.5-2B MLX 4-bit | ~1,88 B | 32K | 1,078542 GB | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.5-2B MLX 3-bit | ~1,88 B | 32K | 0,824 GB | Apache 2.0 | Hugging Face |

Comparativa con modelos de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision y el bloque MTP del modelo base han sido eliminados: no es posible usar el modelo para tareas multimodales ni para decodificacion especulativa basada en MTP.
- Solo funciona en Apple silicon con `mlx-lm`; no es desplegable en GPUs NVIDIA, AMD ni en CPU convencional mediante las herramientas habituales (vLLM, llama.cpp, Ollama, TGI).
- Sesgos conocidos: no documentados en la model card; al heredarse del modelo base, se aplican los sesgos de este, que no se detallan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de este tamano.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue concreto sin evaluacion adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si el autor anade condiciones adicionales.
- Al ser una cuantizacion, existe una perdida de fidelidad respecto al BF16, aunque en 8 bits es muy baja (KL de 0,000400 en WikiText-2); para tareas de altisima precision podria ser preferible el modelo original.
- La model card no documenta tool calling ni modo thinking; no debe asumirse su disponibilidad en produccion sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
