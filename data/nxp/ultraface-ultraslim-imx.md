# nxp/ultraface-ultraslim-imx

## Resumen

Ultraface ultraslim para i.MX es una variante recortada y cuantizada del detector facial Ultra-Light-Fast-Generic-Face-Detector-1MB original de Linzaer, adaptada por NXP para ejecutarse en sus plataformas de borde: los MPU de la familia i.MX (8M Plus, 93, 95 y 952) y los MCU i.MX RT1170, i.MX RT700 y MCX-N947. El modelo recibe una imagen RGB de 128x128 píxeles y devuelve un tensor fijo de 172 detecciones ancla en bruto con puntuaciones de clase y coordenadas de caja, sin decodificación ni supresión de no máximos dentro del grafo.

La relevancia de esta ficha es acotada y muy específica: no es un modelo de lenguaje ni un sistema multimodal, sino un detector facial de 257.700 parámetros y 38,0 MFLOPs que ocupa 374 KB en int8. Su interés reside en la ingeniería de despliegue: cuantización completa int8, compilación con Vela para la NPU Ethos-U65 del i.MX 93 y con eIQ Neutron para el i.MX 95 y el i.MX 952, además de exportaciones en cabeceras C para TensorFlow Lite Micro en MCU.

La licencia es MIT, heredada del modelo original, y el repositorio incluye los scripts de regeneración (`recipe.sh`), un ejemplo de inferencia (`example.py`) y un script de evaluación (`evaluate.py`). No se trata de un modelo de reconocimiento facial: solo localiza caras, no las identifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera de deteccion facial (Ultraface, variante ultraslim), basada en el modelo original de Linzaer |
| Parametros totales | 257.700 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 128x128) |
| Tipos de cuantizacion | int8 post-training quantization, entrada int8 y salida int8 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | LiteRT `.tflite` (MPU) y cabeceras C byte-array para TensorFlow Lite Micro (MCU) |
| Entrada | RGB (1, 128, 128, 3), int8, normalizada como `(pixel - 127) / 128` |
| Salida | Tensor (172, 6) con detecciones ancla en bruto de los tres niveles mas gruesos |
| FLOPS | 38,0 M |
| Tamano del fichero (int8) | 374 KB |
| Framework de origen | PyTorch |

## Arquitectura y entrenamiento

El modelo deriva del detector Ultra-Light-Fast-Generic-Face-Detector-1MB, una CNN ligera que regresa cuatro coordenadas de caja y una puntuacion de confianza por cada ancla detectada. La variante ultraslim reduce la resolucion de entrada de 320x240 a 128x128, elimina el nivel de salida mas fino (de modo que solo detecta caras de tamano razonable) y retira del grafo la supresion de no maximos, el umbral de confianza y el top-k, que pasan a ejecutarse en `example.py` y `evaluate.py`. El grafo resultante produce un tensor fijo de (172, 6) a partir de los tres niveles de salida mas gruesos.

La conversion parte del modelo PyTorch original, pasa por un modelo guardado de TensorFlow (`convert_tensorflow.py`) y termina en TensorFlow Lite. La cuantizacion int8 se calibro con 100 imagenes muestreadas de un subconjunto de ImageNetV2 con licencia comercialmente usable, ya que WIDER FACE no puede emplearse para calibracion por restricciones de licencia. Para el i.MX 93 se compilo con Vela (`--accelerator-config ethos-u65-256 --optimise Performance`, etiquetas `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`); para el i.MX 95 y el i.MX 952 se convirtio con el SDK eIQ Neutron en versiones 3.1.3, 3.2.1 y 3.2.3. Las exportaciones para MCU usan el compilador eIQ Neutron para MCX-N947 (`--target mcxn94x`) y i.MX RT700 (`--target imxrt700`), y la cabecera del i.MX RT1170 envuelve el modelo int8 sin compilacion para NPU.

## Capacidades

- Deteccion de caras en imagenes RGB de 128x128 píxeles, devolviendo cajas delimitadoras y puntuaciones de confianza por ancla.
- Deteccion limitada a caras de tamano relativamente grande, al haberse eliminado el nivel de salida mas fino.
- Inferencia totalmente cuantizada int8, con interfaz int8 de entrada y salida.
- Ejecucion en NPU: Ethos-U65 en i.MX 93, eIQ Neutron en i.MX 95 e i.MX 952, y aceleracion VX en i.MX 8M Plus.
- Ejecucion en MCU mediante TensorFlow Lite Micro a traves de eIQ Media Processing Pipeline (MPP).
- Post-procesado externo al grafo: umbral de confianza y supresion de no maximos implementados en los scripts de ejemplo y evaluacion.
- No realiza reconocimiento ni identificacion facial.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Desbloqueo o activacion por presencia en dispositivos empotrados: el detector localiza la cara en un fotograma de 128x128 y el sistema decide si hay una persona frente a la camara, con un coste de 38 MFLOPs por inferencia que cabe en el presupuesto de un MCU.
- Control de acceso perimetral de bajo consumo: integrado en un i.MX 93 con NPU Ethos-U65, permite detectar caras en flujos de camara y delegar la identificacion a un segundo modelo o a un servicio externo, manteniendo el detector en el borde.
- Automatizacion de encuadre en videollamadas y captura: el modelo proporciona las coordenadas de la cara para que el pipeline recorte o centre la imagen antes de codificar, sin necesidad de GPU dedicada.
- Analitica de aforo y presencia en comercio minorista: deteccion de caras por fotograma para contar personas en una zona, ejecutada en un i.MX 8M Plus con delegado VX y post-procesado en CPU.
- Vision artificial industrial en MCU: en un i.MX RT1170 o MCX-N947, el detector puede ejecutarse como cabecera C de TensorFlow Lite Micro para tareas de seguridad (por ejemplo, verificar que un operario lleva proteccion facial) dentro de un ciclo de control en tiempo real.
- Prototipado de sistemas de vision en camaras IP y wearables: el reducido tamano de 374 KB y la interfaz int8 facilitan su integracion en firmware con memoria flash y RAM limitadas, usando `recipe.sh` para regenerar los artefactos si se cambia la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de complejidad computacional: 38,0 MFLOPs, 257.700 parametros y 374 KB en int8. No se incluyen metricas de precision (mAP, recall, falsos positivos) ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para MPU y MCU sin memoria grafica dedicada.
- Plataformas objetivo: i.MX 8M Plus (delegado VX), i.MX 93 (NPU Ethos-U65 con Vela), i.MX 95 e i.MX 952 (NPU eIQ Neutron), i.MX RT1170, i.MX RT700 y MCX-N947 (TensorFlow Lite Micro).
- GPU de consumo: no aplica; no se documenta soporte para CUDA ni para GPUs de escritorio.
- Opciones de despliegue: runtime eIQ LiteRT (TensorFlow Lite) con el delegado NPU correspondiente en MPU; TensorFlow Lite Micro con eIQ Media Processing Pipeline en MCU.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Memoria: el fichero int8 ocupa 374 KB, lo que permite almacenarlo en flash de MCU; el tensor de salida fijo es de 172x6 valores.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultraface ultraslim (este modelo) | 257.700 | 128x128 RGB int8 | (172, 6) anclas en bruto | MIT | Hugging Face (nxp/ultraface-ultraslim-imx) |
| Ultraface slim original (Linzaer) | no disponible | 320x240 RGB | cajas + confianza con NMS en grafo | MIT | GitHub (Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB) |
| Alternativas de deteccion facial en borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con otros detectores faciales ligeros no esta disponible en la informacion proporcionada. La diferencia principal frente al Ultraface slim original es la reduccion de resolucion, la eliminacion del nivel fino y la externalizacion del post-procesado, ademas de la compilacion especifica para NPU de NXP.

## Limitaciones y advertencias

- Solo detecta caras; no realiza reconocimiento ni identificacion de personas.
- Al eliminar el nivel de salida mas fino, no detecta caras pequenas o lejanas en la imagen.
- La resolucion de entrada fija de 128x128 limita la precision en escenas con caras de pocos píxeles.
- El grafo devuelve anclas en bruto: es obligatorio aplicar umbral de confianza y supresion de no maximos fuera del modelo, tal como hacen `example.py` y `evaluate.py`.
- La calibracion int8 se hizo con 100 imagenes de un subconjunto de ImageNetV2, no con WIDER FACE por restricciones de licencia; esto puede afectar a la calibracion en dominios faciales especificos.
- No se han publicado metricas de precision, sesgo o robustez en la informacion disponible; no se puede evaluar el riesgo de falsos positivos o negativos sin una validacion propia.
- La licencia MIT permite uso comercial, pero se hereda del modelo original de Linzaer y conviene revisar `MODEL_LICENSE` para confirmar las condiciones de la obra derivada.
- El modelo esta compilado para plataformas NXP concretas; fuera de esas plataformas habria que recompilar o usar el `.tflite` generico con el runtime adecuado.
- No dispone de soporte multilingue, tool calling ni razonamiento; no debe evaluarse con los criterios de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nxp/ultraface-ultraslim-imx
- Modelo original Ultra-Light-Fast-Generic-Face-Detector-1MB: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Vela (compilador Ethos-U de NXP): https://github.com/nxp-imx/ethos-u-vela
- Licencia del modelo original: `MODEL_LICENSE` en el repositorio de Hugging Face
- Scripts incluidos en el repositorio: `recipe.sh`, `example.py`, `evaluate.py`, `convert_tensorflow.py`, `ultraslim.patch`
