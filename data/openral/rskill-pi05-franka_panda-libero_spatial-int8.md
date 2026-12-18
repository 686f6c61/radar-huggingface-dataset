# OpenRAL/rskill-pi05-franka_panda-libero_spatial-int8

## Resumen

rskill-pi05-franka_panda-libero_spatial-int8 es un paquete de inferencia robótica ("rSkill") publicado por OpenRAL que empaqueta π0.5 de Physical Intelligence, un modelo vision-language-action (VLA) de tipo flow-matching con backbone PaliGemma de 3 B de parámetros, afinado sobre el benchmark LIBERO. El paquete está especializado en el embodiment Franka Panda y en tareas de manipulación del subconjunto LIBERO-Spatial.

Su rasgo diferencial es la cuantización: los pesos se cargan en bf16 y se cuantizan en el momento de la carga con LLM.int8 (bitsandbytes `Linear8bitLt` sobre capas Linear con al menos 4 M de elementos), lo que reduce el pico de memoria de 8,06 GB a 6,35 GB y permite ejecutar el modelo en GPUs de 8 GB donde bf16 no llega a cargar. El coste es notable: la tasa de éxito baja del 95 % al 62 % y la latencia por paso se multiplica por 2,6.

Es relevante porque documenta de forma explícita el compromiso entre memoria y precisión en VLA cuantizados, y porque los pesos de π0.5 no son Apache-2.0: la licencia es de investigación permisiva y el uso comercial exige un acuerdo con Physical Intelligence.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone PaliGemma de 3 B + cabeza de acciones flow-matching (π0.5) |
| Parametros totales | 3,4 B (backbone); total del paquete no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM.int8 (8-bit, cuantizacion en carga); NF4 4-bit soportado pero descartado por perdida de politica; TensorRT FP8 via openral-pro |
| Idiomas soportados | en |
| Licencia | permissive-research (Physical Intelligence); uso comercial requiere acuerdo con el proveedor |
| Formato de pesos | checkpoint bf16 de LeRobot (sin pack pre-cuantizado); cuantizacion aplicada al cargar |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5: un backbone vision-language PaliGemma de 3 B de parámetros que procesa observaciones visuales e instrucciones en lenguaje natural, acoplado a una cabeza de acciones entrenada con flow-matching que genera trayectorias de control continuas para el robot. El modelo base es `lerobot/pi05_libero_finetuned_v044`, es decir, π0.5 ya afinado sobre LIBERO en formato LeRobot v0.44; este paquete no reentrena, sino que cuantiza ese checkpoint al cargarlo.

La innovación técnica del paquete es la estrategia de cuantización. LLM.int8 aplica descomposición de precisión mixta (`Linear8bitLt`) solo a capas Linear con 4 M o más elementos de peso, y se ejecuta en el momento de la carga desde el checkpoint bf16, sin necesidad de un pack pre-cuantizado. El autor descarta NF4 4-bit porque, aunque cabe en memoria, obtiene 0/5 en `libero_spatial` y destruye la política por completo. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural (pipeline `robotics`).
- Control de un robot Franka Panda en tareas de pick-and-place del benchmark LIBERO-Spatial.
- Comprensión de instrucciones en inglés (único idioma declarado).
- Ejecución de episodios completos en simulación MuJoCo: el ejemplo documentado resuelve la tarea 0 de LIBERO-Spatial en 77 pasos.
- Carga con cuantización int8 en el momento de la inferencia para ajustarse a GPUs de 8 GB.
- Override de precisión por ejecución (`OPENRAL_QUANTIZATION_DTYPE=bf16`) y ruta acelerada con TensorRT FP8 en hardware NVIDIA mediante openral-pro.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del bucle de control ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas VLA en GPUs de gama consumer: el paquete permite ejecutar π0.5 en tarjetas de 8 GB donde bf16 no carga, útil para reproducir experimentos de LIBERO en equipos modestos aceptando la caída de éxito al 62 %.
- Investigación en cuantización de modelos robóticos: sirve como caso de estudio controlado del compromiso memoria-precisión, con datos medidos de 300 episodios y comparativa directa bf16 frente a int8.
- Prototipado de tareas de manipulación con Franka Panda en simulación: el escenario LIBERO-Spatial y el ejemplo de MuJoCo permiten validar pipelines de percepción-acción antes de pasar a hardware real.
- Integración en el runtime OpenRAL: el paquete se instala como rSkill y se lanza con `openral sim run`, lo que facilita incorporarlo a flujos de benchmark reproducibles con configuración YAML.
- Referencia para despliegue acelerado: la ruta TensorRT FP8 de openral-pro alcanza 78,9 ms por llamada de política con 49/50 de éxito, idéntico a bf16, y sirve de guía para entornos de producción con NVIDIA.
- Docencia y formación en robótica basada en aprendizaje: el modelo y sus scripts de benchmark ilustran el ciclo completo de un VLA, desde la observación visual hasta la acción continua, con métricas públicas y reproducibles.

## Benchmarks y rendimiento

Mediciones del autor sobre LIBERO-Spatial, tareas 0/1/2, semilla 42, `max_steps=220`, n=50 por tarea y por brazo (300 episodios en total), en una GB10:

| dtype | Tarea 0 | Tarea 1 | Tarea 2 | Total | Latencia media por paso | Memoria pico |
|---|---|---|---|---|---|---|
| bf16 | 98 % | 94 % | 94 % | 143/150 = 95 % | 9,6 ms | 8,06 GB |
| int8 | 76 % | 22 % | 82 % | 93/150 = 62 % | 24,8 ms | 6,35 GB |

La diferencia de éxito entre bf16 e int8 es de unos 33 puntos (Fisher exacto, p = 4e-13) y la latencia por paso es 2,6 veces mayor en int8. La varianza por tarea es alta en int8 (22 % a 82 %), por lo que el autor advierte de que un spot-check de una sola tarea puede resultar engañoso.

Con TensorRT FP8 en NVIDIA (openral-pro), la política alcanza 78,9 ms por llamada frente a los 190 ms de bf16 eager, con 49/50 de éxito, idéntico a bf16.

El alcance de estas cifras son tres de las diez tareas de LIBERO-Spatial, por lo que deben leerse como comparación equivalente entre precisiones, no como puntuación de suite. El autor descarta la cifra antigua de "0,5-0,7 en ejecuciones de 10 episodios" por ruido excesivo (desviación binomial de ~0,16 con n=10). NF4 4-bit obtiene 0/5 en `libero_spatial`.

## Requisitos de hardware

- VRAM mínima: 8,1 GB según el manifiesto (`min_vram_gb`), aunque el pico medido en int8 es de 6,35 GB y en bf16 de 8,06 GB; bf16 no carga en una GPU de 8 GB tras el driver.
- GPU recomendadas: cualquier GPU con 8 GB o más para int8; con 9 GB o más se recomienda bf16; TensorRT FP8 requiere NVIDIA con soporte de FP8.
- Cabe en GPU consumer de 8 GB solo en int8; el ejemplo documentado se ejecutó en una RTX 5090 y las mediciones de precisión en una GB10.
- Opciones de despliegue: runtime OpenRAL con librería LeRobot; `openral sim run` para simulación MuJoCo; openral-pro con TensorRT (`OPENRAL_PI05_TRT=1`, `OPENRAL_PI05_TRT_PRECISION=fp8_bf16_attn`). No se documentan vLLM, llama.cpp u Ollama, que no aplican a un VLA.
- Latencia: 24,8 ms por paso en int8, 9,6 ms en bf16 (GB10); 78,9 ms por llamada de política con TensorRT FP8 y 190 ms con bf16 eager. El manifiesto declara `latency_ms: 200.0`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-pi05-franka_panda-libero_spatial-int8 | 3,4 B (backbone) | no disponible | 62 % en 3 tareas LIBERO-Spatial (int8) | permissive-research (no comercial) | Hugging Face, runtime OpenRAL |
| lerobot/pi05_libero_finetuned_v044 (bf16) | 3,4 B (backbone) | no disponible | 95 % en las mismas 3 tareas | permissive-research | Hugging Face, LeRobot |
| openral-pro TensorRT FP8 de π0.5 | 3,4 B (backbone) | no disponible | 49/50, idéntico a bf16 | permissive-research | openral-pro |

No se dispone de datos de otros VLA comparables (por ejemplo, familias distintas a π0.5) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 degrada la precisión de forma dependiente de la tarea: 22 % en la tarea 1 frente a 82 % en la tarea 2, con una media del 62 %.
- La latencia por paso es 2,6 veces mayor en int8 que en bf16 (24,8 ms frente a 9,6 ms).
- NF4 4-bit no es una alternativa viable: obtiene 0/5 y destruye la política.
- Licencia no comercial: los pesos de π0.5 son de investigación permisiva; el despliegue comercial exige un acuerdo con Physical Intelligence y la carga requiere `OPENRAL_ALLOW_NONCOMMERCIAL=1`.
- Requiere OpenRAL Pro para formatos sub-16-bit: bajo la ADR-0123, la versión open source de OpenRAL solo carga fp32, fp16 y bf16.
- Solo inglés y un único embodiment (Franka Panda); el alcance de los benchmarks son tres de las diez tareas de LIBERO-Spatial.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible; al tratarse de un modelo de control, los fallos se manifiestan como acciones incorrectas más que como texto inventado.
- No hay flag CLI por ejecución para cambiar el dtype; el override debe hacerse mediante `OPENRAL_QUANTIZATION_DTYPE` o `policy_extras.dtype` en el manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-pi05-franka_panda-libero_spatial-int8
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Benchmark LIBERO: https://libero-project.github.io/
- Paper referenciado (arXiv:2410.24164): https://arxiv.org/abs/2410.24164
