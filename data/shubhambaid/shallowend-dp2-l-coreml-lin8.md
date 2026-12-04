# shubhambaid/shallowend-dp2-l-coreml-lin8

## Resumen

Depth Pro 2 L Core ML 8-bit es una conversión no oficial del modelo de estimación de profundidad Depth Pro 2 L de Apple a formato Core ML, con todos los pesos cuantizados a int8. El autor, shubhambaid, lo publica como parte del estudio "Shallow End", que evalúa la fidelidad de distintas rutas de despliegue (GPU, CPU, Neural Engine) frente al modelo original en PyTorch FP32. El modelo resuelve estimación de profundidad métrica a partir de una única imagen RGB, con salida en profundidad inversa.

La relevancia de esta ficha es práctica: demuestra que una cuantización lineal simétrica int8 por canal, aplicada con coremltools 9.0 sin reentrenamiento, mantiene una diferencia media inferior al 0,5 % respecto a FP32 en conjuntos de test completos (iBims-1 y KITTI Eigen). El paquete ocupa 320 MiB frente a 638 MiB de la versión FP16 sin comprimir. Se distribuye en dos resoluciones fijas: 480x640 y 352x1216 píxeles.

La licencia es la Apple Machine Learning Research Model License, que restringe el uso a investigación científica no comercial. No es un modelo de lenguaje: no genera texto ni soporta tool calling; su única tarea es la estimación de profundidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad de Apple, exportado a Core ML) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija: 480x640 o 352x1216) |
| Tipos de cuantización | int8 lineal simétrica por canal de salida (pesos con al menos 2048 elementos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apple Machine Learning Research Model License (solo investigación no comercial) |
| Formato de pesos | Core ML `.mlpackage` (dos paquetes: 480x640 y 352x1216) |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Pro 2 L de Apple, un estimador de profundidad métrica de una sola imagen. Esta publicación no reentrena ni modifica la arquitectura: exporta los pesos originales con el exportador oficial de Apple (repositorio ml-depth-pro-2, commit `aa389cb`, sin modificar) como paquetes Core ML de una sola imagen (ventana 1). La única transformación es la cuantización de pesos con `coremltools.optimize.coreml.linear_quantize_weights` en modo `linear_symmetric`, int8 y por canal, aplicada a todos los pesos con al menos 2048 elementos.

La entrada es un tensor float16 RGB en el rango [0, 1] con la forma fija del paquete; la salida es profundidad inversa. Para obtener profundidad métrica se necesita la longitud focal, igual que en la demo de Apple. El autor verifica que, a 854x480 con ventana 4, el mismo exportador reproduce bit a bit los paquetes oficiales de Apple, lo que respalda la fidelidad del proceso de exportación.

## Capacidades

- Estimación de profundidad métrica a partir de una única imagen RGB.
- Salida de profundidad inversa en formato float; conversión a profundidad métrica con la focal.
- Dos resoluciones de entrada fijas: 480x640 (vertical) y 352x1216 (panorámica).
- Ejecución en Core ML con unidades de cómputo CPU y GPU (`CPU_AND_GPU`) o solo CPU (`CPU_ONLY`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No soporta modo de razonamiento ni visión general: solo profundidad.

## Casos de uso

- Reconstrucción 3D en dispositivos Apple: el paquete Core ML se integra en apps macOS/iOS que necesitan mapas de profundidad por fotograma, con la ventaja de un tamaño de archivo reducido a la mitad.
- Realidad aumentada: inserción de objetos virtuales con oclusión correcta usando la profundidad estimada de la escena capturada por la cámara.
- Segmentación y matting asistidos por profundidad: separar primer plano y fondo en fotografías o vídeo aprovechando el mapa de profundidad inversa.
- Navegación de robots o drones en investigación: percepción de obstáculos a partir de una sola cámara RGB, en entornos de laboratorio con licencia no comercial.
- Reproyección y novela vista en pipelines de investigación de visión: generar nubes de puntos o vistas sintéticas a partir de una imagen y su profundidad.
- Evaluación comparativa de rutas de despliegue: usar el modelo como referencia para medir la degradación de cuantizaciones int8 en Core ML frente a FP32.
- Procesamiento por lotes en Mac: análisis de imágenes de test (iBims-1, KITTI) con latencia de ~291 ms por fotograma en un Mac mini M4 Pro.

## Benchmarks y rendimiento

Fidelidad frente al modelo PyTorch de Apple en FP32, conjuntos de test completos, en `CPU_AND_GPU`:

| Conjunto de test | Imágenes | Diferencia media vs FP32 | Cota superior 95 % | Dispersión de despliegue | Veredicto |
|---|---|---|---|---|---|
| iBims-1 (interior) | 100 | 0,361 % | 0,412 % | 0,437 % | dentro de la dispersión |
| KITTI Eigen (exterior) | 200 | 0,501 % | 0,532 % | 0,493 % | no distinguible de la dispersión |

Precisión frente a verdad de referencia (`CPU_AND_GPU`):

| Conjunto | Modelo | delta1 | AbsRel |
|---|---|---|---|
| iBims-1 | PyTorch de Apple, FP32 | 0,9437 | 0,0913 |
| iBims-1 | este modelo | 0,9472 | 0,0903 |
| KITTI | PyTorch de Apple, FP32 | 0,9642 | 0,0748 |
| KITTI | este modelo | 0,9650 | 0,0736 |

Velocidad (un fotograma 640x480, Mac mini M4 Pro, 24 GB, `CPU_AND_GPU`): mediana de 291 ms frente a 239 ms del paquete FP16 sin comprimir. La memoria pico del proceso no baja (1,28 GiB frente a 0,84 GiB). El beneficio de int8 es el tamaño de archivo, no la velocidad.

Advertencia del autor: en `CPU_AND_NE` (y por tanto en `ALL`) Core ML calcula mal este archivo; en las primeras 10 imágenes de iBims-1 la salida se desvía un 60 % de FP32 en el Neural Engine, frente al 0,43 % en CPU y el 0,33 % en GPU. Incidencia reportada como coremltools#2932.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU discreta; el paquete pesa 320 MiB y la memoria pico medida del proceso es de 1,28 GiB en `CPU_AND_GPU`.
- GPU recomendadas: GPU integrada de Apple (probado en Mac mini M4 Pro, 24 GB). No hay datos para A100, H100 ni RTX 4090, ya que el formato es Core ML.
- Cabe en cualquier Mac con Apple Silicon; no se han publicado pruebas en GPU de consumo NVIDIA.
- Despliegue: Core ML mediante coremltools, con `compute_units=ct.ComputeUnit.CPU_AND_GPU` o `CPU_ONLY`. No usar `CPU_AND_NE` ni `ALL`.
- Latencia: mediana de 291 ms por fotograma 640x480 en Mac mini M4 Pro. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Depth Pro 2 L Core ML int8) | Core ML | 320 MiB | int8 lineal | Apple Research, solo investigación | Dos resoluciones fijas |
| Depth Pro 2 L FP16 Core ML (Apple) | Core ML | 638 MiB sin comprimir | FP16 | Apple Research | Referencia oficial, más rápido (239 ms) |
| Depth Pro 2 L PyTorch FP32 (Apple) | PyTorch | no disponible | FP32 | Apple Research | Referencia de fidelidad |

No se dispone de datos comparativos con otros estimadores de profundidad (por ejemplo, MiDaS o Depth Anything) en la información proporcionada.

## Limitaciones y advertencias

- Licencia solo para investigación científica no comercial; el uso comercial está prohibido por la Apple Machine Learning Research Model License.
- Publicación no oficial: no está revisada ni respaldada por Apple.
- El Neural Engine produce resultados incorrectos (hasta un 60 % de desviación en las primeras imágenes de iBims-1); usar exclusivamente `CPU_AND_GPU` o `CPU_ONLY`.
- Entrada de tamaño fijo: no admite resoluciones arbitrarias sin reexportar.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas.
- La cuantización int8 añade una desviación media de hasta el 0,5 % frente a FP32; aceptable para muchas aplicaciones, pero a considerar en tareas de precisión submilimétrica.
- No se han publicado sesgos específicos ni tasas de alucinación (no aplica al no ser generativo).
- Los conjuntos de evaluación (iBims-1, KITTI Eigen) no se incluyen en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shubhambaid/shallowend-dp2-l-coreml-lin8
- Estudio Shallow End: https://shallowend.alethic-labs.com
- Código y resultados por imagen: https://github.com/shubhambaid/shallow-end
- Incidencia en coremltools: https://github.com/apple/coremltools/issues/2932
- Exportador de Apple (ml-depth-pro-2): https://github.com/apple-aiml-research/ml-depth-pro-2
- Modelo base: https://huggingface.co/apple/DepthPro2-L
