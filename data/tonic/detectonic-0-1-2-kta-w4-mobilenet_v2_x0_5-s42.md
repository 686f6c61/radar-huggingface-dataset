# Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42

## Resumen

detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42 es un modelo de clasificación de audio publicado por Tonic en Hugging Face, orientado a la detección acústica de drones y a la activación por palabra clave sonora (acoustic wake) en sistemas de contramedidas contra UAV (C-UAS). No se trata de un modelo de lenguaje, sino de un clasificador convolucional de audio exportado a ONNX para inferencia en el borde (edge AI). El identificador delata su composición: la familia detectonic versión 0.1.2, variante KTA, peso w4, arquitectura MobileNetV2 con factor de anchura 0,5 y semilla 42.

El modelo deriva del checkpoint Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 mediante cuantización, y se distribuye como artefacto ONNX para ejecución con onnxruntime. Su propósito es doble: por un lado, detectar la firma acústica de un dron en ventanas de audio de 5 segundos; por otro, actuar como etapa de activación (wake) que dispare el resto del pipeline de clasificación solo cuando se detecte un evento relevante, reduciendo el consumo energético en dispositivos desplegados.

La relevancia actual del modelo radica en su enfoque de eficiencia: la arquitectura ligera y la cuantización a 4 bits (w4) lo hacen apto para hardware de bajo consumo en escenarios de vigilancia acústica. La licencia Apache 2.0 facilita su integración comercial, aunque el acceso está restringido (gated) y los resultados publicados deben interpretarse con cautela, dado que la métrica de F1 sobre el conjunto held-out de wake es cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 con factor de anchura 0,5 (clasificador de audio sobre ventanas de 5 s) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 5 s) |
| Tipos de cuantizacion | pesos a 4 bits (w4) según el identificador del modelo |
| Idiomas soportados | no disponible (modelo de audio, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecución con onnxruntime) |

## Arquitectura y entrenamiento

El modelo se basa en MobileNetV2 con factor de anchura 0,5, una CNN ligera diseñada originalmente para visión y adaptada aquí a clasificación de audio. La entrada se organiza en ventanas de 5 segundos, coherente con el conjunto de validación denominado "windows_5s" del dataset Tonic/unified-drone-acoustic-cuas. La variante w4 indica cuantización de pesos a 4 bits, lo que reduce el tamaño del artefacto y el coste computacional en inferencia, a costa de una posible pérdida de precisión.

El entrenamiento se realizó sobre el dataset propietario unified-drone-acoustic-cuas, orientado a detección acústica de drones en contextos C-UAS. El modelo parte del checkpoint detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 (SqueezeNet 1.1 con pesos w3), lo que sugiere un proceso de destilación o reentrenamiento sobre una arquitectura distinta. No se dispone de información sobre el número de tokens o horas de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado más allá de lo indicado. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, propias de modelos de lenguaje y no aplicables aquí.

## Capacidades

- Clasificación de audio para detección de drones en ventanas de 5 segundos.
- Etapa de activación acústica (wake) para disparar pipelines posteriores solo ante eventos relevantes.
- Inferencia en el borde mediante onnxruntime, con pesos cuantizados a 4 bits.
- Diseño para sistemas C-UAS (contramedidas contra UAV) en entornos de vigilancia.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo acústico, no lingüístico).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Vigilancia acústica perimetral: el modelo procesa ventanas de 5 s de audio de micrófonos desplegados en el perímetro de instalaciones críticas y clasifica la presencia de drones, activando alertas solo cuando la confianza supera el umbral.
- Activación de bajo consumo en sensores remotos: al operar como etapa wake, mantiene dormido el resto del pipeline de clasificación hasta detectar una firma acústica de dron, reduciendo el consumo energético en nodos alimentados por batería o panel solar.
- Contramedidas C-UAS en infraestructuras aeroportuarias: integrado en sistemas de detección pasiva que complementan radar y RF para identificar aproximaciones de UAV no autorizados en zonas restringidas.
- Monitorización de espacios protegidos: despliegue en parques naturales o reservas para detectar vuelos de drones no autorizados que puedan afectar a fauna o infringir normativa.
- Seguridad en eventos multitudinarios: sensores acústicos distribuidos que alertan de la presencia de drones en recintos donde el espacio aéreo está restringido.
- Investigación en clasificación de audio embebida: sirve como referencia para estudiar el impacto de la cuantización w4 en arquitecturas ligeras (MobileNetV2 x0,5) sobre tareas de detección acústica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| unified_val_F1 | 0,9979 | windows_5s validation |
| wake_duty_cycle | 0,6482 | windows_5s validation |
| heldout_wake_F1 | 0 | held-out wake |

El F1 de validación unificada es muy alto (0,9979), pero el F1 sobre el conjunto held-out de wake es 0, lo que indica una incapacidad total de generalización a ese subconjunto. El ciclo de trabajo de wake (0,6482) sugiere que la etapa de activación se dispara aproximadamente el 65 % del tiempo, un valor alto para un mecanismo pensado para reducir activaciones. Estos datos deben tratarse con precaución: no están verificados y el resultado held-out nulo es una señal de alarma sobre la robustez del modelo fuera de la distribución de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de MobileNetV2 x0,5 con pesos w4, el artefacto es de pocos megabytes (el repositorio ocupa 0,0 GB según Hugging Face).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU y en aceleradores de borde (NPU, DSP, Coral, Jetson Nano o similares).
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con onnxruntime o runtimes optimizados para el borde.
- Opciones de despliegue: onnxruntime (principal), con posibles conversiones a TensorRT, OpenVINO o TFLite según el hardware destino.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia o categoría (detección acústica de drones con arquitecturas ligeras cuantizadas) con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El F1 sobre el conjunto held-out de wake es 0, lo que indica que el modelo no generaliza a ese subconjunto; no debe desplegarse en producción sin una validación propia sobre datos del dominio objetivo.
- El ciclo de trabajo de wake (0,6482) es elevado, lo que reduce el ahorro energético esperado de una etapa de activación.
- Los resultados de benchmarks no están verificados (verified: false) y proceden del propio autor.
- La cuantización w4 puede degradar la precisión frente a los pesos originales; no se documenta la pérdida exacta.
- El acceso al modelo está restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- No se documentan sesgos, pero al ser un clasificador acústico entrenado sobre un dataset específico, puede presentar falsos positivos ante sonidos con firma espectral similar a la de un dron (por ejemplo, cortacéspedes, ventiladores o motores).
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentación sobre el dataset subyacente deben evaluarse antes de integrarlo en productos.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- Perfil del autor: https://huggingface.co/Tonic
- No se han encontrado en la búsqueda web enlaces adicionales relevantes (papers, blogs o repos) sobre este modelo.
