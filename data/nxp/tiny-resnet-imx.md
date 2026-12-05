# nxp/tiny-resnet-imx

## Resumen

Tiny ResNet es un modelo de clasificación de imágenes de muy pequeño tamano (78.666 parámetros, ~25 MOPS) que forma parte de la suite de benchmarks MLPerf Tiny de MLCommons. Está entrenado sobre imágenes de 32x32 píxeles del dataset CIFAR-10 y devuelve una probabilidad para cada una de sus 10 clases. El modelo está disenado para despliegue en microcontroladores y microprocesadores con recursos muy limitados, y se distribuye como un modelo TFLite pre-cuantizado a int8.

Este repositorio, publicado por NXP, contiene esa versión int8 TFLite compilada específicamente para los procesadores NXP i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952, aprovechando sus aceleradores NPU (Vivante VX, Ethos-U65 y eIQ Neutron según la plataforma). Incluye además el script `recipe.sh` para regenerar los artefactos y un ejemplo de inferencia `example.py`.

Su relevancia radica en que es un ejemplo canónico de despliegue TinyML cuantizado sobre hardware de borde de NXP: sirve como referencia para validar pipelines de compilación NPU (Vela, eIQ Neutron SDK) y como punto de partida para tareas de clasificación de imágenes de baja resolución en dispositivos empotrados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet convolucional compacta (residual CNN) |
| Parametros totales | 78.666 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | int8 (entrada int8, salida int8); sin recalibración local |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT), int8 pre-cuantizado y compilado para NPU |
| Entrada | Tensor (1, 32, 32, 3) int8 |
| Salida | Vector (1, 10) int8 cuantizado (descuantizar con scale/zero point) |
| Computo | ~25 MOPS |
| Tamano del fichero (int8) | 98.496 bytes |
| Framework origen | TensorFlow / Keras |
| Hardware objetivo | i.MX 8M Plus (VX), i.MX 93 (Ethos-U65), i.MX 95 / i.MX 952 (eIQ Neutron) |
| Runtime | eIQ LiteRT (TensorFlow Lite) con delegado NPU correspondiente |
| Dataset | CIFAR-10 (10 clases, imágenes 32x32 RGB) |

## Arquitectura y entrenamiento

El modelo es una red residual convolucional compacta de tipo ResNet, con aproximadamente 78.666 parámetros y un coste computacional de unos 25 MOPS. Trabaja sobre imágenes RGB de 32x32 píxeles y produce una distribución de probabilidad sobre las 10 clases de CIFAR-10. La arquitectura original proviene del benchmark de clasificación de imágenes de MLPerf Tiny, mantenido por MLCommons.

El entrenamiento se realizó sobre el dataset CIFAR-10. La versión publicada en este repositorio es la conversión int8 TFLite proporcionada directamente por MLCommons, sin recuantización ni calibración local por parte de NXP. La modificación aportada por NXP consiste en la compilación para las NPU de destino: para i.MX 93 se usa Vela (Ethos-U) con los tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`; para i.MX 95 e i.MX 952 se usa el eIQ Neutron SDK en versiones 3.1.3, 3.2.1 y 3.2.3. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes RGB de 32x32 píxeles en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia cuantizada int8 con entrada y salida int8, optimizada para NPU.
- Ejecución en hardware de borde de muy bajas prestaciones (MCU/MPU) con delegados NPU específicos.
- Despliegue mediante runtime LiteRT (TensorFlow Lite) con delegado VX, Ethos-U o Neutron según plataforma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador visual puro.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión general más allá de la clasificación de 32x32.

## Casos de uso

- Clasificación de imágenes de baja resolución en dispositivos empotrados: el modelo procesa entradas 32x32 directamente en la NPU del i.MX 93/95/952, permitiendo clasificación local sin conexión a la nube.
- Validación de pipelines de compilación NPU: sirve como referencia para verificar que Vela (Ethos-U65) o el eIQ Neutron SDK generan artefactos correctos antes de desplegar modelos mayores.
- Pruebas de integración de LiteRT en BSP de NXP: al incluir `release_manifest.json` con las versiones de BSP y SDK, se usa para comprobar la compatibilidad entre runtime y delegado.
- Demostraciones de TinyML y formación: su tamano (98 KB) y coste (25 MOPS) lo hacen idóneo para tutoriales de cuantización int8 y despliegue en MCU.
- Prototipado de visión en productos de bajo coste: clasificación rápida de objetos en cámaras de baja resolución integradas en sensores industriales o domóticos.
- Benchmarking de latencia y consumo en NPU: permite medir el rendimiento de los aceleradores VX, Ethos-U65 y Neutron con una carga conocida y reproducible.
- Sustitución de clasificadores heurísticos en sistemas empotrados: aporta una red residual entrenada frente a umbrales manuales en tareas de 10 clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en MPU/MCU con memoria integrada. El fichero int8 ocupa 98.496 bytes.
- GPU recomendadas: no aplica; el despliegue es sobre NPU integrada:
  - i.MX 8M Plus: NPU Vivante VX (delegado VX de LiteRT).
  - i.MX 93: NPU Ethos-U65 (compilación con Vela).
  - i.MX 95 e i.MX 952: NPU eIQ Neutron (eIQ Neutron SDK 3.1.3, 3.2.1, 3.2.3).
- Compatibilidad con GPU de consumo: no aplica; no está pensado para GPU de escritorio.
- Opciones de despliegue: runtime eIQ LiteRT (TensorFlow Lite) con el delegado NPU correspondiente; también puede ejecutarse en CPU con LiteRT si el delegado no está disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny ResNet (este) | 78.666 | 32x32x3 | int8 | Apache-2.0 | Hugging Face (nxp/tiny-resnet-imx) |
| MLPerf Tiny ResNet original | ~78.666 | 32x32x3 | int8 TFLite | Apache-2.0 | GitHub MLCommons |
| Otros clasificadores CIFAR-10 pequenos (p. ej. MobileNetV1 adaptado) | variable (cientos de miles a millones) | 32x32x3 | float/int8 | variable | no disponible en esta ficha |

La comparación con alternativas de la misma categoría (clasificadores TinyML para CIFAR-10) no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica 10 clases de CIFAR-10; no generaliza a otras categorías ni a dominios visuales distintos.
- Entrada fija de 32x32 píxeles: no admite imágenes de mayor resolución sin redimensionado previo, con la consiguiente pérdida de detalle.
- Modelo cuantizado int8: la precisión puede degradarse frente a la versión en coma flotante; no se documentan métricas de exactitud en la información disponible.
- Riesgo de clasificación errónea ante imágenes fuera de distribución o con condiciones de iluminación distintas a las de CIFAR-10.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Los artefactos compilados están atados a versiones concretas de BSP y SDK (Vela, eIQ Neutron); usar versiones distintas puede requerir recompilación.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución a MLCommons y NXP.
- No se documentan sesgos específicos; al ser un clasificador de imágenes de un dataset académico, puede heredar los sesgos de CIFAR-10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/tiny-resnet-imx
- Modelo original MLPerf Tiny ResNet (clasificación de imágenes): https://github.com/mlcommons/tiny/tree/master/benchmark/training/image_classification
- Licencia MLPerf Tiny: https://github.com/mlcommons/tiny/blob/master/LICENSE.md
- MLPerf Tiny benchmark suite: https://mlcommons.org/en/
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html
- Vela (Ethos-U) de NXP: https://github.com/nxp-imx/ethos-u-vela
- Artículo de referencia (arXiv 2106.07597): https://arxiv.org/abs/2106.07597
