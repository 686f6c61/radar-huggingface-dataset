# Xylolabs/WoRV-0-9B-MLX

## Resumen

WoRV-0-9B-MLX es la distribucion cuantizada en formato MLX del modelo WoRV-0-9B, un modelo de vision-lenguaje de 9.000 millones de parametros orientado al control nativo de robots. Lo publica Xylolabs a partir del checkpoint original de worv-ai, y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y MLX-VLM.

El modelo resuelve un problema concreto de robotica: convertir una tarea expresada en lenguaje natural y la calibracion de una camara fija en comandos de control del gripper a lo largo de un episodio completo, manteniendo memoria y razonamiento entre turnos. Para ello utiliza una unica conversacion multi-turno por episodio en la que cada turno anade fotogramas, la pose y apertura del gripper y la retroalimentacion del comando anterior; el modelo escribe lo que ve, lo que debe recordar y como cambia el plan, y emite un unico comando en texto.

Su relevancia actual radica en que un solo checkpoint cubre tres dominios simulados (RoboMME, Mind2Act World y LIBERO) sin cabeza de accion separada, y en que esta version MLX facilita la inferencia local en equipos Apple con diferentes niveles de cuantizacion (3, 4, 6 y 8 bits) manteniendo una fidelidad medida frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), transformer vision-lenguaje |
| Parametros totales | 9B (aproximadamente 9.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 278.192 tokens |
| Tipos de cuantizacion | MLX 3-bit, 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`) y todos sus parametros se han afinado a partir de WoRV-0-9B-Base, sin cabeza de accion separada. El control se realiza integramente mediante texto: el modelo emite comandos en formato Adaptive Keypose, que incluyen unas pocas keyposes de la punta del gripper, como alcanzarlas, que hace el gripper al llegar y cuando volver a pedir retroalimentacion; un ejecutor externo traduce esas keyposes en comandos articulares y vuelve a invocar al modelo. Incluye `model-mtp.safetensors`, la capa de prediccion multi-token de Qwen3.5-9B sin modificar, destinada a decodificacion especulativa.

El entrenamiento utilizo 26.000 demostraciones expertas simuladas procedentes de LIBERO, RoboMME y Mind2Act World, intercaladas con ejemplos de razonamiento encarnado (8% de los tokens). En total se procesaron 4,23B de tokens en 5.698 actualizaciones, con 401 horas de GPU H200 y calculo de perdida unicamente sobre los tokens de respuesta. La distribucion MLX de Xylolabs cuantiza esos pesos y publica metricas de fidelidad frente a BF16 medidas en una NVIDIA H200: la variante de 8 bits alcanza un 98,53% de coincidencia top-1 media y una KL media de 0,000766; la de 4 bits baja a 91,03% de top-1 y KL media de 0,032362; la de 3 bits, pensada para entornos con poca memoria, queda en 81,31% de top-1 y KL media de 0,153700.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline `image-text-to-text`).
- Control de robot mediante texto en una conversacion multi-turno por episodio, con memoria del estado entre turnos.
- Emision de comandos en formato Adaptive Keypose: keyposes del gripper, trayectoria de aproximacion, accion al llegar y solicitud de nueva retroalimentacion.
- Razonamiento encarnado explicito: el modelo describe lo que ve, lo que debe recordar y como ajusta el plan antes de emitir el comando.
- Soporte de modo de pensamiento (etiquetas think) controlable mediante el parametro `enable_thinking` en MLX-VLM.
- Procesamiento de fotogramas de camara a resoluciones especificas de entrenamiento (224x224 en RoboMME; 640x640 y 256x256 en LIBERO, con vista de muneca de 256x256).
- Compatibilidad con vLLM como modelo estandar, incluyendo cache de prefijo y decodificacion especulativa con la capa MTP.
- No se detalla soporte especifico de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Manipulacion robotica en simulacion con LIBERO: el modelo recibe la tarea y la calibracion de la camara y emite keyposes del gripper turno a turno; su 89,8% de exito en 2.000 ensayos lo hace adecuado para evaluar politicas antes de transferir a hardware real.
- Evaluacion de robustez frente a perturbaciones: con LIBERO-PRO (8.000 ensayos perturbados y 71,5% de exito) sirve para medir la degradacion del control ante cambios de iluminacion, textura o posicion.
- Tareas de memoria a largo plazo en robotica: RoboMME (16 tareas de memoria, 93,1% de exito en 800 episodios de test) lo hace util para escenarios donde el robot debe recordar objetos vistos en turnos anteriores.
- Razonamiento encarnado en entornos simulados: Mind2Act World (33,8 global en 900 ensayos de validacion) permite estudiar como el modelo combina percepcion, memoria y accion en tareas que exigen planificacion multi-paso.
- Prototipado local en Apple Silicon: la cuantizacion MLX de 3 y 4 bits (4,831 GB y 5,950 GB) permite ejecutar el modelo en Macs con memoria unificada limitada para experimentar con el formato de conversacion y el ejecutor Adaptive Keypose.
- Integracion como servidor de inferencia en vLLM: el checkpoint se sirve con cache de prefijo y decodificacion especulativa MTP (3 tokens especulativos), reutilizando el prefijo de cada episodio para reducir latencia en bucles de control.
- Investigacion en vision-lenguaje aplicada a robotica: al no tener cabeza de accion separada, el modelo permite estudiar el control nativo por texto y comparar variantes de cuantizacion con las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Resultados del checkpoint original WoRV-0-9B en simulacion:

| Benchmark | Split | Resultado |
|---|---|---|
| RoboMME (16 tareas de memoria) | test, 800 episodios | 93,1% de exito |
| Mind2Act World, Clean | validacion, 900 ensayos | 33,8 global (Mind 56,7; Act 43,0; Mind2Act 17,7) |
| LIBERO | 2.000 ensayos | 89,8% de exito |
| LIBERO-PRO | 8.000 ensayos perturbados | 71,5% de exito |

Fidelidad de la cuantizacion MLX frente a BF16 (medida en NVIDIA H200, pesos MLX reconstruidos):

| Cuantizacion | Tamano (GB) | Wiki KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| 3-bit | 4,831 | 0,189334 | 0,181597 | 0,090168 | 0,153700 | 81,31% |
| 4-bit | 5,950 | 0,034437 | 0,040119 | 0,022530 | 0,032362 | 91,03% |
| 6-bit | 8,188 | 0,002236 | 0,003133 | 0,001485 | 0,002284 | 97,63% |
| 8-bit | 10,427 | 0,000474 | 0,001177 | 0,000647 | 0,000766 | 98,53% |

## Requisitos de hardware

- VRAM o memoria unificada estimada segun el tamano de los ficheros de pesos MLX: 4,831 GB (3-bit), 5,950 GB (4-bit), 8,188 GB (6-bit) y 10,427 GB (8-bit), sin contar la cache KV ni el procesador de vision.
- Recomendado para Apple Silicon con memoria unificada: las variantes de 3 y 4 bits estan explicitamente pensadas para equipos con memoria limitada; la de 8 bits requiere al menos 16 GB de memoria unificada en la practica.
- La evaluacion original se realizo en NVIDIA H200; el checkpoint tambien se sirve en vLLM con `--max-model-len 278192`, `--limit-mm-per-prompt '{"image": 8000}'` y cache de prefijo.
- Opciones de despliegue: MLX-VLM para Apple Silicon (`mlx_vlm.load` con la carpeta de la tasa de cuantizacion) y vLLM para GPU con decodificacion especulativa MTP.
- Latencia y throughput estimados: no disponibles. Como referencia de configuración, se recomienda decodificacion greedy (temperatura 0), parada en `<|im_end|>` y hasta 8.192 tokens por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WoRV-0-9B-MLX (este) | 9B | 278.192 tokens | VLM de control robotico por texto, cuantizado MLX | Apache-2.0 | Hugging Face (Xylolabs/WoRV-0-9B-MLX) |
| WoRV-0-9B (original) | 9B | 278.192 tokens | VLM de control robotico por texto, pesos completos | Apache-2.0 | Hugging Face (worv-ai/WoRV-0-9B) |
| WoRV-0-9B-Base | 9B | no disponible | Modelo base previo al afinado de control | no disponible | Hugging Face (worv-ai/WoRV-0-9B-Base) |
| Modelos VLA dedicados (p. ej. familias con cabeza de accion) | no disponible | no disponible | Control con cabeza de accion separada | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de exito publicadas corresponden a entornos simulados (LIBERO, LIBERO-PRO, RoboMME, Mind2Act World); no hay evidencia de transferencia a robot fisico en la informacion disponible.
- La cuantizacion de 3 bits degrada notablemente la fidelidad (81,31% de top-1 medio, KL media de 0,153700); para tareas sensibles al control conviene usar 6 u 8 bits.
- El modelo depende de un ejecutor externo (Adaptive Keypose) para convertir los comandos en objetivos articulares; no genera acciones articulares directamente.
- Las resoluciones de fotograma deben coincidir con las de entrenamiento (224x224 en RoboMME; 640x640 y 256x256 en LIBERO, con vista de muneca de 256x256); sin los ajustes del procesador, un fotograma de 224 px se amplia.
- El contexto de 278.192 tokens supera las 262.144 posiciones del modelo base, por lo que en vLLM es necesario `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`.
- Riesgo de alucinacion en la descripcion de la escena y en el plan: no se han publicado evaluaciones especificas de tasas de alucinacion.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el fichero NOTICE del repositorio antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-MLX
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Modelo base de partida: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Paper: https://arxiv.org/abs/2612.47164
- Proyecto WoRV-0: https://worv-ai.github.io/worv-0/
- Repositorio de codigo: https://github.com/worv-ai/WoRV-0
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Datos de precision por tamano: accuracy-by-size.csv (en el repositorio de Hugging Face)
