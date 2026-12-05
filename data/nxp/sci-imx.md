# nxp/sci-imx

## Resumen

SCI (Self-Calibrated Illumination) es un modelo de mejora de imágenes en condiciones de baja iluminación desarrollado originalmente por el grupo vis-opt-group (Long Ma, Tengyu Ma, Risheng Liu, Xin Fan, Zhongxuan Luo) y empaquetado por NXP para su despliegue en sus procesadores de la familia i.MX. El modelo recibe una imagen RGB con poca luz y estima un mapa de iluminación con el que recupera una versión más brillante y clara de la escena con pérdida mínima de detalle. Su rasgo más distintivo es su tamaño extremo: la variante `medium` aquí publicada tiene solo 5,87K parámetros y un fichero int8 de aproximadamente 5 KB.

Este repositorio no contiene los pesos originales en PyTorch, sino artefactos ya compilados y cuantizados para ejecutarse en la NPU de los SoC i.MX 8M Plus (LiteRT genérico), i.MX 93 (Ethos-U65 vía Vela), i.MX 95 e i.MX 952 (eIQ Neutron NPU). La entrada por defecto es Full HD (1920x1080) en int8 normalizado a [0, 1], y la salida son dos tensores float32 con el mapa de iluminación y un tensor auxiliar. Es relevante para desarrolladores de sistemas embebidos que necesitan visión nocturna o mejora de imagen en tiempo real sin GPU dedicada ni conexión a la nube.

La licencia es MIT, lo que facilita la integración comercial, y el modelo se distribuye con scripts de reproducción de la conversión y un ejemplo de inferencia. No es un modelo de lenguaje ni un modelo generativo multimodal: es una red convolucional de propósito muy específico orientada a la eficiencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimación de iluminación auto-calibrada (SCI), exportada a TensorFlow/LiteRT; no se detalla la topología interna en la model card |
| Parametros totales | 5,87K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen (1, 1080, 1920, 3) por defecto, con forma dinámica en el modelo original |
| Tipos de cuantizacion | INT8 post-training (pesos y activaciones), entrada int8, salida float32 |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TFLite / LiteRT (`.tflite`), incluidos artefactos precompilados con Vela y eIQ Neutron SDK |
| FLOPS | 752M |
| Tamano del fichero (int8) | ~5 KB |
| Framework de origen | PyTorch (`medium.pt`) exportado a ONNX opset 14 y convertido con onnx2tf |
| Hardware objetivo | i.MX 8M Plus, i.MX 93, i.MX 95, i.MX 952 |

## Arquitectura y entrenamiento

La model card describe SCI como un método de mejora de baja iluminación "ultra-ligero" que estima un mapa de iluminación y recupera la imagen mejorada mediante la operación `input / illumination`. No se detalla en la información disponible la topología exacta de la red (número de capas, tipos de bloque, mecanismos de atención) ni el esquema de auto-calibración más allá del nombre. El modelo original tiene forma de entrada dinámica; este repositorio fija 1920x1080 como resolución por defecto y reporta 752M FLOPS con 5,87K parámetros.

El proceso de adaptación llevado a cabo por NXP comprende tres etapas: exportación de los pesos preentrenados `medium.pt` a ONNX (opset 14) y conversión a TensorFlow con onnx2tf; cuantización entera post-entrenamiento de pesos y activaciones con entrada int8 y salida float32, calibrada con un subconjunto comercialmente utilizable de ImageNetV2 (unas 100 imágenes redimensionadas a 1920x1080 y normalizadas a [0, 1]); y compilación específica por plataforma, con Vela para el Ethos-U65 del i.MX 93 (BSP `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`) y con eIQ Neutron SDK versiones 3.1.3, 3.2.1 y 3.2.3 para i.MX 95 e i.MX 952. No se indica en la información disponible si hubo entrenamiento adicional, RLHF ni ajuste fino sobre el modelo original.

## Capacidades

- Mejora de imágenes con baja iluminación: produce una versión más brillante y clara a partir de una entrada RGB oscura.
- Estimación de mapa de iluminación: la salida principal es un mapa que, dividiendo la entrada por él, reconstruye la imagen mejorada.
- Resolución Full HD por defecto (1920x1080) con soporte de forma dinámica en el modelo original.
- Ejecución en NPU de borde: artefactos precompilados para Ethos-U65 (i.MX 93) y eIQ Neutron (i.MX 95, i.MX 952), además de un TFLite genérico para i.MX 8M Plus.
- Inferencia cuantizada int8 con salida float32, apta para pipelines de visión embebida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No realiza denoising explícito ni otras tareas de restauración de imagen más allá de lo que se deriva implícitamente de la mejora.

## Casos de uso

- Cámaras de vigilancia nocturna en dispositivos i.MX: el modelo se ejecuta en la NPU del SoC y mejora el fotograma antes de codificarlo o enviarlo, reduciendo el ancho de banda necesario y evitando el procesamiento en la nube.
- Visión artificial en robótica e industria: en entornos con iluminación variable, la mejora previa alimenta a un detector o segmentador posterior, mejorando la tasa de acierto sin añadir una GPU.
- Automoción y sistemas de asistencia a la conducción de bajo coste: el i.MX 95 con NPU Neutron puede preprocesar imágenes de cámara en condiciones de poca luz antes de tareas de percepción.
- Videollamada y captura en dispositivos de consumo: integración en firmware de cámaras IP o webcams basadas en i.MX 8M Plus para mejorar la imagen en interiores oscuros con un coste computacional mínimo (752M FLOPS).
- Drones y cámaras de acción: el tamaño de 5 KB y la ejecución en NPU permiten incluirlo en firmware con restricciones severas de memoria y energía.
- Preprocesado en pipelines de visión por computador: como etapa previa a modelos de detección o clasificación desplegados en el mismo SoC, normalizando la iluminación de la entrada.
- Prototipado en host x86: el modelo de referencia en `assets/quantized_tflite_model/` y `example.py` permiten validar la calidad de la mejora antes de desplegar en el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de eficiencia (752M FLOPS, 5,87K parámetros, ~5 KB en int8) y no incluye comparaciones cuantitativas de calidad (PSNR, SSIM, LPIPS) frente a otros métodos de mejora de baja iluminación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para NPU y memoria compartida del SoC. El fichero int8 ocupa ~5 KB, por lo que la huella de pesos es despreciable.
- GPU recomendadas: no requiere GPU dedicada. En host x86 puede ejecutarse en CPU con LiteRT para pruebas con `example.py`.
- ¿Cabe en GPU de consumo? Sí, con enorme holgura, aunque su destino natural es la NPU del SoC i.MX.
- Opciones de despliegue: LiteRT (TFLite) con los artefactos precompilados; Vela para i.MX 93; eIQ Neutron SDK para i.MX 95 e i.MX 952; el TFLite genérico para i.MX 8M Plus.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependen del SoC, la versión de BSP y el SDK, y del pipeline de captura.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de mejora de baja iluminación (por ejemplo, variantes de RetinexNet, Zero-DCE o SCI en otras resoluciones), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Alcance de tarea limitado: solo realiza mejora de baja iluminación; no hace denoising explícito ni otras restauraciones de imagen.
- Sesgo de calibración y entrenamiento: la cuantización se calibró con un subconjunto de ImageNetV2 (~100 imágenes a 1920x1080), lo que puede introducir sesgos en dominios visuales alejados de esa distribución; la model card menciona este apartado pero el texto disponible está truncado.
- Riesgo de artefactos por cuantización int8: la pérdida de precisión puede manifestarse en zonas de gradiente suave o colores saturados.
- Resolución fija por defecto: aunque el modelo original admite forma dinámica, este repositorio fija 1920x1080; otras resoluciones requieren recompilación o redimensionado.
- Dependencia de versiones de BSP y SDK: los artefactos precompilados están atados a versiones concretas (`lf-6.18.20_2.0.0`, `lf-6.18.37_2.1.0`, Neutron SDK 3.1.3/3.2.1/3.2.3); usar otra combinación puede requerir recompilar.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo original en el repositorio de vis-opt-group.
- Sin datos de calidad publicados: no hay PSNR/SSIM en la información disponible, por lo que la idoneidad para producción debe validarse empíricamente con el dataset propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nxp/sci-imx
- Modelo original SCI (vis-opt-group): https://github.com/vis-opt-group/SCI
- Licencia del modelo original: https://github.com/vis-opt-group/SCI/blob/main/CVPR/LICENSE
- Herramienta onnx2tf: https://github.com/PINTO0309/onnx2tf
- Artefacto i.MX 8M Plus: https://huggingface.co/nxp/sci-imx/blob/main/assets/imx8mplus/sci.tflite
- Artefacto i.MX 93 (BSP lf-6.18.20_2.0.0): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx93/lf-6.18.20_2.0.0/sci_vela.tflite
- Artefacto i.MX 93 (BSP lf-6.18.37_2.1.0): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx93/lf-6.18.37_2.1.0/sci_vela.tflite
- Artefacto i.MX 95 (Neutron SDK 3.1.3): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx95/3.1.3/sci_converted.tflite
- Artefacto i.MX 95 (Neutron SDK 3.2.1): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx95/3.2.1/sci_converted.tflite
- Artefacto i.MX 95 (Neutron SDK 3.2.3): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx95/3.2.3/sci_converted.tflite
- Artefacto i.MX 952 (Neutron SDK 3.1.3): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx952/3.1.3/sci_converted.tflite
- Artefacto i.MX 952 (Neutron SDK 3.2.1): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx952/3.2.1/sci_converted.tflite
- Artefacto i.MX 952 (Neutron SDK 3.2.3): https://huggingface.co/nxp/sci-imx/blob/main/assets/imx952/3.2.3/sci_converted.tflite
