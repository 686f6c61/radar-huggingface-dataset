# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Qwen3.5-9B-MLX-4bit es una cuantizacion de 4 bits, en formato MLX, de los pesos de texto del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs. El modelo base lo desarrolla el equipo Qwen de Alibaba, y esta version esta pensada especificamente para ejecutarse con `mlx-lm` sobre el framework MLX de Apple en hardware con silicio de Apple (familias M-series y M5). El repositorio ocupa 5,70 GB y contiene 8.953.801.728 parametros totales segun los safetensors.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 9.000 millones de parametros en equipos de sobremesa y portatiles de Apple con memoria unificada moderada, manteniendo un contexto declarado de hasta 256K tokens en las configuraciones recomendadas por el autor. Segun la model card, la torre de vision y la capa MTP del modelo original se han omitido, por lo que esta version es exclusivamente de texto.

El autor publica una tabla de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) para distintas cuantizaciones, lo que facilita elegir el compromiso entre tamano y calidad. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.801.728 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4 bits (este repo); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, `mlx-lm==0.32.2`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer de la familia Qwen3.5. La model card de esta cuantizacion no detalla el numero de capas, la configuracion de atencion ni la composicion del dataset de entrenamiento, por lo que esos datos no estan disponibles. Lo que si se explicita es que esta conversion conserva unicamente los pesos de texto: la torre de vision y la capa MTP (multi-token prediction) del modelo original se han eliminado.

La aportacion tecnica de Xylolabs es el proceso de cuantizacion a 4 bits sobre MLX. Segun el registro de actualizaciones, el 1 de diciembre de 2026 se reemplazaron los pesos de 4 bits, mejorando la divergencia KL en WikiText-2 de 0,063576 a 0,024386, en Chat de 0,067069 a 0,017237 y en held-out de 0,059950 a 0,027930. Para la variante de 3 bits el autor menciona el uso de OBS con Hessiano completo en dos pasadas, refit Gauss-Seidel y reconstruccion por bloques, tecnicas de cuantizacion post-entrenamiento orientadas a minimizar la perdida de calidad. No se documenta en la informacion disponible si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con `mlx_lm.chat`.
- Modo de razonamiento ("thinking") activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` para obtener respuestas directas.
- Capacidades heredadas del modelo base Qwen3.5-9B en razonamiento, codigo y matematicas (no se detallan en la model card de esta cuantizacion).
- Sin vision: la torre de vision se ha eliminado en esta conversion.
- Sin capa MTP: no se incluye la prediccion multi-token del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se listan).

## Casos de uso

- Asistente conversacional local en Mac: con `mlx_lm.chat` se puede desplegar un chatbot multi-turno en un Mac con memoria unificada de 36 GB o mas, aprovechando el contexto de hasta 256K tokens para mantener historiales largos sin truncar.
- Procesamiento de documentos extensos: la ventana de 256K permite resumir o extraer informacion de contratos, informes o transcripciones largas en una sola pasada, algo inviable con modelos de contexto corto en hardware de consumo.
- Generacion de codigo en el editor: al ser un modelo de 9B en 4 bits (5,70 GB), cabe en portatiles Apple y puede integrarse en asistentes de codigo locales que no envian datos a la nube.
- Razonamiento con modo thinking para tareas analiticas: activando el modo por defecto se obtienen cadenas de razonamiento utiles para depuracion de codigo, analisis de datos o resolucion de problemas matematicos paso a paso.
- Prototipado e investigacion en MLX: el repositorio incluye CSV de precision por tamano y graficas de KL y top-1, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion en modelos de 9B.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local sobre MLX, es adecuado para casos donde los datos no pueden salir del dispositivo, como sanidad o asesoria legal.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 6 y 8 bits con metricas de fidelidad, lo que permite seleccionar el punto de equilibrio entre memoria y calidad para un pipeline concreto.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este repo) | 5,70 GB | 0,024386 | 92,22% | 0,017237 | 92,84% | 0,027930 | 92,30% |
| MLX 8-bit | 9,514533 GB | 0,000573 | 99,049% | 0,000806 | 99,157% | 0,000343 | 98,647% |
| MLX 6-bit | 7,276 GB | 0,003068 | 97,27% | no disponible | no disponible | 0,002201 | 97,57% |
| MLX 3-bit | 4,690 GB | 0,062546 | 88,67% | 0,047200 | 90,749% | 0,082314 | 87,72% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Inferencia en MLX sobre silicio de Apple; no es un formato para GPU NVIDIA ni para llama.cpp/Ollama de forma nativa.
- VRAM/memoria: el repo de 4 bits ocupa 5,70 GB de pesos; el consumo real de memoria unificada debe sumar la cache KV, que crece con el contexto y puede ser considerable a 256K tokens.
- La tabla del autor recomienda la variante de 8 bits (9,51 GB) para Mac Studio M5 Max y M5 Ultra con 36 a 512 GB de memoria unificada y contexto de 256K; no se especifican requisitos minimos para la variante de 4 bits.
- Cabe en equipos Apple con memoria unificada moderada; el autor no detalla modelos concretos de MacBook.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-4bit | 8,95 B | 256K (segun model card) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; sin torre de vision ni MTP |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 8,95 B | 256K | MLX safetensors 8-bit | Apache 2.0 | 9,51 GB; top-1 del 99,049% en WikiText-2 |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 8,95 B | no disponible | MLX safetensors 6-bit | Apache 2.0 | 7,276 GB; top-1 del 97,27% en WikiText-2 |
| Xylolabs/Qwen3.5-9B-MLX-3bit | 8,95 B | no disponible | MLX safetensors 3-bit | Apache 2.0 | 4,69 GB; top-1 del 88,67% en WikiText-2 |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Solo texto: la torre de vision ha sido eliminada, por lo que no admite entradas de imagen.
- Sin capa MTP: no se incluye la prediccion multi-token del modelo original, lo que puede afectar a la velocidad de decodificacion respecto al modelo base.
- Perdida de calidad por cuantizacion: el 4 bits presenta un acuerdo top-1 del 92,22% en WikiText-2 frente a BF16, inferior al 99,049% de la variante de 8 bits; para tareas sensibles a la precision conviene evaluar la variante de 8 bits.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA ni a otros runtimes sin conversion adicional.
- Idiomas soportados no documentados en esta ficha; no se puede confirmar el rendimiento multilingue.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial; el autor incluye el texto de la licencia en `LICENSE` y un `NOTICE` con la atribucion de la conversion.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
