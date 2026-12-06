# rao-studios/Qwen3.6-REAP-19B-A3B-mlx-4bit

## Resumen

Qwen3.6-REAP-19B-A3B-mlx-4bit es una distribucion cuantizada en 4 bits para MLX del modelo Qwen3.6-35B-A3B, publicado por el estudio rao-studios como espejo controlado para su aplicacion de programacion Craft. Se trata de un modelo de mezcla de expertos (MoE) al que se le han eliminado la mitad de los expertos enrutados mediante la tecnica REAP (128 de 256 en cada capa, seleccionados por peso del router multiplicado por la norma de salida del experto), conservando el enrutamiento top-8, de modo que quedan unos 3.000 millones de parametros activos sobre un total de 18.540 millones.

La arquitectura subyacente es `qwen3_5_moe` con 40 capas y una ventana de contexto de 262.144 tokens, lo que lo situa en la gama alta de contexto para modelos que caben en memoria unificada de un Mac. El repositorio contiene 12,3 GB de safetensors en 1.757 tensores, cuantizados en 4 bits con tamano de grupo 64 y 512 modulos con anchura propia (precision mixta heredada de OptiQ).

Su relevancia practica es doble: por un lado, demuestra un flujo de poda de expertos sobre un modelo ya cuantizado sin recuantizar (los expertos conservados se copian bit a bit); por otro, es un artefacto pensado para ejecucion local en Apple Silicon, con soporte de tool calling en XML estilo Qwen3-Coder y un proceso de verificacion de integridad (SHA-256, lectura manual de cabeceras safetensors) documentado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_moe` (mezcla de expertos), 40 capas |
| Parametros totales | 18.543.997.568 (18,54 B) |
| Parametros activos | ~3 B (enrutamiento top-8 conservado tras la poda) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits, tamano de grupo 64, 512 modulos con anchura propia (precision mixta OptiQ) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 1.757 tensores, 12,3 GB); libreria MLX |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa en su forma original (Qwen3.6-35B-A3B). Sobre esa base, mlx-community aplico primero una cuantizacion mixta de 4 bits (OptiQ, de mlx-optiq) y despues una poda REAP que elimina 128 de los 256 expertos de cada capa, clasificados por el producto del peso del router y la norma de salida del experto. El enrutamiento top-8 se mantiene, por lo que el coste computacional por token se corresponde con unos 3.000 millones de parametros activos aunque el modelo almacene 18,54 B.

La innovacion tecnica destacable es que los expertos conservados se copian bit a bit desde la cuantizacion original sin recuantizar, lo que preserva la precision numerica del checkpoint de origen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la model card de este espejo no los documenta. El repositorio elimina ademas el torre de vision (`optiq_vision.safetensors`), las notas de cache KV y los metadatos del cuantizador, y reescribe el indice de pesos para excluir los 333 tensores de vision.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts largos, con ventana de 262.144 tokens.
- Generacion y edicion de codigo, incluyendo reescritura de ficheros mediante llamadas a herramientas (`edit_file` con `path`, `old_string` y `new_string`).
- Tool calling en formato XML estilo Qwen3-Coder: la plantilla de chat enumera cada herramienta como XML y el modelo responde con un bloque `<tool_call>` cuyos parametros son texto plano entre etiquetas.
- Razonamiento multi-paso y planificacion de tareas: la model card describe su uso para planificar y encadenar quince agentes en la construccion de una app iOS.
- Capacidades multilingues: no disponibles en la documentacion del repositorio.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.
- Vision: no incluida en este espejo (la torre de vision fue eliminada deliberadamente).

## Casos de uso

- Asistente de programacion local en macOS: integrado en Craft o en cualquier cliente MLX, el modelo edita ficheros y genera codigo Swift, Python o TypeScript sin enviar el codigo del proyecto a la nube, gracias a que los 12,3 GB de pesos caben en memoria unificada de 24-32 GB.
- Refactorizacion guiada por herramientas: con el formato de tool calling XML, se le puede pedir que localice una funcion, proponga un cambio y lo aplique mediante `edit_file` con cadenas de busqueda y reemplazo, lo que encaja en pipelines de CI que validan el diff antes de aceptarlo.
- Generacion de aplicaciones completas por agentes: la model card documenta el escenario de construir una app iOS desde una carpeta vacia encadenando agentes de proyecto, diseno, cliente tipado, pantallas, navegacion y pruebas; el modelo planifica y despacha cada paso.
- Analisis de repositorios grandes: con 262.144 tokens de contexto puede ingerir varios ficheros fuente y sus tests en una sola pasada para responder preguntas de arquitectura o detectar inconsistencias entre modulos.
- Automatizacion de pruebas y correccion de errores: el modelo puede leer la salida de un test fallido, localizar el fichero afectado y proponer el parche como llamada a herramienta, todo dentro de un bucle de agente local.
- Prototipado offline en portatiles Apple Silicon: al ejecutarse con `mlx-lm`, sirve para demos y experimentos sin GPU dedicada, con la ventaja de que la cuantizacion de 4 bits reduce el peso a 12,3 GB y permite mantener el modelo residente en un Mac de 24 GB o mas.
- Ensenanza y experimentacion con poda de expertos: el repositorio documenta el pipeline REAP y los hashes de cada fichero, lo que lo convierte en una referencia reproducible para estudiar el efecto de eliminar el 50% de los expertos enrutados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comparacion cualitativa: en el escenario de construccion de una app iOS, las ejecuciones medidas (realizadas con Qwopus 3.5 122B en un M4 Max de 128 GB, no con este modelo) lograron que la app compilara, pasara los tests y coincidiera en las 62 pantallas originales en modo claro y oscuro, un resultado que el autor equipara al de Claude Opus en la misma tarea. No hay cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput para este checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: 12,3 GB de pesos en 4 bits; en Apple Silicon se suma el espacio de cache KV, que con 262.144 tokens de contexto puede ser considerable y debe dimensionarse segun el uso (Craft gestiona su propia cache, segun la model card).
- GPU recomendadas: el formato es MLX, por lo que el objetivo natural son chips Apple (series M1 a M4, con memoria unificada); no es un checkpoint utilizable directamente en CUDA sin conversion.
- Cabe en GPU de consumo: si, en Mac con 24 GB de memoria unificada como minimo (Craft lo ofrece desde 24 GB y lo recomienda para 32 GB).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), la app Craft, y cualquier runtime compatible con MLX; no se distribuye en GGUF ni en formato para vLLM o TGI.
- Latencia y throughput: no disponibles. La model card afirma que es "el mas rapido de los modelos de Craft para leer un prompt largo", pero no aporta medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.6-REAP-19B-A3B-mlx-4bit (este) | 18,54 B | ~3 B | 262.144 | 4 bits (OptiQ + REAP) | Apache 2.0 | safetensors MLX |
| Qwen/Qwen3.6-35B-A3B (original) | ~35 B | ~3 B | 262.144 | completa (bf16/fp16) | Apache 2.0 | safetensors |
| mlx-community/Qwen3.6-35B-A3B-OptiQ-4bit | ~35 B | ~3 B | 262.144 | 4 bits mixta | Apache 2.0 | safetensors MLX |
| mlx-community/Qwen3.6-35B-A3B-OptiQ-4bit-REAP-19B | 18,54 B | ~3 B | 262.144 | 4 bits + REAP | Apache 2.0 | safetensors MLX |

La diferencia frente al modelo original y frente a la cuantizacion OptiQ sin podar es el tamano en disco y en memoria (12,3 GB frente a un checkpoint de 35 B en 4 bits, sensiblemente mayor), a cambio de perder la mitad de los expertos enrutados. Frente al checkpoint de mlx-community del que deriva, este repositorio es un espejo byte a byte con el indice de pesos reescrito para excluir la torre de vision. No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- La poda REAP elimina el 50% de los expertos enrutados: aunque se conserva el top-8, la diversidad efectiva del modelo se reduce y puede degradar tareas que dependian de expertos especializados, sin que haya benchmarks publicados que cuantifiquen esa perdida.
- Es un espejo, no un modelo entrenado por rao-studios: los pesos, tokenizer y plantilla de chat son identicos al repositorio de mlx-community en el commit indicado; cualquier problema del modelo original se hereda.
- Solo texto: la torre de vision fue eliminada del repositorio, por lo que no admite entradas de imagen.
- Dependencia de MLX: no hay versiones GGUF ni pesos para CUDA, lo que limita su uso a hardware Apple o a conversiones manuales no soportadas por el autor.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un derivado de Qwen3.6, hereda los sesgos del modelo base, que tampoco se detallan aqui.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue concreto sin evaluacion propia.
- El contexto de 262.144 tokens es la ventana del modelo base; en la practica, la memoria necesaria para la cache KV en un Mac de 24-32 GB obliga a limitar la longitud efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de licencia incluido en el repositorio se copia literalmente del modelo base de Qwen y conviene revisarlo antes de redistribuir.
- El modelo esta pensado para la aplicacion Craft y su onboarding; fuera de ese contexto no hay garantias de soporte ni de integracion con otras herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rao-studios/Qwen3.6-REAP-19B-A3B-mlx-4bit
- Modelo base en mlx-community: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-OptiQ-4bit-REAP-19B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Aplicacion Craft: https://craft.rao.nyc
