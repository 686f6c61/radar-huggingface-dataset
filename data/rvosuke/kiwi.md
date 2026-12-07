# Rvosuke/KIWI

## Resumen

KIWI (Key-Interval World Imagination) es una política robótica adaptativa desarrollada por el autor independiente Rvosuke, publicada en Hugging Face bajo el identificador Rvosuke/KIWI. No es un modelo de lenguaje, sino un modelo de control para manipulación robótica que incorpora un predictor de intervalos clave (Key-Interval Predictor) cuya función es decidir cuándo invocar al llamado World Expert durante la ejecución de tareas de manipulación.

El modelo se distribuye con pesos entrenados sobre el benchmark RoboTwin y con anotaciones a nivel de fotograma para RoboTwin y DexJoCo. Su relevancia radica en la propuesta de un esquema de razonamiento adaptativo aplicado a robótica: en lugar de ejecutar el módulo de imaginación del mundo en cada paso, el predictor selecciona intervalos concretos, lo que en principio reduce el coste computacional del componente más pesado de la política.

El checkpoint publicado contiene 3.595.079.443 parámetros en formato safetensors, con un repositorio de 7,8 GB repartido en dos ficheros de pesos. La información pública no detalla la arquitectura interna, la longitud de contexto ni los idiomas soportados, y la licencia es un acuerdo propio (kiwi-release-terms) que debe consultarse antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica con Key-Interval Predictor y World Expert; detalles internos no publicados) |
| Parametros totales | 3.595.079.443 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | kiwi-release-terms (license: other, con LICENSE.md propio) |
| Formato de pesos | safetensors (model-00001-of-00002.safetensors, model-00002-of-00002.safetensors, con model.safetensors.index.json) |

## Arquitectura y entrenamiento

La model card describe KIWI como una política robótica adaptativa con "Key-Interval World Imagination". El componente central es un Key-Interval Predictor que decide cuándo llamar al World Expert durante la manipulación, es decir, un mecanismo de activación condicional de un módulo de imaginación del mundo. La información pública no especifica si el backbone es un transformer, un modelo híbrido o una arquitectura específica de políticas visuomotoras, ni detalla el número de tokens, la composición del dataset o si se emplearon técnicas de RLHF o DPO.

El entrenamiento se apoya en dos conjuntos de demostraciones con anotaciones a nivel de fotograma. Para RoboTwin se utilizan 50 tareas, 2.500 demostraciones y 551.931 fotogramas; para DexJoCo, 11 tareas, 1.100 demostraciones y 523.763 fotogramas. Las anotaciones se distribuyen en ficheros Parquet con las columnas index, episode_index, frame_index y key_interval (booleana), manteniendo el orden de fotogramas de las demostraciones originales. El repositorio incluye además el código de carga en el repositorio GitHub del autor, ya que los pesos requieren la implementación de la política KIWI para su uso.

## Capacidades

- Control de manipulación robótica en tareas del benchmark RoboTwin (50 tareas entrenadas).
- Control de manipulación con objetos aleatorizados en el benchmark DexJoCo (11 tareas entrenadas).
- Predicción de intervalos clave para decidir cuándo activar el World Expert, reduciendo llamadas al módulo de imaginación.
- Aprendizaje a partir de demostraciones con etiquetas a nivel de fotograma (key_interval).
- Integración con el ecosistema LeRobot a través de los datasets de demostraciones referenciados.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Investigación en manipulación robótica con RoboTwin: el modelo puede evaluarse sobre las 50 tareas del benchmark usando los pesos publicados y el código del autor, sirviendo como línea base para comparar políticas adaptativas frente a políticas que invocan el World Expert en cada paso.
- Manipulación con objetos aleatorizados: los pesos y anotaciones de DexJoCo permiten estudiar la robustez frente a variaciones de objeto en 11 tareas, un escenario habitual en entornos no estructurados.
- Estudio de activación condicional de módulos costosos: el Key-Interval Predictor es reutilizable como objeto de análisis para medir cuánto se reduce la carga del World Expert y con qué pérdida de éxito en la tarea.
- Reproducción de experimentos: las anotaciones Parquet con key_interval y el sidecar configurable (key_interval_sidecar_root) permiten reentrenar o afinar la política sobre los mismos datos con etiquetas consistentes.
- Generación de nuevas etiquetas de intervalos clave: el esquema de anotación puede aplicarse a otras demostraciones en formato LeRobot para extender el entrenamiento a tareas adicionales.
- Docencia e investigación en políticas visuomotoras: el par de checkpoints y el código abierto facilitan prácticas sobre entrenamiento de políticas con imaginación del mundo y evaluación en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe la composición de los datos de entrenamiento (50 tareas y 551.931 fotogramas en RoboTwin; 11 tareas y 523.763 fotogramas en DexJoCo) sin reportar tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada. Como referencia de orden de magnitud, 3.595 millones de parámetros en fp32 ocupan aproximadamente 14,4 GB, en fp16 unos 7,2 GB y en int8 unos 3,6 GB, sin contar el World Expert ni el resto del pipeline de la política.
- GPU recomendadas: no disponibles. Por tamaño del checkpoint, se requiere una GPU con al menos 16-24 GB de VRAM para cargar los pesos en fp16, aunque el consumo real depende de los módulos adicionales de la política.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 24 GB (RTX 3090, RTX 4090) si se carga en fp16, siempre que el pipeline completo no añada módulos adicionales; no confirmado por el autor.
- Opciones de despliegue: carga mediante la implementación de la política KIWI del repositorio GitHub del autor, con descarga de pesos vía huggingface-cli. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas con activación adaptativa de un módulo de imaginación del mundo) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia kiwi-release-terms es un acuerdo propio; es imprescindible revisar LICENSE.md antes de cualquier uso, incluido el comercial, ya que las condiciones no están resumidas en la model card.
- El modelo está entrenado exclusivamente sobre RoboTwin y DexJoCo; no hay evidencia de generalización a otros entornos, robots o tareas fuera de esos benchmarks.
- No se documentan sesgos, pero al ser una política entrenada con demostraciones concretas hereda las limitaciones de distribución de esos datos (objetos, posiciones y tareas específicas).
- No se publican métricas de robustez, tasa de éxito ni análisis de fallos, por lo que el riesgo de comportamiento incorrecto en producción no puede cuantificarse.
- La carga de pesos depende del código del repositorio GitHub del autor; no hay integración documentada con frameworks estándar de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación externa conocida.
- No se especifican idiomas ni capacidades lingüísticas; no debe emplearse como modelo de lenguaje.
- Las fechas de creación y actualización del repositorio (diciembre de 2026) deben tratarse con cautela al evaluar la madurez del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rvosuke/KIWI
- Página del proyecto: https://baizey.rvosuke.com/kiwi/
- Código: https://github.com/Rvosuke/kiwi
- Licencia: https://huggingface.co/Rvosuke/KIWI/blob/main/LICENSE.md
- Dataset RoboTwin-LeRobot: https://huggingface.co/datasets/SJTU-DENG-Lab/RoboTwin-LeRobot
- Dataset DexJoCo-LeRobot (objetos aleatorizados): https://huggingface.co/datasets/Rvosuke/LIBERO_LeRobot/tree/main/WLA-Archive/dexjoco/datasets/DexJoCo-LeRobot/rand_obj
