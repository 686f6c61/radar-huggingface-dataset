# Rvosuke/KIWI

## Resumen

KIWI (Key-Interval World Imagination) es una política robótica adaptativa desarrollada por Rvosuke y un equipo de investigadores (Zeyang Bai, Kaichen Zhou, Xinhai Chang, Feng Chen, Nan Huang, Mengyu Wang y Fangneng Zhan). No es un modelo de lenguaje: es un modelo de robótica orientado a manipulación, publicado en Hugging Face con el pipeline `robotics`. Resuelve el problema de decidir cuándo invocar a un "World Expert" (un modelo de imaginación del mundo) durante la ejecución de tareas de manipulación, mediante un componente llamado Key-Interval Predictor.

El modelo se distribuye con pesos entrenados sobre el benchmark RoboTwin, y su repositorio incluye además anotaciones a nivel de fotograma (etiquetas `key_interval`) para RoboTwin y DexJoCo. La relevancia actual reside en su enfoque de invocación selectiva de cómputo costoso: en lugar de ejecutar el World Expert en cada paso, KIWI aprende a identificar los intervalos clave donde la imaginación del mundo aporta valor, lo que reduce el coste computacional en inferencia robótica.

El checkpoint principal contiene 3.595.079.443 parámetros (aproximadamente 3,6 mil millones) en formato safetensors, con un tamaño de repositorio de 7,8 GB repartido en dos ficheros de pesos. La información disponible no detalla la arquitectura interna concreta ni la longitud de contexto; la model card se centra en el uso práctico y en los datos de anotación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica con Key-Interval Predictor y World Expert) |
| Parametros totales | 3.595.079.443 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | kiwi-release-terms (pesos y anotaciones); código original bajo MIT |
| Formato de pesos | safetensors (model-00001-of-00002.safetensors, model-00002-of-00002.safetensors, con model.safetensors.index.json) |

## Arquitectura y entrenamiento

La información disponible describe KIWI como una política robótica adaptativa que incorpora un Key-Interval Predictor encargado de decidir cuándo llamar al World Expert durante la manipulación. La model card no detalla la arquitectura subyacente (transformer, híbrida u otra), ni el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

Sí se documenta el proceso de anotación y los datos asociados al entrenamiento. Las anotaciones `key_interval` son etiquetas a nivel de fotograma (Boolean) para demostraciones limpias de RoboTwin (50 tareas, 2.500 demostraciones, 551.931 fotogramas) y demostraciones con aleatorización de objetos de DexJoCo (11 tareas, 1.100 demostraciones, 523.763 fotogramas). Cada fila Parquet conserva `index`, `episode_index` y `frame_index`, y los ficheros mantienen el orden de fotogramas de las demostraciones correspondientes. En la configuración de entrenamiento se indica `key_interval_sidecar_root` apuntando a `annotations/robotwin/sidecars` o `annotations/dexjoco/sidecars`.

## Capacidades

- Manipulación robótica: ejecución de políticas de control para tareas de manipulación en los benchmarks RoboTwin y DexJoCo.
- Selección adaptativa de cómputo: el Key-Interval Predictor determina cuándo invocar al World Expert, evitando su uso en todos los pasos.
- Imaginación del mundo (world imagination): integración de un World Expert que aporta predicción del entorno en los intervalos clave identificados.
- Aprendizaje a partir de demostraciones: uso de etiquetas a nivel de fotograma para entrenar la detección de intervalos clave.
- Evaluación en benchmarks: soporte para RoboTwin (50 tareas) y DexJoCo (11 tareas con aleatorización de objetos).
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Manipulación robótica en RoboTwin: desplegar la política con los pesos `KIWI-RoboTwin` para resolver las 50 tareas del benchmark, cargando los ficheros safetensors en `checkpoints/KIWI-RoboTwin/` mediante la implementación del repositorio de código.
- Manipulación con objetos aleatorizados en DexJoCo: utilizar las anotaciones y la configuración de sidecars de DexJoCo para entrenar o afinar la política en las 11 tareas con variación de objetos, un escenario más cercano a entornos reales no estructurados.
- Investigación en políticas adaptativas: emplear el Key-Interval Predictor como componente de estudio para reducir la frecuencia de invocación del World Expert y medir el compromiso entre coste computacional y éxito de la tarea.
- Reentrenamiento con nuevas demostraciones: reutilizar el formato de anotación (Parquet con `key_interval` booleano) para etiquetar demostraciones propias y apuntar `key_interval_sidecar_root` a los nuevos sidecars.
- Evaluación comparativa de benchmarks de robótica: usar los pesos y las anotaciones como línea base reproducible en RoboTwin y DexJoCo frente a otras políticas de manipulación.
- Docencia y prototipado en robótica: partir del código MIT y de los pesos publicados para experimentar con imaginación del mundo en manipulación, siempre respetando los términos de la licencia de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta el volumen de datos de anotación (RoboTwin: 50 tareas, 2.500 demostraciones, 551.931 fotogramas; DexJoCo: 11 tareas, 1.100 demostraciones, 523.763 fotogramas), pero no incluye tasas de éxito ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 3.595.079.443 parámetros y pesos safetensors, el repositorio ocupa 7,8 GB, lo que sugiere pesos en una precisión reducida; no se especifica la cuantización ni el pico de memoria en ejecución.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño de los pesos (7,8 GB) es compatible con GPUs de consumo con memoria suficiente, pero la información no lo verifica ni detalla los requisitos del World Expert.
- Opciones de despliegue: la carga requiere la implementación de la política del repositorio de código (https://github.com/Rvosuke/kiwi). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP (MMLU, HumanEval, GSM8K) ni usarse para generación de texto.
- Licencia restrictiva en los pesos: los pesos de RoboTwin y las anotaciones se rigen por `kiwi-release-terms` (LICENSE.md), distinta del MIT del código; es necesario revisar los términos antes de cualquier uso comercial.
- Idiomas no aplicables: al ser un modelo de robótica, la fila de idiomas no tiene sentido técnico y no se documenta.
- Dependencia del código: los pesos no son autónomos; requieren la implementación de la política del repositorio para cargarse y ejecutarse.
- Alcance limitado a los benchmarks publicados: RoboTwin y DexJoCo; no se documenta generalización a otros entornos o robots.
- Sin datos de sesgos ni de alucinación: no se han publicado evaluaciones de robustez, seguridad física ni fallos en manipulación.
- Sin métricas de rendimiento publicadas: no es posible estimar la tasa de éxito ni comparar con alternativas a partir de la información disponible.
- Fecha de publicación futura en los metadatos (creado 2026-12-07): conviene verificar la vigencia y el estado del repositorio antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Rvosuke/KIWI
- Página del proyecto: https://baizey.rvosuke.com/kiwi/
- Código: https://github.com/Rvosuke/kiwi
- Paper (PDF): https://arxiv.org/pdf/2612.08995
- Paper (abstract): https://arxiv.org/abs/2612.08995
- Licencia del código (MIT): https://github.com/Rvosuke/kiwi/blob/main/LICENSE
- Términos de los pesos: LICENSE.md en el repositorio de Hugging Face
- Dataset RoboTwin-LeRobot: https://huggingface.co/datasets/SJTU-DENG-Lab/RoboTwin-LeRobot
- Dataset DexJoCo-LeRobot: https://huggingface.co/datasets/Rvosuke/LIBERO_LeRobot/tree/main/WLA-Archive/dexjoco/datasets/DexJoCo-LeRobot/rand_obj
