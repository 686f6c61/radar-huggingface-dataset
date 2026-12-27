# NukeTorch/Nubotics

## Resumen
Nubotics es un modelo de política robótica (visión-lenguaje-acción) publicado por NukeTorch y orientado a la ejecución de tareas de manipulación en Apple Silicon. Toma dos fotogramas de cámara, el estado del brazo y una instrucción en lenguaje natural, y devuelve un bloque de 16 acciones de control. Su relevancia radica en la optimización agresiva de inferencia: cuantización int8 con dos escalas por valor, un "speculative eye model" destilado que sustituye al codificador visión-lenguaje completo y un flujo de acciones resuelto en un único paso de denoising, lo que reduce la latencia en un MacBook Pro M5 Max a 18,81 ms por llamada.

El repositorio ocupa 14,2 GB y declara 3.144.016.000 parámetros totales en el checkpoint safetensors, aunque el autor nombra el modelo como "1.7B" en la model card; esa discrepancia entre nombre comercial y metadatos del Hub no está resuelta en la información disponible. El modelo no entrena pesos propios todavía: reutiliza los pesos de NVIDIA GR00T N1.7 afinados sobre LIBERO-10, y añade componentes propios en `nubotics.bin`. Se distribuye bajo NVIDIA Open Model License, lo que condiciona su uso comercial.

Actualmente es una propuesta de nicho con 51 descargas y 0 likes, creada el 21 de noviembre de 2026 y actualizada el 23 de diciembre de 2026. Su interés para desarrolladores e investigadores está en la ingeniería de despliegue: ejecutar políticas robóticas de forma económica en hardware de consumo, con hasta 16 robots servidos desde una sola máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy vision-lenguaje-accion derivada de GR00T N1.7 (clasica "robotics" en el Hub); incorpora speculative eye model destilado, cuantizacion int8 de dos exponentes y flujo de acciones en un paso |
| Parametros totales | 3.144.016.000 (metadatos del Hub); la model card lo denomina "Nubotics 1.7B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; entrada compuesta por dos fotogramas de camara, estado del brazo e instruccion en lenguaje natural; salida de 16 acciones por llamada |
| Tipos de cuantizacion | int8 con dos escalas por valor (columna y fila) en todas las capas lineales excepto la de entrada del modelo de accion, que permanece en 16 bits |
| Idiomas soportados | no disponibles (instrucciones en lenguaje natural, idiomas no declarados) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License); tokenizador Apache-2.0; componentes propios bajo NukeTorch license |
| Formato de pesos | safetensors (`model.safetensors`, pasos `policy_*_step_*.safetensors`), `nubotics.bin`, `config.json`, `model_config.json`, `policy_preprocessor.json`, `policy_postprocessor.json`, `train_config.json` |

## Arquitectura y entrenamiento
Una llamada recibe dos fotogramas de cámara, el estado del brazo y una instrucción, y devuelve un chunk de 16 acciones. El componente clave es el "speculative eye model": un módulo rápido y entrenado que realiza la función de visión (lee las dos cámaras y la instrucción) y entrega al modelo de acción la misma representación que produciría el modelo visión-lenguaje completo. Se destiló a partir de las salidas del propio modelo completo sobre episodios de entrenamiento de LIBERO-10 y se validó frente al modelo completo antes de su publicación.

La inferencia es íntegramente int8 en todas las capas lineales salvo la entrada del modelo de acción (16 bits). Cada valor lleva dos escalas: una de columna, fijada a partir de los pesos y de activaciones calibradas una vez sobre fotogramas grabados, y otra de fila, calculada en tiempo de ejecución con el máximo de la fila. Además, el flujo del policy se resuelve en un solo paso de denoising en lugar de cuatro, y el servidor agrupa en una misma llamada las peticiones pendientes de varios robots, cada una con su instrucción.

En cuanto al entrenamiento, no hay datos propios: la información indica que Nubotics ejecuta hoy los pesos de NVIDIA GR00T N1.7 afinados sobre LIBERO-10 (revisión `5ee08ab09fac5c5ef2388a14c882ea825ac861db`), con `config.json` tomado de NVIDIA GR00T-N1.7-3B (revisión `373d34e2723d928870157d07dc216a19a624b5bb`) y tokenizador de Qwen/Qwen3-VL-2B-Instruct (revisión `89644892e4d85e24eaac8bacfd4f463576704203`). El número de tokens de entrenamiento, la composición del dataset, el número de episodios y si hubo RLHF o DPO no están disponibles. El autor declara que su siguiente fase es entrenar los pesos por sí mismo.

## Capacidades
- Control robótico de manipulación: genera chunks de 16 acciones a partir de dos cámaras, el estado del brazo y una instrucción.
- Seguimiento de instrucciones en lenguaje natural para tareas de LIBERO-10.
- Servido multi-robot: agrupa en una única llamada las peticiones concurrentes de varios robots, cada uno con su propia instrucción; se han reportado hasta 16 robots simultáneos sobre un MacBook Pro.
- Especialización en Apple Silicon mediante el motor NukeTorch (versión 1.0.5 citada en los benchmarks).
- Inferencia cuantizada en int8 de extremo a extremo con doble escala.
- Flujo de acción resuelto en un paso de denoising.
- Capacidades de visión-lenguaje general (razonamiento textual, código, matemáticas, tool calling, modo thinking): no disponibles; el modelo está configurado como policy robótica y la información disponible no documenta esas funciones.
- Multilingüismo: no disponible; el tokenizador procede de Qwen3-VL-2B-Instruct, pero no se declaran idiomas soportados.

## Casos de uso
- Investigación en manipulación de laboratorio: el modelo ejecuta políticas entrenadas sobre LIBERO-10 en tiempo real (20 pasos de control por segundo, un chunk nuevo cada 8 pasos) sobre un portátil, lo que permite reproducir experimentos sin clústeres GPU.
- Orquestación de celdas con varios brazos: el servidor agrupa peticiones de hasta 16 robots y alcanza 86,6 chunks por segundo en total (181,7 ms de latencia por robot a 16 robots), adecuado para líneas con varios puestos de trabajo independientes.
- Prototipado de robots de bajo coste: al requerir 4,1 GB de RAM en pico y 48,8 W de CPU más GPU, es viable sobre un MacBook Pro sin hardware dedicado de NVIDIA.
- Evaluación de ingeniería de inferencia: sus métricas de energía (0,90 J por chunk frente a 8,38 J en la ruta de LeRobot/PyTorch) sirven como referencia para reducir el consumo de políticas robóticas en despliegues embebidos.
- Bucle cerrado de control en investigación: con 18,81 ms por llamada es posible cerrar el bucle a 20 Hz con margen para el procesamiento del resto del sistema.
- Demostraciones y formación: los vídeos de LIBERO-10 con uno y con ocho robots con instrucciones distintas en una misma llamada permiten ilustrar el comportamiento del modelo en entornos simulados.
- Integración en pipelines Python de robótica: el motor NukeTorch expone una API que sustituye a la ruta convencional, reduciendo memoria de 27,1 GB a 4,1 GB en el mismo hardware.

## Benchmarks y rendimiento
Los datos publicados corresponden a simulaciones de LIBERO-10 y a mediciones en un MacBook Pro M5 Max con 48 GB, macOS 27.2.1, conectado a corriente.

Comparación con una sola llamada activa:

| Metrica | Nubotics (NukeTorch) | GR00T N1.7 (ruta Mac de LeRobot) | NVIDIA H100, TensorRT |
|---|---:|---:|---:|
| Llamada (mediana) | 18,81 ms | 349,3 ms | 22,9 ms |
| Chunks de accion por segundo | 53,2 | 2,86 | 43,7 |
| RAM en pico | 4,1 GB | 27,1 GB | no disponible |
| Potencia CPU + GPU | 48,8 W | 24,0 W | no disponible |
| Energia por chunk de accion | 0,90 J | 8,38 J | no disponible |
| Exito en LIBERO-10 (500 episodios) | 89,2% (446/500) | no disponible | no disponible |

Escalado con varios robots en una misma llamada:

| Robots simultaneos | Chunks por segundo en total | Respuesta por robot |
|---:|---:|---:|
| 2 | 67,2 | 29,8 ms |
| 4 | 79,3 | 50,5 ms |
| 8 | 86,2 | 92,8 ms |
| 16 | 86,6 | 181,7 ms |

Carga sostenida (flujos de cámara grabados de LIBERO-10, un chunk nuevo por fotograma):

| Robots | Chunks por segundo | Llamada (mediana) | Potencia CPU + GPU | Chunks por julio | RAM en pico |
|---|---:|---:|---:|---:|---:|
| 1 robot | 54,2 | 18,4 ms | 48,8 W | 1,11 | 4,1 GB |
| 8 robots, una tarea | 83,5 | 95,8 ms | 63,0 W | 1,33 | 5,1 GB |
| 8 robots, 8 tareas distintas | 81,6 | 98,1 ms | 62,6 W | 1,30 | 5,0 GB |
| 16 robots, 8 tareas distintas (60 s) | 83,2 | 194,0 ms | 57,0 W | 1,46 | 8,0 GB |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni evaluaciones de lenguaje general; todas las cifras son de robótica simulada o de latencia, memoria y energía.

## Requisitos de hardware
- RAM en pico medida en inferencia: 4,1 GB con un robot, 5,1 GB con ocho robots en la misma tarea y 8,0 GB con 16 robots y ocho tareas distintas.
- Hardware de referencia: MacBook Pro M5 Max de 48 GB; el modelo está etiquetado con `apple-silicon` y diseñado para el motor NukeTorch, por lo que la ruta de ejecución documentada es Apple Silicon.
- Consumo sostenido: 48,8 W con un robot y entre 57,0 W y 63,0 W con 8 a 16 robots (CPU más GPU).
- Cabe en GPU de consumo: sí, en el caso de Apple Silicon documentado (4,1 GB de RAM pico). No hay datos sobre GPU NVIDIA o AMD, ni sobre tarjetas tipo RTX 4090 o A100.
- Opciones de despliegue: motor NukeTorch 1.0.5 (ruta principal documentada); la ruta de NVIDIA (LeRobot 0.6.1 con PyTorch 2.11 sobre la GPU M5 Max o TensorRT en H100) se cita solo como referencia comparativa. No hay información sobre vLLM, llama.cpp, Ollama ni TGI, que además no son motores para políticas robóticas.
- Latencia y throughput: 18,81 ms por llamada y 53,2 chunks por segundo con un robot; hasta 86,6 chunks por segundo en total con 16 robots.
- Cierre de bucle: se han ejecutado episodios de LIBERO-10 en tiempo real a 20 pasos de control por segundo, con un chunk nuevo cada 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en LIBERO-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nubotics | 3.144.016.000 segun metadatos (marcado como 1.7B) | Dos fotogramas, estado del brazo e instruccion; 16 acciones por chunk | 89,2% de exito; 18,81 ms por llamada en M5 Max | NVIDIA Open Model License (+ NukeTorch license y Apache-2.0 en tokenizador) | Hugging Face, 51 descargas |
| GR00T N1.7 (LIBERO-10) | ~3B por la denominacion del checkpoint GR00T-N1.7-3B de la configuracion importada | Igual; 4 pasos de denoising | 349,3 ms por llamada en la ruta Mac de LeRobot; 22,9 ms en H100 con TensorRT | NVIDIA Open Model License | Requiere NVIDIA (ruta LeRobot o TensorRT) |
| LeRobot (framework de Hugging Face, version 0.6.1 citada) | Depende de la policy cargada | Depende de la policy | 349,3 ms por llamada con GR00T N1.7 en M5 Max | Apache-2.0 (framework) | Hugging Face |

La comparación es limitada: el Nubotics actual ejecuta los pesos de GR00T N1.7, por lo que la diferencia medida se debe a la ruta de inferencia (cuantización, eye model destilado, un solo paso de flow y motor NukeTorch), no a los pesos. No hay información sobre otros modelos de política robótica comparables.

## Limitaciones y advertencias
- Los pesos son de NVIDIA GR00T N1.7: el rendimiento en tareas distintas de LIBERO-10 no está documentado y la arquitectura propia del autor (eye model y cuantización) está calibrada sobre datos de LIBERO-10.
- El resultado de 89,2% en LIBERO-10 se ha comunicado con 500 episodios en un entorno simulado; la transferencia a robots reales no está verificada en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede generar acciones no válidas ante instrucciones fuera de la distribución de entrenamiento; no hay datos sobre tasas de fallo.
- Sesgos: no disponibles; no se detalla la composición del dataset de entrenamiento.
- Idiomas: no declarados; el tokenizador proviene de Qwen3-VL-2B-Instruct, pero no se confirma el rendimiento multilingüe de las instrucciones.
- Licencia: NVIDIA Open Model License aplica a los pesos, lo que impone restricciones para uso comercial y de redistribución; la información disponible no detalla las condiciones concretas.
- La model card se etiqueta como `license: other` en el Hub, mientras que la tabla de ficheros atribuye `apache-2.0` (según NVIDIA) a `model.safetensors`, `config.json` y los ficheros de policy; esta ambigüedad debe resolverse antes de un uso en producción.
- La discrepancia entre el nombre comercial "1.7B" y los 3.144.016.000 parámetros de los metadatos del Hub no está explicada.
- El despliegue documentado depende del motor NukeTorch y de Apple Silicon; no hay datos de rendimiento en GPU NVIDIA propias con este formato.
- Al agrupar peticiones de varios robots, la latencia por robot crece hasta 181,7 ms con 16 robots, lo que puede ser insuficiente para lazos de control más rápidos que 20 Hz.
- El autor indica que los pesos propios están pendientes de entrenamiento; la versión actual debe considerarse una optimización de inferencia sobre pesos de terceros.
- El repositorio tiene 51 descargas y 0 likes: es un artefacto reciente, sin validación externa documentada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NukeTorch/Nubotics
- Modelo base: https://huggingface.co/nvidia/gr00t17-lerobot-libero_10-640
- Checkpoint de NVIDIA usado para `model_config.json`: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Tokenizador: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Informe de benchmarks: https://nuketorch.ai/reports/nubotics-m5.pdf
- Vídeo de demostración (un robot): https://youtu.be/tctNRxkyYt8
- Vídeo de demostración (8 robots, 8 instrucciones): https://youtu.be/mPabfuphjLg
- Guía de despliegue de Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md
