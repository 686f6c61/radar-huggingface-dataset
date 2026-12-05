# nxp/mnasnet-a1-075-imx

## Resumen

MNasNet-A1 0.75 es una red neuronal convolucional para clasificación de imágenes en 1000 clases de ImageNet, descubierta mediante búsqueda de arquitecturas neuronales (NAS) orientada a hardware móvil por investigadores de Google. El modelo original se publicó junto con el paper "MnasNet: Platform-Aware Neural Architecture Search for Mobile" (arXiv:1807.11626) y su implementación de referencia vive en el repositorio tensorflow/tpu. Esta variante concreta, publicada por NXP, es un derivado cuantizado a int8 y compilado para las NPU de los procesadores i.MX 8M Plus, i.MX 93, i.MX 95 y i.MX 952.

El interés de esta ficha no reside en la arquitectura en sí (un modelo pequeño de 2,9 millones de parámetros y 447 MOPS a 224x224), sino en el empaquetado para edge: NXP distribuye artefactos TFLite ya compilados con los delegados NPU correspondientes (VX, Ethos-U y Neutron), junto con los scripts de receta, un ejemplo de inferencia y un script de evaluación. Esto permite desplegar clasificación de imágenes en placas i.MX sin tener que reproducir el pipeline de cuantización y compilación.

El modelo es relevante para quienes construyen sistemas de visión embebidos con requisitos estrictos de latencia y consumo, y quieren un punto de partida verificado por el fabricante del silicio. La licencia Apache-2.0 del modelo original se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MNasNet-A1 con multiplicador de profundidad 0.75, descubierta por NAS |
| Parametros totales | 2,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija) |
| Tipos de cuantizacion | int8 post-training full-integer (entrada uint8, salidas float32 e int64) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT), variantes compiladas para NPU por plataforma |
| Entrada | imagen color (1, 224, 224, 3), dtype uint8 |
| Salidas | vector de probabilidades (1, 1000) float32 y ArgMax escalar int64 |
| Coste computacional | 447 MOPS a 224x224 |
| Tamano de fichero (int8) | 3,3 MB (3.410.880 bytes) |
| Framework origen | TensorFlow / Keras (SavedModel mnasnet-a1-075) |

## Arquitectura y entrenamiento

MNasNet-A1 es una red convolucional diseñada mediante búsqueda de arquitecturas con conciencia de plataforma: la función objetivo del NAS incorpora la latencia real medida en un dispositivo móvil, no solo la precisión. El resultado es una arquitectura con bloques de convolución separable en profundidad, conexiones residuales y una estructura de capas optimizada para hardware con recursos limitados. La variante 0.75 reduce el número de canales respecto al modelo base, quedando en 2,9 millones de parámetros y 447 MOPS.

El modelo original se entrenó sobre ImageNet (1000 clases). Sobre esa base, NXP aplica una cuantización completa a enteros con el convertidor de TFLite usando calibración post-entrenamiento con un subconjunto de aproximadamente 100 imágenes de ImageNetV2 de uso comercial, alimentadas como valores de píxel en bruto en el rango [0, 255] (el SavedModel original realiza su propio escalado de entrada). Después, los artefactos se compilan con los toolchains correspondientes: Vela para la NPU Ethos-U65 del i.MX 93 (tags lf-6.18.20_2.0.0 y lf-6.18.37_2.1.0) y el SDK eIQ Neutron para i.MX 95 e i.MX 952. En i.MX 95 solo funciona la conversión con Neutron SDK 3.2.3 o superior, porque versiones anteriores fallan por una limitación conocida de saturación de FP32Scale.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a partir de una imagen RGB de 224x224.
- Salida de vector de probabilidades por clase más el índice ArgMax, apta para pipelines de decisión aguas abajo.
- Inferencia acelerada por NPU en i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65 vía Vela), i.MX 95 e i.MX 952 (Neutron).
- Ejecución sobre el runtime LiteRT (TensorFlow Lite) en las plataformas soportadas.
- Reproducibilidad del pipeline mediante `recipe.sh`, con ejemplo de inferencia (`example.py`) y evaluación (`evaluate.py`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa ni procesamiento de lenguaje: es un clasificador puro.

## Casos de uso

- Inspección visual en línea de producción: clasificar piezas o productos en cadenas de fabricación usando la NPU del i.MX 8M Plus, con un modelo de 3,3 MB que cabe íntegramente en memoria y deja la CPU libre para el control del proceso.
- Detección preliminar en cámaras inteligentes: ejecutar clasificación ImageNet como etapa de filtrado o etiquetado en dispositivos de videovigilancia y domótica basados en i.MX 93, aprovechando el bajo consumo del Ethos-U65.
- Clasificación de especies o categorías en aplicaciones de campo: desplegar el modelo en equipos portátiles con i.MX 95 o i.MX 952 para tareas de identificación de fauna, flora o materiales con conectividad intermitente.
- Preetiquetado en pipelines de datos: usar el modelo como clasificador rápido para generar etiquetas iniciales sobre grandes volúmenes de imágenes antes de una revisión humana o de un modelo mayor.
- Prototipado de sistemas de visión embebidos: servir como referencia funcional para validar la cadena LiteRT + delegado NPU antes de sustituir el clasificador por un modelo propio entrenado con las clases del dominio.
- Automatización de clasificación documental o de producto en kioscos y terminales de punto de venta: integrar el modelo en flujos de captura de imagen para categorizar objetos o productos en tiempo real sobre hardware i.MX de bajo coste.
- Educación y evaluación de toolchains: emplear los artefactos y scripts incluidos para comparar el rendimiento de los distintos delegados NPU (VX, Ethos-U, Neutron) entre placas i.MX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión top-1/top-5 ni cifras de latencia o throughput por plataforma; solo declara el coste computacional de 447 MOPS y el tamaño del modelo (2,9 M de parámetros, 3,3 MB en int8).

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para NPU embebidas, no para GPU de escritorio.
- Plataformas objetivo: NXP i.MX 8M Plus (delegado VX), i.MX 93 (NPU Ethos-U65, compilado con Vela), i.MX 95 e i.MX 952 (SDK eIQ Neutron).
- Memoria: el fichero int8 ocupa 3,3 MB, por lo que el modelo cabe holgadamente en la memoria de cualquier placa i.MX soportada.
- Runtime: LiteRT (TensorFlow Lite) con el delegado NPU correspondiente; los artefactos están precompilados por plataforma y versión de BSP/SDK.
- Versiones: i.MX 93 requiere BSP lf-6.18.20_2.0.0 o lf-6.18.37_2.1.0 con el tag de Vela correspondiente; i.MX 95 requiere Neutron SDK 3.2.3; i.MX 952 admite Neutron SDK 3.1.3, 3.2.1 y 3.2.3.
- GPU de escritorio: no es el objetivo del artefacto; para ejecución en CPU/GPU habría que usar el modelo TFLite sin compilar o el SavedModel original de TensorFlow.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| MNasNet-A1 0.75 (esta ficha, NXP) | 2,9 M | 224x224 RGB | int8 + compilado NPU i.MX | Apache-2.0 | Clasificación ImageNet en edge i.MX |
| MobileNetV2 (referencia habitual) | ~3,4 M (alpha 1.0) | 224x224 RGB | float / int8 segun variante | Apache-2.0 | Clasificación móvil, sin compilación NPU específica |
| MobileNetV3-Small | ~2,5 M | 224x224 RGB | float / int8 segun variante | Apache-2.0 | Clasificación móvil con bloques SE y h-swish |
| EfficientNet-B0 | ~5,3 M | 224x224 RGB | float / int8 segun variante | Apache-2.0 | Clasificación con mejor precisión a mayor coste |

La diferencia clave frente a estas alternativas no es la arquitectura, sino el empaquetado: solo esta variante de NXP incluye artefactos precompilados y verificados para las NPU de i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952, con scripts de reproducción y evaluación. Los datos de precisión comparada no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no procesa texto, audio ni vídeo de forma nativa; cada fotograma debe tratarse como imagen independiente.
- Restringido a las 1000 clases de ImageNet; no reconoce categorías fuera de ese vocabulario sin reentrenamiento.
- La cuantización int8 puede degradar la precisión respecto al modelo en punto flotante; la calibración se hizo con aproximadamente 100 imágenes de ImageNetV2, un conjunto reducido que puede no representar dominios muy distintos.
- La compilación para NPU está ligada a versiones concretas de BSP y SDK; usar una versión distinta puede requerir recompilar con `recipe.sh`.
- En i.MX 95 solo funciona la conversión con Neutron SDK 3.2.3 o superior por la limitación de saturación de FP32Scale.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del dataset ImageNet (desequilibrios de clases y sesgos culturales o geográficos en las imágenes de entrenamiento).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los artefactos derivados y de las imágenes de calibración empleadas por NXP.
- No hay métricas publicadas de precisión ni latencia en esta ficha; para producción conviene ejecutar `evaluate.py` en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/mnasnet-a1-075-imx
- Paper original MNasNet: https://arxiv.org/abs/1807.11626
- Implementación de referencia en tensorflow/tpu: https://github.com/tensorflow/tpu/tree/master/models/official/mnasnet
- Vela (compilador Ethos-U de NXP): https://github.com/nxp-imx/ethos-u-vela
- Licencia Apache-2.0: https://github.com/tensorflow/tpu/blob/master/LICENSE
- Asset i.MX 8M Plus: https://huggingface.co/nxp/mnasnet-a1-075-imx/blob/main/assets/imx8mplus/mnasnet-a1-075_uint8_float32.tflite
- Asset i.MX 93 (BSP lf-6.18.20_2.0.0): https://huggingface.co/nxp/mnasnet-a1-075-imx/blob/main/assets/imx93/lf-6.18.20_2.0.0/mnasnet-a1-075_uint8_float32_vela.tflite
- Asset i.MX 93 (BSP lf-6.18.37_2.1.0): https://huggingface.co/nxp/mnasnet-a1-075-imx/blob/main/assets/imx93/lf-6.18.37_2.1.0/mnasnet-a1-075_uint8_float32_vela.tflite
- Asset i.MX 95 (Neutron SDK 3.2.3): https://huggingface.co/nxp/mnasnet-a1-075-imx/blob/main/assets/imx95/3.2.3/mnasnet-a1-075_uint8_float32_converted.tflite
- Asset i.MX 952 (Neutron SDK 3.1.3): https://huggingface.co/nxp/mnasnet-a1-075-imx/blob/main/assets/imx952/3.1.3/mnasnet-a1-075_uint8_float32_converted.tflite
