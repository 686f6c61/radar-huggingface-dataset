# Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-32B-Flash-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo adventists-ai/Sophon-Realtime-32B-Flash-BF16, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base es un transformer de tipo Qwen3 con 32.762.123.264 parametros (aproximadamente 32,8 mil millones), orientado a generacion de texto y conversacion. Esta version concreta no es un modelo nuevo, sino un artefacto de inferencia optimizado que preserva la fidelidad numerica del BF16 original con un coste de memoria notablemente menor.

La relevancia de esta ficha reside en su naturaleza de cuantizacion: permite ejecutar un modelo de 32B en equipos Mac con memoria unificada de 64 GB, algo inviable con los pesos BF16 completos. Xylolabs aplica cuantizacion afin de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que se traduce en una divergencia KL media de 0,001346 frente al modelo de referencia en WikiText-2 y un 98,54 % de acuerdo top-1.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para desarrolladores que trabajan en entornos macOS y necesitan un LLM de gran tamano con contexto de hasta 32K tokens sin depender de GPUs dedicadas. Su publicacion se acompana de una variante de 4 bits calibrada con OBS, lo que facilita elegir el equilibrio entre huella de memoria y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), segun tag `qwen3` |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3 con aproximadamente 32,8 mil millones de parametros. La model card del artefacto cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia al modelo original adventists-ai/Sophon-Realtime-32B-Flash-BF16, que no se incluye en la informacion disponible. El tag `qwen3` sugiere que la arquitectura hereda el diseno de la familia Qwen3, si bien no se confirman detalles como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para reducir la degradacion. La calibracion de la variante de 4 bits emplea el metodo Hessian OBS. La evaluacion se realiza midiendo divergencia KL media y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado, lo que aporta una medida objetiva de fidelidad mas alla de benchmarks de tarea.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3 (no se detallan capacidades especificas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Inferencia nativa en Apple Silicon mediante MLX, con contexto de hasta 32K tokens.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener dialogos multi-turno con hasta 32K tokens de contexto en equipos con 64 GB de memoria unificada, sin conexion a servicios externos, lo que resulta adecuado para prototipado y uso personal con requisitos de privacidad.
- Generacion de texto y redaccion asistida en escritorio: gracias a su fidelidad de 8 bits (98,54 % de acuerdo top-1 frente a BF16), se puede usar como motor de redaccion en herramientas nativas de macOS sin degradacion apreciable respecto al modelo completo.
- Evaluacion de modelos en investigacion: la disponibilidad de una variante 4 bits y otra 8 bits con metricas KL publicadas permite estudiar el impacto de la cuantizacion en la calidad de salida sobre el mismo modelo base.
- Desarrollo y depuracion en local: desarrolladores que trabajan en entornos Apple Silicon pueden ejecutar el modelo con `mlx_lm.generate` para iterar en prompts y plantillas antes de desplegar en infraestructura mayor.
- Procesamiento de documentos largos: con 32K tokens de contexto, el modelo puede resumir o extraer informacion de documentos extensos en una sola pasada, siempre que el contenido quepa en la ventana.
- Base para ajuste fino ligero o experimentacion: al estar en safetensors y con licencia Apache 2.0, sirve como punto de partida para experimentos de adaptacion en el ecosistema MLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tarea como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34,81 GB | 0,001346 | 98,54 % | 0,000927 | 98,88 % |
| Xylolabs MLX 4-bit (OBS) | 18,98 GB | 0,019234 | 94,64 % | 0,013142 | 95,30 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada necesaria: 64 GB para ejecutar la variante de 8 bits con contexto de 32K en MacBook Pro o Mac Studio.
- Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: tambien soportados, con el mismo contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta disenado para Apple Silicon.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Mac con memoria unificada de al menos 64 GB.
- Despliegue: `mlx_lm.generate` (libreria MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-MLX-8bit | 32,8B | 32K | MLX 8 bits (Apple Silicon) | Apache 2.0 | 34,81 GB, KL 0,001346 |
| Sophon-Realtime-32B-Flash-MLX-4bit (OBS) | 32,8B | 32K | MLX 4 bits (Apple Silicon) | Apache 2.0 | 18,98 GB, KL 0,019234 |
| Sophon-Realtime-32B-Flash-BF16 (base) | 32,8B | no disponible | safetensors BF16 | Apache 2.0 (segun tag del derivado) | Referencia de fidelidad |

No se dispone de datos de benchmarks de tarea para comparar con otros modelos de 32B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: aunque el 8 bits es muy fiel (KL 0,001346 en WikiText-2), no es identico al BF16 y puede afectar a tareas sensibles a la precision numerica.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente a los LLM; no se aportan evaluaciones especificas de veracidad.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingue concreto.
- Limitacion de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU generica sin conversion.
- Contexto maximo documentado de 32K tokens; no se indica si el modelo base soporta ventanas mayores.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de un despliegue en produccion.
- El repositorio tiene muy pocas descargas (57) y ningun like en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit/blob/main/BENCHMARKS.md
