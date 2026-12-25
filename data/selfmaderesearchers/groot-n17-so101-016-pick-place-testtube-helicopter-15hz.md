# selfmaderesearchers/groot-n17-so101-016-pick-place-testtube-helicopter-15hz

## Resumen

GR00T N1.7 SO-101 pick-place testtube helicopter es un ajuste fino de NVIDIA GR00T N1.7 (3B), un modelo de vision-lenguaje-accion (VLA) para robótica, especializado en una tarea concreta: coger un tubo de ensayo y colocarlo en un soporte con forma de helicóptero usando un brazo robótico SO-101. Lo publica el usuario selfmaderesearchers en Hugging Face bajo la librería `gr00t` y el pipeline `robotics`.

El modelo parte de `nvidia/GR00T-N1.7-3B` y se ha entrenado con un único dataset privado de demostraciones a 15 Hz, con predicciones de 16 pasos de acción por inferencia en representación `eef_9d` (movimiento relativo del efector final con rotación 6D) más `gripper` absoluto. La cámara de entrada es únicamente la de muñeca (`wrist`) y el estado se usa para decodificar acciones relativas, pero queda oculto a la red (`exclude_state: true`).

Su relevancia es acotada: se trata de un experimento de ajuste fino de un VLA de 3B a un embodiment nuevo (`new_embodiment`) y a una tarea de pick-and-place muy específica, con 19 checkpoints publicados (de 1000 a 10000 pasos) y sin resultados de evaluación ni validación en robot real. El repositorio ocupa 149,2 GB según Hugging Face y la model card declara 239,1 GB en total de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7-3B (modelo de lenguaje + codificador de visión + cabeza de acción de difusión), no se detalla más |
| Parametros totales | 3B (heredados del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponibles (modelo orientado a robótica, no a texto multilingüe) |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7-3B, un modelo de visión-lenguaje-acción que combina un modelo de lenguaje, un codificador de visión y una cabeza de acción de difusión que genera trayectorias del efector final. En este ajuste se congelaron el modelo de lenguaje y el codificador de visión, y solo se entrenaron el proyector, la cabeza de acción de difusión y la capa de normalización del bloque de visión-lenguaje (`VL layer norm`).

El entrenamiento parte de `GR00T-N1.7-3B` con 10.000 pasos planificados a batch size 32 en una única GPU, tasa de aprendizaje 0,0001 con decaimiento coseno tras un warmup del 5 % y weight decay de 1e-05. La pérdida de entrenamiento final fue 0,0219 en el paso 10.000. Los datos provienen de un dataset privado (`smr_dataset_so101_pick_place_test_tube_on_the_helicopter_eef_train`) con peso de mezcla 1.0 y grabado a 15 Hz; el número de episodios no se indica porque la versión usada es anterior y no quedó registrada. El dataset se reconstruyó con más episodios el 2026-08-23 y se corrigió la escala del gripper el 2026-08-24, por lo que los valores de gripper de este modelo pueden no coincidir con el dataset actual.

Las entradas son la cámara `wrist` y el estado compuesto por `eef_9d` y `gripper`; la salida son 16 pasos de acción por predicción, con `eef_9d` en movimiento relativo del efector final y `gripper` en valor absoluto. Se utiliza la etiqueta de embodiment `new_embodiment`.

## Capacidades

- Generación de acciones robóticas para un brazo SO-101 en tareas de pick-and-place, concretamente coger un tubo de ensayo y situarlo en el soporte helicóptero.
- Predicción de trayectorias del efector final a partir de una única cámara de muñeca (`wrist`), con 16 pasos de acción por inferencia.
- Representación de acción mixta: movimiento relativo 6D + posición (9D) para el efector y valor absoluto para el gripper.
- Condicionamiento por estado del robot (`eef_9d`, `gripper`), aunque el estado se excluye de la entrada de la red (`exclude_state: true`) y se usa solo para decodificar acciones relativas.
- Soporte de la etiqueta `new_embodiment` de GR00T N1.7 para adaptar el modelo a un embodiment distinto del original.
- No dispone de capacidades de texto, visión general, tool calling ni agentes; hereda el modelo base de 3B solo como sustrato de representación y generación de acciones.

## Casos de uso

- Automatización de una celda de laboratorio con SO-101: el modelo se usaría para ejecutar la tarea repetitiva de recoger tubos de ensayo y colocarlos en un soporte con destino concreto, aprovechando que está ajustado a esa tarea y a ese brazo.
- Prototipado de control end-to-end en robótica de escritorio: sirve como referencia para comparar un VLA de 3B ajustado frente a controladores programados, usando los 19 checkpoints para analizar la evolución de la pérdida.
- Investigación en adaptación a nuevos embodiments: el uso de `new_embodiment` y de `exclude_state: true` lo convierte en un ejemplo reproducible de cómo GR00T N1.7 absorbe un robot nuevo con pocos datos y sin estado en la red.
- Benchmark interno de limpieza de datos: la discrepancia conocida entre la escala del gripper del modelo y la del dataset corregido puede usarse como caso de estudio de trazabilidad de datasets en pipelines de VLA.
- Generación de trayectorias de demostración sintéticas: las predicciones de 16 pasos en `eef_9d` y `gripper` pueden servir como referencia offline para inicializar scripts de control o para comprobar rangos de movimiento del SO-101.
- Evaluación de tolerancia a una sola cámara: al depender solo de `wrist`, es un caso práctico para medir cuánto degrada la ausencia de cámaras de tercera persona en manipulación de precisión con objetos pequeños como un tubo de ensayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el repositorio no tiene resultados de evaluación, no dice qué checkpoint funciona mejor y no consta que ninguno se haya probado en un robot real. El único dato numérico de entrenamiento es la pérdida de 0,0219 en el paso 10.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al tratarse de un modelo de 3B en safetensors sin cuantizar, el requisito orientativo sería de 6 a 8 GB en FP16/BF16 para los pesos y bastante más por el estado de la cabeza de difusión y las secuencias de 16 pasos de acción, pero no hay mediciones publicadas.
- GPU de entrenamiento: la model card indica explícitamente una única GPU para el ajuste fino con batch size 32 y 10.000 pasos, sin especificar el modelo de GPU.
- GPU recomendadas: no disponibles. No hay datos de pruebas en A100, H100 ni RTX 4090.
- Ajuste en GPU de consumo: no confirmado; el tamaño del repositorio (149,2 GB en Hugging Face, 239,1 GB según la model card por los 19 checkpoints) impide cargarlo completo en una GPU de consumo, aunque un solo checkpoint sí podría caber si los pesos son de 3B.
- Opciones de despliegue: no hay referencias a vLLM, llama.cpp, Ollama ni TGI. El código de inferencia previsto es el de NVIDIA GR00T N1.7 cargando una carpeta de checkpoint con `EmbodimentTag.NEW_EMBODIMENT`.
- Latencia y throughput: no disponibles. El dataset está grabado a 15 Hz y cada inferencia predice 16 pasos de acción, pero no se publican tiempos de inferencia ni frecuencia real de control.
- No se incluye estado del optimizador, por lo que no es posible reanudar exactamente el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T N1.7 SO-101 pick-place testtube helicopter (este modelo) | 3B | no disponible | sin evaluación publicada | NVIDIA Open Model License | Hugging Face, 19 checkpoints |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | no disponible en la información proporcionada | NVIDIA Open Model License | Hugging Face |
| Otros VLA para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos de la misma categoría para comparar parámetros, contexto o rendimiento; la única referencia directa es el modelo base `nvidia/GR00T-N1.7-3B`, con la misma licencia y el mismo tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No hay evaluación de sesgos ni de comportamiento en condiciones fuera de la tarea entrenada.
- Riesgo de alucinación de acciones: al ser un VLA, puede generar trayectorias plausibles pero incorrectas; sin evaluación en robot real no hay garantía de que los 19 checkpoints ejecuten la tarea con éxito.
- Sesgo de tarea y embodiment: el modelo está ajustado a una única tarea (tubo de ensayo en el soporte helicóptero) con una única cámara (`wrist`) y un solo brazo SO-101; no se indica generalización a otras posiciones u objetos.
- Desajuste de datos: el dataset se reconstruyó el 2026-08-23 con más episodios y se corrigió la escala del gripper el 2026-08-24, mientras que el modelo se subió el 2026-08-17; los valores de `gripper` pueden no coincidir con el dataset actual.
- Estado oculto a la red: `exclude_state: true` implica que el estado solo se usa para decodificar acciones relativas; el efecto de este ajuste en el comportamiento no está cuantificado.
- Restricciones de licencia: la licencia es la NVIDIA Open Model License (etiquetada como `other` en Hugging Face), no una licencia OSI estándar; hay que revisar los términos condiciones de uso comercial y redistribución antes de producción.
- Repositorio muy pesado: 149,2 GB según Hugging Face y 239,1 GB según la model card por los 19 checkpoints, lo que complica la descarga y el almacenamiento.
- Sin estado de optimizador: no se puede reanudar el entrenamiento de forma exacta.
- Documentación incompleta: no hay datos de contexto, cuantización, idiomas ni benchmarks; "anything it doesn't state is unknown" según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/selfmaderesearchers/groot-n17-so101-016-pick-place-testtube-helicopter-15hz
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
