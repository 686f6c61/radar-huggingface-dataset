# OpenRAL/rskill-sam2_1-any-grasped_object_mask-bf16

## Resumen

rskill-sam2_1-any-grasped_object_mask-bf16 es un paquete de inferencia (un "rSkill") publicado por OpenRAL que envuelve el modelo de segmentación promptable SAM 2.1 Hiera-small de Meta (facebook/sam2.1-hiera-small) para una tarea muy concreta: obtener la máscara binaria del objeto que un robot tiene agarrado en sus pinzas. No es un modelo nuevo ni un reentrenamiento: es un manifiesto `rskill.yaml` que añade comprobación de capacidades, presupuestos de latencia y registro local sobre los pesos originales, que no se copian en el repositorio.

El problema que resuelve es de robótica real: en simulación, MuJoCo puede decir con precisión qué objeto lleva el robot, pero en hardware físico esa información no existe. Este skill responde a una única pregunta geométrica ("¿qué píxeles de este frame de muñeca pertenecen al objeto entre las pinzas?") para que el productor de evidencia de agarre del HAL acote la carga transportada usando profundidad real en lugar de ground truth del simulador. Se invoca una vez por evento de agarre, soltado o reagarre, no por frame.

Es relevante por su envelope de recursos: 74 MiB de pesos, 297 MiB de pico asignado y 53 ms de mediana en caliente sobre una RTX 4070 Laptop de 8 GB, lo que permite mantenerlo residente junto a un VLA de ~3,5 GiB. Emite máscaras y nada más: no genera acciones ni acciona actuadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (Hiera-small), transformer de segmentación promptable con `Sam2Model` + `Sam2Processor` en transformers |
| Parametros totales | no disponible (pesos: 74 MiB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada redimensionada internamente a 1024×1024) |
| Tipos de cuantizacion | bf16 (dtype de cómputo); no se aplica cuantización adicional |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa lenguaje, solo prompts geométricos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors vía transformers (no se copian pesos en el repo; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El paquete no entrena nada: envuelve `facebook/sam2.1-hiera-small`, un modelo de segmentación promptable de la familia SAM 2.1 con backbone Hiera-small. La innovación de SAM 2 respecto a SAM es la memoria de máscaras para vídeo, aunque este skill la usa en modo de imagen única: recibe un frame RGB de muñeca y uno o varios puntos de prompt (positivo en el TCP, negativos opcionales en las puntas de las pinzas) y devuelve hasta tres hipótesis de máscara anidadas (subparte, parte, objeto completo) con `multimask: true`.

La integración técnica es destacable: SAM 2.1 es una arquitectura de primera clase en `transformers`, así que corre en proceso mediante el backend `Sam2Segmenter` (`engine: sam2_hf`), sin venv lateral ni ZMQ. El prompt cruza el servicio `openral_msgs/srv/SegmentInView` como punto 3D, no como píxel, de modo que las intrínsecas de cámara quedan del lado de percepción; las máscaras vuelven como `sensor_msgs/Image[]` en `mono8` crudo. El backend ordena las máscaras por área ascendente y es el productor del HAL, que sí tiene el frame de profundidad, quien elige cuál es la carga. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades

- Segmentación promptable por punto: devuelve la máscara binaria del objeto sobre el que cae el prompt, sin vocabulario de clases ni etiquetas.
- Multimáscara: hasta tres hipótesis anidadas por prompt, ordenadas por área ascendente.
- Prompts negativos opcionales en las puntas de las pinzas para excluir las mordazas del objeto.
- Salida a resolución nativa del frame de entrada, más un `mask_scores_advisory` por máscara que se registra en la traza pero nunca se umbraliza ni se usa para seleccionar.
- Agnóstico al embodiment: cualquier cámara RGB de muñeca de al menos 320×240.
- Escenas declaradas: tabletop, cocina, interior, doméstico.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un segmentador de un solo disparo.

## Casos de uso

- Acotado de carga transportada en robots reales: en cada evento de agarre, el productor de evidencia proyecta el TCP en la cámara de muñeca, pide la máscara, la intersecta con el canal de profundidad del mismo frame y ajusta hasta 16 primitivas acotadas de un `AttachedCollisionObject` para que el kernel de seguridad compruebe colisiones con la carga.
- Sustitución de la introspección de MuJoCo en despliegue físico: donde el simulador da respuestas perfectas, este skill aporta una estimación basada en sensores reales con un coste de 297 MiB de pico.
- Estimación de extensión de payload: la máscara intersectada con profundidad permite calcular el volumen y la envolvente de lo agarrado antes de planificar un movimiento.
- Reagarre y soltado: al ejecutarse una vez por evento en lugar de por frame, encaja en máquinas de estados de manipulación sin cargar el bucle de control.
- Co-residencia con un VLA en GPUs de consumo: con 53 ms en caliente y 448 MiB reservados, puede mantenerse residente junto a un modelo visión-lenguaje-acción de ~3,5 GiB en una tarjeta de 8 GB.
- Exclusión de pinzas en la máscara: los prompts negativos en las puntas de las mordazas permiten separar el objeto de la herramienta en frames de muñeca donde ambos ocupan la imagen.
- Prototipado de percepción en laboratorio: servicio `SegmentInView` reutilizable para cualquier pipeline ROS 2 que necesite máscaras puntuales sin gestionar pesos ni entorno Python propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; no aplican a un segmentador. Sí hay medidas de recursos y latencia del autor sobre una RTX 4070 Laptop de 8 GB (transformers 5.5.4, torch 2.9.1+cu128, bf16, entrada 512², con ~3,5 GiB ya residentes de un VLA co-cargado):

| Métrica | SAM 2.1 hiera-small | SAM 3 (comparación) |
|---|---|---|
| Pesos | 74 MiB | 1645 MiB |
| Pico asignado | 297 MiB | 2037 MiB |
| Memoria reservada de torch | 448 MiB | 2262 MiB |
| Mediana en caliente | 53 ms | 418 ms |
| Primera llamada (fría) | 742 ms | 970 ms |

La latencia es plana respecto a la resolución de entrada (46–52 ms entre 224² y 1024²) porque `Sam2Processor` siempre redimensiona a 1024² internamente. En la sonda de calidad con dos frames reales, un caso de muñeca obtuvo score 0,842 cubriendo el 5,4% del frame (aisló la goma y excluyó las pinzas), mientras que un caso en tercera persona obtuvo score 0,978 cubriendo el 59,8% del frame (el mantel entero), lo que motivó que nada aguas abajo confíe en la confianza del modelo.

## Requisitos de hardware

- VRAM estimada: 297 MiB de pico asignado y 448 MiB reservados de torch en bf16; el autor declara `min_vram_gb: 0.45`.
- GPU recomendadas: cualquier GPU con al menos ~0,5 GB libres; validado en RTX 4070 Laptop de 8 GB y co-residente con un VLA de ~3,5 GiB.
- Cabe holgadamente en GPU de consumo (RTX 3060, 4060, 4070, 4090, etc.) e incluso junto a otros modelos en tarjetas de 8 GB.
- Despliegue: en proceso vía transformers (`Sam2Model` + `Sam2Processor`) con el backend `Sam2Segmenter` (`engine: sam2_hf`); el HAL accede por el servicio ROS 2 `SegmentInView`. No requiere vLLM, llama.cpp ni Ollama.
- Latencia: 53 ms de mediana en caliente, 742 ms en frío; el autor lo mantiene residente y precalentado al activar el nodo porque la primera llamada no cabe en la barrera de ~100 ms del HAL (`latency_ms: 100.0`).

## Comparativa con modelos similares

| Modelo | Pesos | Pico de memoria | Latencia en caliente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-sam2_1-any-grasped_object_mask-bf16 | 74 MiB | 297 MiB | 53 ms | Apache-2.0 | Hugging Face (OpenRAL) |
| SAM 3 (referencia del autor) | 1645 MiB | 2037 MiB | 418 ms | no disponible | no disponible |
| SAM 2.1 Hiera-small original (facebook) | 74 MiB | no disponible | no disponible | Apache-2.0 | Hugging Face |

Frente al SAM 2.1 Hiera-small original, este paquete añade el manifiesto rSkill, la comprobación de capacidades, el contrato de servicio y los presupuestos de latencia, sin modificar los pesos. Frente a SAM 3, la diferencia es de orden de magnitud en memoria y latencia, a costa de un alcance funcional mucho más estrecho. No se dispone de datos de otros segmentadores comparables en la información proporcionada.

## Limitaciones y advertencias

- La confianza del modelo no es fiable: en la sonda del autor, un score de 0,978 correspondió a una máscara del 59,8% del frame que cubría el mantel entero; por diseño, el score se registra pero nunca se umbraliza ni se usa para seleccionar.
- El skill no elige entre las tres hipótesis de máscara: no tiene profundidad y depende de que el productor del HAL, con el frame de profundidad, seleccione la correcta mediante geometría.
- No aporta semántica: no dice qué es el objeto, solo qué píxeles pertenecen al punto promptado; no hay vocabulario de clases.
- Diseñado para una sola captura por evento de agarre, soltado o reagarre; no es un segmentador de vídeo por frame pese a la herencia de SAM 2.
- La latencia no mejora reduciendo la resolución de la cámara de muñeca, porque la entrada se redimensiona siempre a 1024².
- La primera llamada tarda 742 ms, incompatible con la barrera de ~100 ms del HAL; requiere precalentamiento explícito al activar el nodo.
- El modelo base está entrenado sobre datos de imágenes generales; sesgos específicos de dominio no se detallan en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial; el modelo base facebook/sam2.1-hiera-small también es Apache-2.0 según la información disponible.
- El repositorio no contiene los pesos (tamaño 0.0 GB): la descarga efectiva depende de `facebook/sam2.1-hiera-small`.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-sam2_1-any-grasped_object_mask-bf16
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- Paper de SAM 2 (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
