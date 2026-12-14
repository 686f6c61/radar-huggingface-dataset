# yrpark/pi05-vision-grasp_chip-dagger_touchmoe-ft5k

## Resumen

pi05_vision_grasp_chip_dagger_touchmoe (ft5k) es un modelo de politica robotica (vision-language-action) desarrollado por el usuario de Hugging Face yrpark, construido sobre el modelo base pi0.5 de Physical Intelligence. El modelo aborda el problema de la fusion multimodal en tareas de agarre (grasping) con realimentacion tactil: la columna vertebral (backbone) es exclusivamente visual y nunca ve datos tactiles, mientras que los tokens tactiles de AnyTouch2 llegan a la accion unicamente a traves de un experto dedicado dentro de una arquitectura de mezcla de expertos (MoE).

La innovacion principal es el enrutamiento denso (top_k=3) que mezcla tres expertos: camara superior, camara de pinza y tacto. De este modo, el peso del enrutador asignado al experto tactil constituye una medida interpretable del uso que la politica hace del sentido del tacto. El modelo se entrena mediante DAgger (Dataset Aggregation) partiendo de un modelo visual previo, con 5000 pasos de ajuste fino.

El repositorio ocupa 9.7 GB e incluye parametros, estadisticas de normalizacion, estado del entrenador y scripts de analisis de contribucion de sentidos. No se han publicado resultados de evaluacion en simulador (marcados como pendientes) ni benchmarks numericos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5) con backbone visual y cabecera MoE de tres expertos (camara superior, camara de pinza, tacto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (enrutamiento denso top_k=3 sobre tres expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repositorio con directorio `4999/` que contiene params, norm stats y train_state) |

## Arquitectura y entrenamiento

El modelo parte del backbone vision-only de pi0.5, que procesa imagenes de camara superior y de pinza. La senal tactil se inyecta mediante tokens de AnyTouch2 que solo son visibles para el experto tactil dentro de una capa MoE con enrutamiento denso (top_k=3). El enrutador mezcla los tres expertos con los hiperparametros utility 0.01, solo 0.1 y balance 0 (este ultimo fijado en el commit 8f209b7). No se aplica sense dropout, de modo que el peso del enrutador del experto tactil refleja directamente la dependencia de la politica respecto al tacto. El tokenizador tactil y la capa MoE se inicializan desde cero.

El entrenamiento se realiza con datos DAgger durante 5000 pasos, con learning rate coseno de 2.5e-5 a 2.5e-6, warmup de 200 pasos, batch de 64 y semilla 42. El punto de partida es el modelo visual DAgger `yrpark/pi05-vision-grasp_chip-dagger-r2` en el paso 4999, no el modelo de demostracion visual por defecto del repositorio. El repositorio incluye el script `sense_contribution.py` aplicado sobre fotogramas de entrenamiento para analizar la contribucion de cada sentido.

## Capacidades

- Control robotico de agarre (grasping) guiado por vision y tacto en tareas de manipulacion.
- Fusion multimodal de dos camaras (superior y pinza) con senal tactil mediante MoE.
- Enrutamiento interpretable: el peso del experto tactil cuantifica el uso del tacto por parte de la politica.
- Entrenamiento con DAgger para mejora iterativa de la politica a partir de datos de interaccion.
- Analisis de contribucion de sentidos mediante scripts incluidos en el repositorio.
- Soporte de reanudacion de entrenamiento gracias al `train_state` incluido.

## Casos de uso

- Investigacion en fusion multimodal tactil-visual: el diseno de enrutamiento denso permite estudiar cuanto depende la politica del tacto frente a la vision, usando el peso del enrutador como metrica cuantitativa.
- Agarre de objetos con oclusion parcial: cuando la camara superior no distingue bien la geometria del objeto, el experto tactil puede aportar informacion complementaria a traves de los tokens de AnyTouch2.
- Manipulacion en entornos con iluminacion variable: al mantener un backbone visual y un experto tactil separados, el modelo puede compensar vision degradada con realimentacion tactil.
- Desarrollo de politicas con DAgger: el modelo sirve como punto de partida para ciclos iterativos de recogida de datos y reentrenamiento en tareas de agarre.
- Analisis de interpretabilidad de politicas MoE: los scripts de contribucion de sentidos permiten auditar que modalidad domina en cada fase de la tarea.
- Reproduccion de experimentos academicos: la configuracion documentada (hiperparametros, semilla, commits) facilita la replicacion en laboratorios de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 9.7 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se enmarca en el ecosistema openpi (Physical Intelligence); no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no son el objetivo tipico de un modelo de politica robotica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_vision_grasp_chip_dagger_touchmoe (ft5k) | no disponible | no disponible | VLA con MoE vision+tacto | other | Hugging Face (yrpark) |
| pi0.5 (base) | no disponible | no disponible | VLA vision-only | no disponible | Referenciado como base |
| pi05-vision-grasp_chip-dagger-r2 | no disponible | no disponible | VLA vision-only con DAgger | no disponible | Hugging Face (yrpark) |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay evaluacion en simulador publicada; el rendimiento real de la politica es desconocido.
- El backbone nunca ve datos tactiles, por lo que la calidad de la fusion depende enteramente del experto tactil y del enrutador.
- El tokenizador tactil y la capa MoE se inicializan desde cero, lo que puede implicar menor madurez que componentes preentrenados.
- La licencia es "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- No se especifican idiomas ni capacidades de lenguaje general; es un modelo de politica robotica, no un modelo conversacional.
- Riesgo de sobreajuste a la distribucion de datos DAgger empleada; la generalizacion a objetos o entornos nuevos no esta documentada.
- No se detallan sesgos conocidos ni riesgos de alucinacion en el contexto de la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-grasp_chip-dagger_touchmoe-ft5k
- Modelo base de partida (DAgger visual): https://huggingface.co/yrpark/pi05-vision-grasp_chip-dagger-r2
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base (commits 1914d09 y 8f209b7; documentacion MoE en docs/moe.md)
