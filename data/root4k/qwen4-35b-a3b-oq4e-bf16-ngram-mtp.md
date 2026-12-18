# root4k/Qwen4-35B-A3B-oQ4e-BF16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-BF16-ngram-mtp es una conversion no oficial a formato MLX del modelo Qwen4-35B-A3B de Qwen (Alibaba Cloud), realizada por el usuario root4k mediante la herramienta oMLX 0.8.6rc2. Se trata de un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de imagen-texto a texto (pipeline image-text-to-text), que conserva las capacidades de vision y la cabeza MTP (multi-token prediction) del modelo original.

La particularidad de esta conversion es su esquema de cuantizacion hibrido: los pesos principales se cuantizan a 4 bits con cuantizacion afin y tamano de grupo 64 (esquema oQ4e), mientras que la tabla N-gram original de 128 tensores se mantiene integra en BF16, verificada por SHA-256. Esta tabla representa 40,96 GB de los 63,38 GB totales del repositorio, por lo que exige gestion de memoria cuidadosa en Apple Silicon.

Es relevante ahora porque demuestra una via practica para ejecutar un modelo MoE de 35B con vision y decodificacion especulativa en hardware Apple Silicon, manteniendo las tablas N-gram en precision completa para no degradar su comportamiento, y con soporte del motor Splash para aceleracion mediante un drafter externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con cabeza MTP y tabla N-gram/PLE |
| Parametros totales | 35.000 millones (segun nombre del modelo base) |
| Parametros activos | 3.000 millones (segun nombre del modelo base) |
| Longitud de contexto | no disponible (la medicion de rendimiento se hizo con prompts de ~31,2K tokens, sin declarar contexto maximo) |
| Tipos de cuantizacion | oQ4e: 4 bits con cuantizacion afin, tamano de grupo 64; tabla N-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards MLX), 63,38 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. Esta conversion MLX preserva los 128 tensores BF16 de la tabla N-gram/PLE del modelo original, verificados individualmente por SHA-256, y mantiene la cabeza MTP nativa y los componentes de vision. Los pesos principales se cuantizan a 4 bits con cuantizacion afin y grupo 64 (oQ4e), sin reentrenamiento ni fine-tuning adicional.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La conversion no introduce cambios en la arquitectura mas alla de la cuantizacion de los pesos principales y la retencion de las tablas N-gram en BF16, lo que constituye la innovacion tecnica destacable de este artefacto: separar la precision de la tabla N-gram (critica para la decodificacion) de la de los pesos lineales, reduciendo el peso total sin degradar el mecanismo de prediccion N-gram.

## Capacidades

- Generacion de texto en el pipeline image-text-to-text (entrada de imagen y texto, salida de texto).
- Procesamiento de vision, siempre que el backend lo soporte (la model card indica que la vision depende del backend).
- Razonamiento y generacion de codigo propios del modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas en esta conversion).
- Decodificacion acelerada mediante MTP nativo (si el backend lo soporta) y mediante el motor Splash con un drafter externo Qwen4-35B-A3B-DFlash2.
- Modo de pensamiento (thinking) desactivable: la medicion de rendimiento se realizo con thinking desactivado.
- Soporte de multiples idiomas: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado en MLX y probado en un Mac Studio M4 Max de 128 GB, por lo que es adecuado para ejecutar un MoE de 35B con vision en estaciones de trabajo Apple sin GPU dedicada.
- Asistente multimodal en escritorio: al aceptar imagen y texto, puede usarse para describir imagenes, responder preguntas sobre capturas o documentos escaneados y generar texto asociado, siempre que el backend MLX active la vision.
- Generacion de texto de alta velocidad en local: con el motor Splash y el drafter DFlash2 se midio una mediana de 236 tokens de salida por segundo con prompts de ~31,2K tokens y 1.024 tokens de salida, adecuado para aplicaciones interactivas con contexto largo.
- Procesamiento de documentos extensos: la ventana de contexto larga (medida con ~31,2K tokens) permite resumir o extraer informacion de documentos largos en una sola pasada, aunque el contexto maximo no esta declarado.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking desactivable permite alternar entre respuestas rapidas y razonamiento extendido segun la tarea, util en pipelines de agentes donde la latencia importa.
- Evaluacion y experimentacion con decodificacion especulativa: al incluir tanto la cabeza MTP nativa como compatibilidad con el drafter externo DFlash2, sirve para comparar estrategias de aceleracion en MLX.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales, sujeto a las obligaciones de atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion proporcionada es local: en un Mac Studio M4 Max (128 GB) con el motor Splash, dos prompts nuevos de ~31,2K tokens, thinking desactivado y 1.024 tokens de salida, se obtuvo una mediana de 236 tokens de salida por segundo. El autor aclara que no es una puntuacion de calidad del modelo ni una declaracion de contexto maximo.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 63,38 GB en disco, de los cuales 40,96 GB corresponden a la tabla N-gram en BF16. Se requiere memoria suficiente para cargar los pesos cuantizados mas la tabla N-gram; el autor probo el modelo en un Mac Studio M4 Max con 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (probado en M4 Max de 128 GB). No hay datos de ejecucion en GPU NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: no en GPUs NVIDIA consumer por el formato MLX; en Apple Silicon, depende de la memoria unificada disponible (128 GB verificado).
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (motor nativo con SSD N-gram Offload via mmap y MTP nativo) y motor Splash con el drafter externo incoai/Qwen4-35B-A3B-DFlash2 (no incluido en el repositorio). No se menciona soporte GGUF, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: mediana de 236 tokens/s de salida en M4 Max con Splash, prompts de ~31,2K tokens y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| root4k/Qwen4-35B-A3B-oQ4e-BF16-ngram-mtp | 35B totales / 3B activos | no disponible | 236 tok/s en M4 Max con Splash (medicion local) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face, drafter para Splash |

La comparativa se limita a los artefactos mencionados en la informacion proporcionada; no se dispone de datos de benchmarks ni de contexto maximo para establecer comparaciones cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: no esta producida por el equipo Qwen; el autor la describe como conversion MLX no oficial sin GGUF ni fine-tuning adicional.
- Dependencia del backend: la aceleracion MTP y la vision dependen del backend (oMLX nativo o Splash); no estan garantizadas en todos los motores.
- Tamano en disco elevado: 63,38 GB, con 40,96 GB de tabla N-gram en BF16, lo que exige memoria unificada amplia y hace inviable su carga en equipos con menos de ~64 GB.
- Contexto maximo no declarado: la medicion con ~31,2K tokens no implica que ese sea el limite; no hay dato oficial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los heredados del modelo base Qwen4-35B-A3B.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue especifica.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion; se recomienda revisar el aviso de licencia del repositorio y la model card del modelo base.
- El drafter DFlash2 para Splash no esta incluido en el repositorio y debe descargarse por separado.
- Sin datos de benchmarks de calidad: no hay evidencia publicada en la informacion disponible sobre el impacto de la cuantizacion oQ4e en el rendimiento del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/root4k/Qwen4-35B-A3B-oQ4e-BF16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada en la conversion: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Drafter Qwen4-35B-A3B-DFlash2 para Splash: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
