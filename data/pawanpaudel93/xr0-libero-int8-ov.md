# pawanpaudel93/xr0-libero-int8-ov

## Resumen

XR0 LIBERO int8 OV es un paquete de política (policy package) para el motor `ov-policy` de Cascadia, derivado del modelo vision-language-action Xiaomi-Robotics-0-LIBERO de Xiaomi Robotics. Lo publica el usuario pawanpaudel93 como una conversión a OpenVINO con compresión de pesos INT8 asimétrica (NNCF) del checkpoint original, pensada para ejecutar políticas robóticas en CPUs y GPUs Intel. El modelo resuelve el problema de control robótico de manipulación a partir de instrucciones en lenguaje natural e imágenes de cámara: recibe el estado del robot y dos vistas visuales (base y muñeca izquierda) y emite una secuencia de acciones.

La relevancia de este paquete concreto es que corrige un error importante de una exportación anterior. Aquella exportación provenía del port a PyTorch de Intel, que eliminaba ruido en las 32 dimensiones de acción durante la inferencia (máscara de acción con todos los unos), mientras que el modelo original de Xiaomi solo procesa las dimensiones que selecciona su máscara de inferencia. La diferencia en las 7 dimensiones reales de LIBERO llegaba a 0,55 en unidades normalizadas. Este paquete incorpora la máscara de inferencia nativa de Xiaomi (`std > 1e-5` del `action_config.libero_all`, que conserva 7 de las 32 dimensiones) y usa el chunk nativo de 10 acciones.

El resultado es una política de 9,3 GB en el repositorio, con pesos INT8, entradas de estado de 8 dimensiones e imágenes RGB de 256x256, y salida de 10 acciones de 7 dimensiones. Está pensado para despliegue en entornos Intel mediante el motor Cascadia, que aún no tiene una release pública con este tipo de política.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimétrico (NNCF INT8_ASYM) sobre pesos; build f32 de referencia |
| Idiomas soportados | no disponible (las instrucciones de tarea se pasan como texto; el modelo base es de Xiaomi Robotics) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO (paquete `policy_package` para el motor `ov-policy`) |

## Arquitectura y entrenamiento

El modelo base es Xiaomi-Robotics-0-LIBERO, un modelo vision-language-action de Xiaomi Robotics entrenado para el benchmark LIBERO de manipulación robótica. La política consume tres entradas: un vector de estado de 8 dimensiones, una imagen de cámara base de 3x256x256 y una imagen de cámara de muñeca izquierda de 3x256x256, además de la cadena de tarea. Produce un chunk de 10 acciones de 7 dimensiones, que se corresponden con las dimensiones reales de LIBERO tras aplicar la máscara de inferencia.

La exportación a OpenVINO se hizo con el exportador de Intel (physical-ai-studio, commit `8f1324161ece`) partiendo del build de pesos f32 corregido, con la máscara de inferencia de Xiaomi, un chunk de 10 acciones y una entrada `noise`. Sobre esa base se aplicó compresión de pesos INT8 asimétrica con NNCF. La innovación técnica destacable de este paquete es precisamente la corrección de la máscara de acción: se toma una copia enmascarada de la acción antes del proyector de acciones, replicando el comportamiento de `modeling_mibot.py` de Xiaomi. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación a partir de instrucciones en lenguaje natural e imágenes: genera secuencias de 10 acciones de 7 dimensiones por llamada.
- Procesamiento multimodal de dos vistas (cámara base y muñeca izquierda) junto con el estado del robot de 8 dimensiones.
- Ejecución de tareas del benchmark LIBERO, como recoger un objeto y colocarlo en otro lugar.
- Formato de instrucción de tarea compatible con el evaluador de Xiaomi: la cadena se pasa capitalizada y con punto final (por ejemplo, `Pick up the black bowl between the plate and the ramekin and place it on the plate.`).
- Inferencia en CPU y GPU Intel mediante OpenVINO.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni generación de texto libre; el modelo es una política de acción, no un asistente conversacional.

## Casos de uso

- Evaluación de políticas LIBERO en hardware Intel: el paquete permite reproducir las tareas del benchmark LIBERO en CPU o GPU Intel sin necesidad de GPU NVIDIA, usando el motor Cascadia con `--engine ov-policy --device GPU`.
- Despliegue en robots de manipulación con instrucciones en lenguaje natural: el modelo traduce una orden como recoger un bol y ponerlo en un plato en una secuencia de 10 acciones ejecutables por el controlador del robot.
- Prototipado de pipelines de robótica en estaciones de trabajo sin acelerador dedicado: al ser INT8 y OpenVINO, se puede ejecutar en CPUs Intel convencionales para pruebas de integración.
- Validación de exportaciones y cuantizaciones: sirve como referencia para comparar el comportamiento de una política cuantizada frente al modelo PyTorch f32 original, con tolerancias documentadas de 1,0e-2 a 1,3e-2 en unidades normalizadas.
- Investigación en visión-lenguaje-acción: permite estudiar cómo afecta la máscara de acción y el chunk de 10 pasos al éxito de tareas de manipulación.
- Integración en el ecosistema Cascadia: útil para desarrolladores que quieran probar el motor `ov-policy` antes de su release pública, enviando estado, imágenes y tarea y recibiendo acciones denormalizadas.
- Benchmarking de latencia en CPU Intel: aunque no se publican cifras para este paquete INT8, el paquete fp16 hermano ofrece números de referencia para comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tasa de éxito en LIBERO) para este paquete INT8. La model card indica explícitamente que la precisión, la latencia y el éxito en tareas LIBERO en GPU f16 no se midieron para esta versión INT8, y remite al paquete fp16 (`pawanpaudel93/xr0-libero-fp16-ov`) para esas cifras.

La única verificación numérica disponible es la comparación con el modelo PyTorch f32 de Xiaomi en CPU OpenVINO f32, con las mismas entradas y el mismo ruido, en dos sorteos de ruido:

| Metrica | Valor |
|---|---|
| Diferencia máxima en unidades normalizadas | 1,0e-2 y 1,3e-2 |
| Diferencia media en unidades normalizadas | 2,8e-3 y 2,9e-3 |
| Diferencia máxima en unidades de acción servidas | 5,0e-3 y 4,8e-3 |
| Dimensiones evaluadas | 7 dimensiones reales de LIBERO |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 9,3 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más overhead de ejecución.
- GPU recomendadas: GPUs Intel (el paquete está pensado para CPUs y GPUs Intel mediante OpenVINO); no se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado para este paquete; al ser OpenVINO, el objetivo son iGPU y dGPU Intel, no GPUs de consumo NVIDIA.
- Opciones de despliegue: motor Cascadia con `cascadia run ./xr0-libero-int8-ov --engine ov-policy --device GPU`; requiere un build de Cascadia con el tipo de política `ov-policy`, que aún no está en una release (labscommunity/cascadia, en revisión).
- Latencia y throughput: no medidos para este paquete INT8; la model card remite al paquete fp16 para esas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xr0-libero-int8-ov (este) | no disponible | no disponible | OpenVINO INT8 | Apache-2.0 | Hugging Face, 0 descargas |
| pawanpaudel93/xr0-libero-fp16-ov | no disponible | no disponible | OpenVINO f16 | Apache-2.0 (presumible, mismo origen) | Hugging Face; incluye métricas de precisión, latencia y éxito LIBERO |
| XiaomiRobotics/Xiaomi-Robotics-0-LIBERO | no disponible | no disponible | PyTorch (checkpoint original) | Apache-2.0 | Hugging Face; referencia f32 |

La comparativa con otros modelos VLA de la misma categoría (por ejemplo, políticas para LIBERO de otros autores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Este paquete INT8 no tiene mediciones de precisión, latencia ni tasa de éxito en GPU f16; solo se verificó en CPU OpenVINO f32 frente al modelo PyTorch f32.
- Requiere un build de Cascadia con el tipo de política `ov-policy`, que no está en una release pública; sin él, el paquete no se puede servir.
- El cliente debe formatear la tarea como lo hace el evaluador de Xiaomi (capitalizar y añadir punto final); Cascadia pasa la cadena tal cual, así que un formato incorrecto puede degradar el comportamiento.
- Las imágenes deben llegar como uint8 RGB con la forma indicada (3x256x256) y el redimensionado lo hace el cliente.
- El modelo está especializado en las 7 dimensiones reales de LIBERO; no es un modelo de propósito general ni un asistente de texto.
- No se dispone de información sobre sesgos, riesgo de alucinación en lenguaje natural ni cobertura multilingüe, ya que no se documentan.
- La licencia Apache-2.0 permite uso comercial, pero este paquete es una copia modificada y convertida del modelo fuente; conviene conservar el aviso de licencia incluido en `LICENSE`.
- Al ser una conversión de terceros (no oficial de Xiaomi), la responsabilidad sobre la corrección de la exportación recae en el publicador; la model card documenta el error de la exportación anterior como advertencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pawanpaudel93/xr0-libero-int8-ov
- Modelo base: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-0-LIBERO
- Paquete fp16 hermano: https://huggingface.co/pawanpaudel93/xr0-libero-fp16-ov
- Motor Cascadia: https://github.com/labscommunity/cascadia
- Exportador de Intel (physical-ai-studio): referencia de commit `8f1324161ece` mencionada en la model card, sin URL directa disponible
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
