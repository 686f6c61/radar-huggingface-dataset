# StanleyYang/so101-multitask-22854fb2

## Resumen

`StanleyYang/so101-multitask-22854fb2` es un archivo de checkpoints de un ensemble de tres politicas de imitacion (DAgger) entrenadas en simulacion para el robot manipulador SO-101, orientadas a las tareas Lift, Stack y Sort. Lo publica el usuario StanleyYang en Hugging Face y el pipeline declarado es `robotics`, con etiquetas `robotics`, `imitation-learning` y `pytorch`. El archivo comienza en la ronda 41 de entrenamiento y ocupa 3,2 GB en el repositorio.

El interes practico del artefacto es que no es solo un conjunto de pesos: incluye estado completo de entrenamiento (actores, estado de AdamW con ambos momentos y contadores de paso, estados RNG de CPU y CUDA por miembro, numero de ronda y semilla del selector del ensemble), junto con ficheros de evaluacion (`performance.json`, `validation.json`, `severe.json`) y de trazabilidad (`parent.json`, `training.json`, `complete.json`, `manifest.json`). Esto lo convierte en un snapshot reanudable de un proceso de aprendizaje por imitacion iterativo, mas que en un modelo listo para inferencia generica.

No es un modelo de lenguaje: no hay arquitectura transformer descrita, ni parametros en el sentido habitual de LLM, ni contexto de tokens, ni soporte multilingue. Las especificaciones habituales de una ficha de LLM (cuantizacion, formato de pesos GGUF/safetensors, tool calling) no aplican o no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de imitacion (DAgger) en PyTorch; arquitectura de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint.pt` (PyTorch, cargado con `torch.load(path, map_location="cpu", weights_only=True)`) |
| Tamano del repositorio | 3,2 GB |
| Pipeline declarado | `robotics` |
| Tareas | Lift, Stack, Sort |
| Miembros del ensemble | 3 actores |
| Ronda de entrenamiento | 41 (inicio del archivo) |
| Datos de entrenamiento | Dataset `StanleyYang/so101-replay-22854fb2` |

## Arquitectura y entrenamiento

La model card describe un ensemble de tres miembros entrenado en simulacion mediante DAgger (Dataset Aggregation) para el robot SO-101, con tareas de manipulacion Lift, Stack y Sort. No se detalla la arquitectura de red de los actores (capas, dimensiones, tipo de entrada/salida); solo se indica que son modelos PyTorch y que el checkpoint contiene los tres actores junto con el estado del optimizador AdamW, los estados RNG por miembro y la semilla del selector del ensemble.

El proceso de entrenamiento es iterativo por rondas. El archivo arranca en la ronda 41. En la ronda 44 se introdujo una randomizacion mas fuerte y, a partir de la ronda 54, las escenas severas representan el 10% de las nuevas correcciones de entrenamiento. La evaluacion se realiza en simulador con 300 ensayos fijos (100 por tarea) repartidos entre escenas nominales, Sim2Real, agresivas y extremas, mas un test severo adicional de 20 ensayos fijos por tarea que se reporta por separado y no afecta a la seleccion historica del modelo. La ventana de replay cubre la ronda actual mas hasta 24 rondas previas a partir de la 36; checkpoints anteriores pueden requerir datos de replay de las rondas 36-40, que quedan fuera de este archivo.

## Capacidades

- Ejecucion de politicas de manipulacion robotica en simulacion para tres tareas: Lift, Stack y Sort.
- Ensemble de tres miembros con selector basado en semilla, lo que permite agregar predicciones de los tres actores.
- Reanudacion exacta del entrenamiento: restauracion de actores, optimizadores AdamW (ambos momentos y contadores de paso), estados RNG de CPU y CUDA por miembro y semilla del selector.
- Evaluacion integrada mediante ficheros JSON con tasas de exito, caidas, timeouts y resultados por ensayo individual, desglosados por tarea y nivel de randomizacion.
- Trazabilidad de linaje y verificacion de integridad mediante `manifest.json` con checksums SHA-256.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision generica, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Reanudacion de entrenamiento DAgger: cargar `checkpoint.pt` con `weights_only=True`, verificar el SHA-256 del manifiesto, restaurar los tres actores, los optimizadores y los estados RNG, y continuar desde la ronda 42 con el codigo de entrenamiento SO-101 correspondiente y el historial de replay de la ronda actual mas hasta 24 rondas previas. Es adecuado porque el checkpoint conserva todo el estado necesario para una reanudacion determinista.
- Analisis de curvas de aprendizaje por ronda: usar `performance.json` para comparar tasas de exito entre rondas y niveles de randomizacion (nominal, Sim2Real, agresiva, extrema) y decidir si la randomizacion introducida en la ronda 44 mejora la robustez.
- Auditoria de evaluacion: revisar `validation.json` y `severe.json` para inspeccionar ensayos individuales, caidas y timeouts, y verificar que la seleccion historica del modelo no se ha contaminado con el test severo.
- Investigacion en Sim2Real: emplear las metricas del nivel Sim2Real para estudiar la brecha entre simulacion y robot fisico antes de desplegar, teniendo en cuenta que la model card advierte de que el rendimiento en robot fisico no esta establecido por estos tests.
- Estudio de ensembles en imitacion: comparar el comportamiento de los tres miembros y del selector con distinta semilla para analizar varianza entre politicas entrenadas conjuntamente.
- Reproducibilidad de experimentos: usar `parent.json`, `training.json`, `complete.json` y `manifest.json` para reconstruir el linaje, los contadores de entrenamiento y los checksums en un entorno de replicacion.
- Integracion en pipelines de evaluacion robotica: cargar el checkpoint en un bucle de evaluacion en simulador para generar nuevas metricas con escenas propias, reutilizando el formato de `performance.json`.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que `performance.json` contiene tasas de exito por tarea y nivel de randomizacion, calculadas sobre 300 ensayos fijos (100 por tarea) mas 20 ensayos severos por tarea, pero los valores concretos no aparecen en la informacion proporcionada. Tampoco se reportan comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,2 GB, pero incluye estado de optimizador, estados RNG y metadatos de evaluacion, por lo que el tamano de los pesos de inferencia es menor y no se puede derivar con precision.
- GPU recomendadas: no disponible. El checkpoint incluye estado RNG de CUDA, lo que indica que el entrenamiento se realizo con GPU NVIDIA, pero no se especifica el modelo.
- Cabe en GPU consumer: no disponible; no hay datos de huella de memoria.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `map_location="cpu"` y `weights_only=True`) y el codigo de entrenamiento SO-101 correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros ensembles o politicas DAgger para SO-101 con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Rendimiento en robot fisico no establecido: todas las metricas proceden de evaluacion en simulador; la model card lo advierte explicitamente.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial y la redistribucion quedan sin marco legal claro.
- Reanudacion incompleta para rondas antiguas: la ventana de replay cubre la ronda actual mas hasta 24 rondas previas a partir de la 36; checkpoints anteriores pueden requerir datos de las rondas 36-40 que no estan en este archivo.
- Carga segura obligatoria: debe verificarse el SHA-256 del manifiesto y cargar con `weights_only=True` para evitar ejecucion de codigo arbitrario en el pickle.
- Evaluacion retrospectiva: el quinto nivel (escenas severas) se evalua de forma retrospectiva para rondas anteriores y no afecta a la seleccion historica del modelo, lo que puede sesgar comparaciones entre rondas.
- Cobertura limitada de tareas: solo Lift, Stack y Sort; no hay evidencia de generalizacion a otras tareas de manipulacion.
- Sin datos de arquitectura ni de parametros: no es posible estimar coste computacional, latencia ni requisitos de memoria a partir de la informacion disponible.
- Subidas asincronas: la model card advierte de que los pesos y los datos pueden terminar de subirse en momentos distintos, por lo que conviene comprobar la integridad del archivo antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyYang/so101-multitask-22854fb2
- Checkpoints por ronda: https://huggingface.co/StanleyYang/so101-multitask-22854fb2/tree/main/runs/22854fb2efef489d8891df28c087a6ab
- Dataset de entrenamiento: https://huggingface.co/datasets/StanleyYang/so101-replay-22854fb2
