# tbd-lab/continual-learning-checkpoints

## Resumen

`tbd-lab/continual-learning-checkpoints` no es un modelo generativo al uso, sino un repositorio de artefactos de entrenamiento: adaptadores LoRA y estados completos de optimizacion procedentes de una serie de experimentos de aprendizaje continuo (continual learning) realizados sobre una base denominada "Qwen3.8-27B". El autor, tbd-lab, publica estos checkpoints como respaldo de seguridad tras verificar cada fichero con su hash SHA-256 y borrar las copias originales de las maquinas de entrenamiento.

El contenido se organiza en tres bloques. La carpeta `start/` contiene el punto de partida LoRA compartido (matriz `lora_A` inicializada y `lora_B` a cero). `step2/` recoge adaptadores resultantes de destilacion auto-supervisada offline (self-distillation) en distintos puntos de actualizacion, con barridos de tasa de aprendizaje, rango y coeficiente lambda. La carpeta `2c/` contiene episodios completos entrenados online, con estados de entrenamiento por turno, ramas y variantes con media movil exponencial (EMA) del profesor.

Su relevancia es metodologica mas que de inferencia: sirve para reproducir o auditar experimentos de aprendizaje continuo con LoRA, destilacion y consolidacion de conocimiento entre tareas. El tamano del repositorio, unos 4,9 TB, refleja que almacena estados de entrenamiento completos (momentos de AdamW, planificadores, copias de profesores EMA) y no solo pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre un modelo base denominado Qwen3.8-27B; arquitectura del base no disponible |
| Parametros totales | no disponible (el repositorio almacena adaptadores y estados, no un modelo completo) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ficheros `.pt` de estado) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors (adaptadores), `.pt` (rankR.pt con shards LoRA, momentos AdamW y planificador), `.pkl` (estado del episodio) |

## Arquitectura y entrenamiento

El material se basa en adaptadores LoRA de rango 64 y alpha 128, salvo las ejecuciones cuyo nombre incluye `r16`, que usan rango 16. Todos los entrenamientos parten de un mismo inicio compartido en `start/`: `lora_A` muestreada una sola vez y `lora_B` a cero, de modo que el adaptador es inicialmente una identidad. La etapa `step2/` aplica destilacion auto-supervisada offline con un profesor (variantes t0, t1f, t2, t3, t1p y t3a) sobre 46 ejemplos, con modos `frozen` (contexto congelado al inicio del turno) y barridos de tasa de aprendizaje, rango y coeficiente lambda. No se conservaron los barridos de divergencia (fkl, jsd) ni de metodo (exact, refresh).

La etapa `2c/` entrena episodios completos de forma online, una tarea por sesion. Mantiene un tronco (`trunk/adapter-turn1/` y `trunk/branch/`), ramas por brazo (`initial`, `ema` con decaimiento 0,9 y `ema0.7`) y un adaptador tras cada turno entrenado. Cada fichero `rankR.pt` contiene el shard de un rango de los pesos LoRA, la copia de cada profesor EMA, los momentos de AdamW y el planificador; solo carga con el mismo numero de GPUs, mediante `FSDPEngine.load_kept` del fork de verl del proyecto. Esto implica entrenamiento distribuido con FSDP y no permite cargar los estados en una configuracion distinta.

## Capacidades

- Almacenamiento y reanudacion de experimentos de aprendizaje continuo con LoRA sobre un modelo base de 27B (denominado Qwen3.8-27B).
- Destilacion auto-supervisada offline con profesores EMA y variantes de contexto congelado.
- Entrenamiento online por episodios y por turnos, con consolidacion entre tareas.
- Reanudacion exacta de estados de optimizacion (AdamW, planificador) condicionada al mismo numero de GPUs.
- Barridos reproducibles de hiperparametros: rango (16 y 64), tasa de aprendizaje y coeficiente lambda.
- No se documentan capacidades de inferencia (generacion, codigo, vision, tool calling) porque el repositorio no contiene un modelo desplegable.

## Casos de uso

- Reproduccion de experimentos de aprendizaje continuo: cargar `start/` y los adaptadores de `step2/` para replicar la destilacion offline sobre los 46 ejemplos documentados.
- Auditoria de consolidacion de conocimiento: comparar adaptadores entre puntos de actualizacion K para medir olvido catastrofico entre tareas.
- Investigacion en destilacion con profesores EMA: usar los brazos `ema` y `ema0.7` de `2c/` para estudiar el efecto del decaimiento en la estabilidad del entrenamiento.
- Estudio de estrategias de ramificacion: analizar `trunk/branch/` y los estados por brazo para evaluar politicas de bifurcacion en entrenamiento online.
- Reanudacion de entrenamiento a gran escala: restaurar `rankR.pt` en un cluster con el mismo numero de GPUs y el fork de verl para continuar sesiones interrumpidas.
- Verificacion de integridad de artefactos: usar los hashes SHA-256 citados para validar copias de respaldo en almacenamiento frio.
- Base para articulos sobre LoRA de rango bajo: los runs `r16` permiten comparar rango 16 frente a rango 64 en las mismas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 4,9 TB para el repositorio completo; conviene descargar solo las carpetas necesarias.
- Inferencia: no aplica directamente; el repositorio no contiene un modelo completo, solo adaptadores y estados.
- Entrenamiento o reanudacion: requiere un cluster multi-GPU con FSDP y el fork de verl del proyecto; el numero de GPUs debe coincidir exactamente con el de la ejecucion original para cargar `rankR.pt`.
- Memoria: no disponible; depende del modelo base de 27B y de la configuracion de sharding.
- Despliegue: no se documentan opciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tbd-lab/continual-learning-checkpoints | Adaptadores LoRA y estados de entrenamiento | No disponible (base de 27B) | no disponible | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada repositorios equivalentes de checkpoints de aprendizaje continuo con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo listo para inferencia: faltan los pesos del modelo base y no hay pipeline declarado.
- La licencia "other" no detalla condiciones de uso comercial; es necesario contactar con el autor antes de cualquier explotacion.
- Los estados `rankR.pt` solo cargan con el mismo numero de GPUs y el fork de verl especifico, lo que limita la portabilidad.
- Los checkpoints del brazo `current` se eliminaron sin respaldo, por lo que la serie experimental esta incompleta.
- No se conservaron los barridos de divergencia ni de metodo, lo que reduce la reproducibilidad de esas comparaciones.
- El tamano de 4,9 TB impone costes altos de almacenamiento y transferencia.
- No hay informacion sobre sesgos, idiomas ni riesgo de alucinacion porque el repositorio no expone un modelo generativo.
- El nombre "Qwen3.8-27B" no corresponde a una designacion publica conocida; conviene verificar la procedencia del modelo base antes de reutilizar los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/tbd-lab/continual-learning-checkpoints
