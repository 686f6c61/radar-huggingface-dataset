# pedroberaldo/Qwen4-35B-A3B-oQ4h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-fp16-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario pedroberaldo. Se trata de una distribucion de pesos mixtos en precision (4, 6 y 8 bits) generada con la herramienta oQ a traves de oMLX, pensada para ejecutar el modelo en hardware Apple Silicon, concretamente en una GPU M1 donde la aritmetica BF16 no esta disponible de forma nativa. El checkpoint conserva el modelo de lenguaje, el encoder de vision, la tabla de embeddings n-gram y la cabeza de prediccion multi-token (MTP).

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto. El checkpoint cuantizado incluye 29.384.309.395 parametros reales segun los safetensors, y el repositorio ocupa 36,1 GB repartidos en 8 shards. La receta oQ4h combina calibracion con matriz de importancia oQe, una rotacion de Walsh-Hadamard por bloques con signo y una escala por fila en las capas lineales del decoder, refinada contra la Hessiana de entrada.

La relevancia de esta ficha es practica: permite a desarrolladores con equipos Apple evaluar si merece la pena desplegar un MoE multimodal de esta escala en local, con cuantizacion agresiva y decodificacion especulativa MTP, sin renunciar a la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion lineal y hyper-connections; incluye encoder de vision y cabeza MTP |
| Parametros totales | 29.384.309.395 (segun safetensors); el nombre del modelo indica 35B y 3B activos |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, aproximadamente 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin 4 bits grupo 64 por defecto; afin 8 bits grupo 64 en proyecciones sensibles (501 tensores); afin 8 bits grupo 128 en expertos compartidos (123 tensores); afin 6 bits grupo 64 en una capa; afin 4 bits grupo 32 en la tabla de embeddings n-gram (128 shards); escalas y sesgos en FP16; pesos sin cuantizar en FP16 (656) y FP32 (333) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 36,1 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, no un entrenamiento propio. La arquitectura subyacente es un transformer de mezcla de expertos con atencion lineal, hyper-connections, un encoder de vision para entrada imagen-texto y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa. El repositorio incluye el modelo de lenguaje completo, el embedding n-gram, el encoder de vision y la cabeza MTP.

La cuantizacion se realizo con la receta oQ4h de oMLX. La calibracion empleo la matriz de importancia `oqe_code_multilingual` con muestreo adaptativo de 128 a 1024 muestras de 512 tokens, cubriendo 31.476 de los 31.488 expertos activos (99,96%). El refinamiento oQh ajusto 120 tensores y 602 grupos afines, reduciendo el error de Hessiana un 21,7%. La eleccion de FP16 en lugar de BF16 para escalas, sesgos y pesos no cuantizados responde a la ausencia de aritmetica BF16 nativa en la GPU del Apple M1. El informe completo de calibracion se distribuye como `oq_imatrix_report.json`.

## Capacidades

- Generacion de texto y respuesta a prompts factuales y de programacion, segun la validacion del autor.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text) gracias al encoder de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP, con una tasa de aceptacion de borradores del 57% al 83% en prompts cortos.
- Embeddings n-gram integrados en el checkpoint, con posibilidad de mantener la tabla de 12,8 GB en SSD mediante la opcion SSD N-gram Offload de oMLX.
- Soporte de tool calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Apple Silicon: desarrolladores con un M1 Max de 64 GB pueden cargar el modelo en oMLX y validar flujos multimodales sin depender de la nube, aprovechando la cuantizacion 4 bits y el offload de la tabla n-gram a SSD.
- Asistentes de codigo en estacion de trabajo: la validacion del autor confirma respuestas correctas a prompts de programacion, lo que permite integrar el modelo en editores o terminales locales con decodificacion especulativa MTP para reducir latencia.
- Procesamiento de documentos con imagen: al aceptar entrada imagen-texto, sirve para extraer informacion de capturas, diagramas o formularios en pipelines internos donde no se permite enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este checkpoint como referencia para medir el impacto de la receta oQ4h frente a builds BF16 en tareas de coding y factuales.
- Generacion de texto asistida en entornos con GPU integrada: el formato MLX y el almacenamiento FP16 lo hacen adecuado para equipos Apple sin aceleradores dedicados, evitando problemas de compatibilidad BF16.
- Base para ajuste fino o destilacion sobre MLX: al conservar el modelo completo (lenguaje, vision y MTP) en safetensors, puede servir como punto de partida para experimentos de adaptacion en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman numeros de perplejidad ni de benchmarks, y solo documenta una prueba de humo en Apple M1 Max (64 GB) con oMLX: el modelo carga, responde correctamente a prompts factuales y de codigo, y la cabeza MTP esta activa con una aceptacion de borradores del 57% al 83% en prompts cortos.

## Requisitos de hardware

- VRAM/espacio estimado: el checkpoint ocupa 36,1 GB en disco; en memoria unificada de Apple Silicon se necesita espacio suficiente para los pesos cuantizados mas la tabla n-gram de 12,8 GB, que puede residir en SSD con SSD N-gram Offload.
- Hardware validado: Apple M1 Max con 64 GB de memoria unificada, con oMLX.
- GPU recomendadas: Apple Silicon de gama alta (M1 Max, M1 Ultra, M2 Max/Ultra, M3 Max/Ultra, M4 Max) por el soporte MLX; en GPUs NVIDIA no es el formato adecuado.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (64 GB validados); no esta pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: oMLX (con Trust Remote Code activado), mlx-lm, mlx-vlm y transformers con `trust_remote_code=True`.
- Latencia y throughput: no disponibles; solo se documenta la tasa de aceptacion del borrador MTP (57%-83%) en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-fp16-mtp | 29,38B (segun safetensors) | no disponible | MLX safetensors, 4/6/8 bits mixtos, FP16 | Apache 2.0 | Cuantizacion oQ4h para Apple Silicon, incluye vision y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B (nombre), 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Builds BF16 del mismo modelo | 35B (nombre) | no disponible | MLX BF16 | Apache 2.0 | Alternativa recomendada por el autor en chips Apple mas recientes |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`, `processing_qwen4.py`); sin activarlo, la carga falla. Conviene revisar esos ficheros antes de confiar en la fuente.
- Sin benchmarks publicados: no hay numeros de perplejidad ni de tareas estandar, por lo que la calidad real frente al modelo base no esta cuantificada.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion especifica en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible; la model card no documenta la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- Especifico de Apple Silicon: el uso de FP16 responde a la ausencia de BF16 en M1; en chips mas nuevos el autor sugiere builds BF16 como alternativa preferible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la validacion se limita a una prueba de humo en un unico equipo.

## Enlaces

- Hugging Face: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ: https://github.com/jundot/omlx
