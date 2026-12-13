# Tingxiang/weavemem-yam-10k

## Resumen

WeaveMem YAM 10K es un paquete de inferencia para robótica que sirve tres checkpoints nativos de π₀.₅ (pi-zero-point-five) entrenados conjuntamente sobre el dataset YAM de dos tareas. Lo publica el usuario Tingxiang en Hugging Face y su función es exponer un servicio WebSocket que recibe imágenes de cámara, un estado de robot de 14 dimensiones y una instrucción en lenguaje natural, y devuelve una matriz de 50x14 acciones propuestas.

El modelo subyacente es π₀.₅, una política visuomotora de tipo vision-language-action (VLA) que combina un codificador visual con un transformer de acciones. Sobre esa base, el autor añade una capa de memoria de largo plazo denominada CD-LAM (de ahí "WeaveMem") que permite a los checkpoints `keyframes` y `keyframes_cdlam` condicionar la predicción sobre un historial de fotogramas, no solo sobre la observación actual. El paquete incluye el runtime OpenPI congelado, el tokenizador, el codificador CD-LAM y las estadísticas de normalización del entrenamiento.

Es relevante porque empaqueta un pipeline completo de despliegue robótico (servidor, protocolo de cliente, recetas de entrenamiento y episodios de validación) en un único repositorio de 52,9 GB, con tres modos de servicio que van desde inferencia síncrona hasta inferencia asíncrona con lag controlado. No se dispone de información sobre parámetros, contexto ni licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (VLA, vision-language-action) con extensión de memoria CD-LAM en los checkpoints keyframes |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de fotogramas gestionado por buffer, no por ventana de tokens) |
| Tipos de cuantizacion | no disponible (se sirven parámetros Orbax en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (parámetros de inferencia comprometidos); repo con safetensors como tag |

## Arquitectura y entrenamiento

El paquete sirve tres checkpoints de π₀.₅ entrenados sobre el dataset conjunto YAM de dos tareas. Los checkpoints contienen los parámetros de inferencia en formato Orbax y las estadísticas de normalización del entrenamiento; cada uno lleva un `model_config.json` adyacente que registra el grafo. El checkpoint `pi_base/10000` corresponde a la política base sin memoria; `keyframes/10000` añade atención sobre fotogramas clave; `keyframes_cdlam/10000` añade el codificador CD-LAM y habilita los modos asíncronos.

La innovación técnica principal es la memoria de largo plazo: los modos `async_lag5` y `async_lag5_top5` actualizan el buffer de historial en segundo plano mientras el robot ejecuta acciones, y exponen la antigüedad de la memoria como `memory_timing.motion_lag_frames`. El modo Top-5 usa tres vistas actuales con pesos iguales para la recuperación, con pesos iguales para las puntuaciones de fotograma clave y de movimiento, y limita la lectura de acciones a hasta cinco bloques de historial seleccionados más el contexto necesario. El runtime es JAX sobre CUDA 12, con el codificador CD-LAM en Torch compartiendo GPU. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas: devuelve una matriz `[50, 14]` de acciones propuestas a partir de observaciones visuales y estado del robot.
- Control bimanual: el estado y las acciones siguen el orden articulaciones del brazo izquierdo 1-6, pinza izquierda, articulaciones del brazo derecho 1-6, pinza derecha (14 dimensiones).
- Entrada multisensorial: tres vistas de cámara (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) como arrays uint8 RGB en formato HWC.
- Instrucciones en lenguaje natural: cada petición de inferencia incluye un campo `prompt` con la instrucción.
- Memoria de historial: los checkpoints `keyframes` y `keyframes_cdlam` aceptan un buffer de demostración y fotogramas de ejecución previos mediante `add_buffer`.
- Inferencia asíncrona: los modos `async_lag5` y `async_lag5_top5` permiten actualizar el historial en segundo plano con `background_update=True` mientras el robot sigue ejecutando.
- Protocolo WebSocket con MessagePack binario: comunicación cliente-servidor mediante `openpi_client.msgpack_numpy`.
- No se dispone de información sobre tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Manipulación bimanual de precisión: el modelo recibe el estado de 14 articulaciones y tres vistas de cámara y devuelve comandos absolutos de articulaciones y pinzas, adecuado para tareas de ensamblaje o manipulación fina donde la política debe coordinar ambos brazos.
- Ejecución de políticas con memoria en tareas de largo horizonte: los checkpoints `keyframes_cdlam` mantienen un buffer de fotogramas previos, lo que permite condicionar la acción sobre eventos pasados de la demostración y no solo sobre la observación actual.
- Despliegue asíncrono a 30 Hz: el modo `async_lag5` actualiza la memoria en segundo plano con un lag de unos cinco fotogramas (aproximadamente 167 ms), lo que permite mantener el control en tiempo real sin bloquear la inferencia.
- Replanificación por bloques de diez acciones: el cliente ejecuta hasta las diez primeras acciones, recoge las observaciones correspondientes y vuelve a planificar, un patrón adecuado para control reactivo con corrección periódica.
- Investigación en políticas VLA: el paquete incluye la receta de entrenamiento (`training/README.md`) y tres episodios de alineación de despliegue (`examples/README.md`), lo que facilita reproducir y comparar variantes.
- Validación y smoke testing antes de actuación física: el directorio `validation/` permite comprobar que la primera respuesta contiene `actions[50,14]` finitas y reproducir un episodio conocido en el host objetivo antes de mover hardware.
- Servicio remoto separado del robot: el servidor se ejecuta en un host con GPU y el cliente en el robot, con reenvío de puerto SSH, lo que desacopla el cómputo pesado del hardware embarcado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Sistema operativo: Linux x86-64.
- Python: 3.11.
- GPU: NVIDIA con runtime CUDA 12 funcional; el hardware probado es una H100.
- VRAM estimada: no disponible; el repositorio ocupa 52,9 GB, pero no se especifica la huella en memoria de los checkpoints cargados.
- Al servir CD-LAM, los allocators de JAX y Torch comparten la misma GPU, por lo que hay que prever memoria para ambos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el paquete incluye su propio runtime OpenPI congelado (`runtime/openpi`) y se instala con `pip install ./runtime/openpi torchvision==0.22.1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `JAX_PLATFORMS=cuda`, `XLA_PYTHON_CLIENT_PREALLOCATE=false`, `LTM_KEYFRAME_ATTENTION=eager`, `OMP_NUM_THREADS=2`, `OPENBLAS_NUM_THREADS=2`.
- Latencia y throughput: no se publican cifras; el protocolo está medido a 30 Hz y el lag de cinco fotogramas equivale a aproximadamente 167 ms.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de modelos alternativos de la misma categoría (políticas VLA para robótica) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Idiomas soportados no disponibles: se desconoce el alcance lingüístico de las instrucciones.
- El protocolo WebSocket no tiene autenticación de aplicación; el servidor se enlaza a localhost por defecto y se recomienda reenvío SSH, pero cualquier exposición de red añade riesgo.
- El cliente robot debe tratar una desconexión o un error como respuesta de acción inválida.
- La calidad de control robótico requiere su propia evaluación; las comprobaciones incluidas en `validation/` solo cubren E/S del servicio y carga del modelo.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Los índices son contiguos dentro de una conexión y cada buffer de historial no inicial empieza en el siguiente índice no enviado; un uso incorrecto del buffer puede desalinear la memoria.
- En cambio de episodio hay que enviar un reset y reenviar la nueva demostración y E0.
- La primera decisión puede tardar más por la preparación de la demostración.
- No se especifican límites de contexto ni de longitud de instrucción.

## Enlaces

- Hugging Face: https://huggingface.co/Tingxiang/weavemem-yam-10k
- Receta de entrenamiento: `training/README.md` (incluido en el repositorio)
- Episodios de alineación de despliegue: `examples/README.md` (incluido en el repositorio)
- Resultados de validación: `validation/` (incluido en el repositorio)
- Runtime OpenPI: `runtime/openpi` (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios externos ni demos en la información disponible.
