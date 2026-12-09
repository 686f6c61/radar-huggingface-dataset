# Samisaliveagain/piper-hexbolt-smolvla-bs16-step20000

## Resumen

SmolVLA es una política de visión-lenguaje-acción (VLA) orientada a control robótico, y este repositorio contiene un checkpoint concreto entrenado por el usuario Samisaliveagain para la tarea de inserción de un perno hexagonal en su orificio correspondiente. El modelo se distribuye a través de la librería LeRobot y está pensado para ejecutarse sobre un brazo robótico AgileX Piper (seguidor), tomando como entrada siete valores de articulación y pinza más dos cámaras RGB (cenital y angulada) y emitiendo siete objetivos absolutos de articulación y pinza.

El checkpoint corresponde al paso 20.000 de optimización, con un tamaño de lote de 16 y un único proceso de entrenamiento. Los pesos suman 450.046.176 parámetros (aproximadamente 450 millones) en formato safetensors, con un repositorio de 1,2 GB. Se entrenó mediante aprendizaje por imitación sobre el conjunto de datos `piper-hexagonal-bolt-insertion-100-demos-v1`, que contiene 100 demostraciones teleoperadas de la tarea.

Su relevancia es acotada y muy específica: no es un modelo de propósito general, sino un artefacto de investigación reproducibilidad-oriented para una tarea de manipulación concreta. Resulta útil para quienes trabajan en VLA aplicada a robótica de inserción fina, quieran reproducir el pipeline de LeRobot con SmolVLA o necesiten una referencia de checkpoint intermedio para comparar curvas de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción de LeRobot) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que la subida no asigna licencia nueva) |
| Formato de pesos | safetensors |
| Entradas | 7 valores de articulación/pinza + cámara RGB cenital + cámara RGB angulada |
| Salidas | 7 objetivos absolutos del seguidor (articulaciones en grados, pinza en milímetros) |
| Chunk de acción | 50 acciones |
| Paso de entrenamiento guardado | 20.000 actualizaciones del optimizador |
| Tamaño de lote de entrenamiento | 16 |
| Procesos de entrenamiento | 1 |
| Robot | AgileX Piper (seguidor) |
| Dataset | Samisaliveagain/piper-hexagonal-bolt-insertion-100-demos-v1 (revisión `1ec623d82a1f70c70f1d769c38334799d122db77`) |
| SHA-256 de pesos | `ba38292355d02efe45402b13da4d68e04e83605ff07d514a4f307cf51f2d14aa` |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

SmolVLA es una política de la familia VLA integrada en LeRobot: combina un codificador visual (las dos cámaras RGB), el estado propioceptivo del robot (siete valores de articulación y pinza) y una cabeza de acción que predice chunks de 50 acciones futuras. La salida son objetivos absolutos de articulación en grados y de pinza en milímetros, lo que implica que el controlador de bajo nivel del Piper recibe consignas de posición, no incrementos relativos. El checkpoint se carga con `SmolVLAPolicy.from_pretrained` y requiere usar los preprocesadores y postprocesadores guardados en el repositorio (incluidas las tensiones de normalización) para preparar observaciones e interpretar acciones de forma coherente.

El entrenamiento se realizó por imitación (behavior cloning) sobre 100 demostraciones teleoperadas de inserción de perno hexagonal, con 20.000 actualizaciones del optimizador, lote de 16 y un solo proceso. La configuración guardada apunta como origen de inicialización/reanudación a una ruta que termina en `000050/pretrained_model`, pero el autor aclara explícitamente que el paso guardado de esta exportación es 20.000 y que se verificó a partir de `training_state/training_step.json`. El conjunto de 80 demostraciones «zero-home» recolectado por separado no se usó en este entrenamiento. No se documentan en la información disponible detalles sobre composición del dataset más allá de las 100 demostraciones, ni sobre uso de RLHF/DPO, aumentos de datos o innovaciones de decodificación.

## Capacidades

- Control robótico de manipulación: genera comandos de articulación y pinza para el brazo AgileX Piper a partir de observaciones visuales y propioceptivas.
- Ejecución de una tarea concreta: recoger un perno hexagonal y colocarlo en la abertura correspondiente.
- Predicción de chunks de acción de 50 pasos, lo que permite un control relativamente fluido sin replanificar en cada ciclo.
- Fusión multimodal: integra dos vistas RGB (cenital y angulada) con el estado de las siete articulaciones y la pinza.
- Aprendizaje por imitación: reproduce comportamientos derivados de demostraciones teleoperadas, sin necesidad de recompensas explícitas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso simbólico, generación de texto, matemáticas, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de inserción fina: cargar el checkpoint con LeRobot y ejecutarlo sobre un Piper con la misma configuración de cámaras para replicar la tarea de inserción de perno hexagonal y comparar con otros checkpoints del mismo entrenamiento.
- Referencia de checkpoint intermedio: usar el paso 20.000 como punto de comparación frente a checkpoints anteriores o posteriores para analizar la evolución de la política a lo largo del entrenamiento.
- Evaluación de pipelines VLA en robótica de ensamblaje: integrar el modelo en una bancada de pruebas para medir tasas de éxito en inserción y estudiar la sensibilidad a la calibración de cámaras y a la iluminación.
- Docencia y formación en aprendizaje por imitación: emplear el repositorio como ejemplo completo de exportación de un checkpoint SmolVLA con configuración, pre/postprocesadores y hashes de integridad verificables.
- Investigación en normalización y preprocesado: analizar cómo afectan las tensiones de normalización guardadas a la interpretación de acciones en grados y milímetros, y probar sustituciones controladas.
- Base para fine-tuning en tareas similares: partir de este checkpoint para adaptar la política a variantes de la tarea (otro tipo de perno, otra tolerancia, otra posición inicial) con un conjunto reducido de demostraciones nuevas.
- Auditoría de reproducibilidad: verificar el SHA-256 de los pesos y los ficheros de procedencia (`model_identity.json`, `checkpoint_info.json`, `publication_manifest.json`) en pipelines de validación de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la publicación no establece éxito físico de inserción ni robustez; solo verifica el paso de entrenamiento y la integridad de los ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en safetensors (aproximadamente 1,8 GB en fp32 o 0,9 GB en fp16), la inferencia cabe holgadamente en GPUs de consumo. No se dispone de cifras oficiales de VRAM pico medidas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16, incluidas RTX 3060, RTX 4060, RTX 4090; para entrenamiento o evaluación por lotes se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas modernas con 6 GB o más; no confirmado por el autor.
- Opciones de despliegue: la vía documentada es LeRobot con `SmolVLAPolicy.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para este tipo de política.
- Latencia y throughput: no disponibles. Dependen del hardware, del coste del codificador visual y del bucle de control del robot; el chunk de 50 acciones sugiere que la política puede ejecutarse a una frecuencia de decisión menor que la del controlador de bajo nivel.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SmolVLA, Piper, paso 20.000) | 450 M | no disponible | Inserción de perno hexagonal con AgileX Piper | no disponible | Hugging Face, 15 descargas |
| SmolVLA base (LeRobot) | no disponible en la información | no disponible | Política VLA generalista para manipulación | no disponible en la información | Hugging Face / LeRobot |
| Otros checkpoints SmolVLA del mismo autor | no disponible | no disponible | Variantes de la misma tarea o dataset | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación queda limitada a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- El autor declara explícitamente que la publicación no demuestra éxito físico de inserción ni robustez; la verificación se limita al paso de entrenamiento y a la integridad de los ficheros.
- El modelo está entrenado para una tarea y un robot concretos (AgileX Piper, perno hexagonal, configuración de cámaras específica); fuera de ese montaje su comportamiento no está garantizado.
- Es imprescindible usar los preprocesadores y postprocesadores guardados, incluidas las tensiones de normalización, y respetar las unidades (grados para articulaciones, milímetros para la pinza) y el bloqueo de la articulación 4 indicado por el autor.
- No se asigna licencia nueva en esta subida; el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No hay información sobre sesgos, alucinación en el sentido lingüístico ni cobertura multilingüe, al no ser un modelo de lenguaje general.
- Riesgo de sobreajuste a las 100 demostraciones y a las condiciones de recolección (iluminación, posiciones iniciales, fondo); la variabilidad del entorno puede degradar el rendimiento.
- El conjunto de 80 demostraciones «zero-home» no se usó en este entrenamiento, por lo que el modelo no ha visto esas condiciones.
- No se incluyen estados de optimizador, scheduler ni RNG en esta exportación de inferencia, por lo que no es directamente reanudable para entrenamiento sin recuperar los ficheros originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samisaliveagain/piper-hexbolt-smolvla-bs16-step20000
- Dataset de entrenamiento: https://huggingface.co/datasets/Samisaliveagain/piper-hexagonal-bolt-insertion-100-demos-v1
- LeRobot (librería): https://github.com/huggingface/lerobot
- Ficheros de procedencia citados en el repositorio: `model_identity.json`, `checkpoint_info.json`, `publication_manifest.json`, `training_step.json`, `train_config.json`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
