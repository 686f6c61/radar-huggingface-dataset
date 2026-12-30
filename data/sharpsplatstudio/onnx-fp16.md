# SharpSplatStudio/onnx-fp16

## Resumen

SharpSplatStudio/onnx-fp16 es un repositorio de pesos ONNX en precisión FP16 que empaqueta tres modelos de visión por computador preconvertidos para su uso en SharpSplatStudio, un entorno de ejecución ligero sin dependencias de PyTorch basado en ONNX Runtime con soporte para TensorRT RTX, DirectML y CPU. Lo publica el usuario SharpSplatStudio y no es un modelo entrenado desde cero: es una conversión derivada de tres modelos de código abierto existentes.

El paquete incluye SHARP de Apple (reconstrucción 3D mediante 3D Gaussian Splatting a partir de una sola imagen, ~1,25 GB), DA360 de Insta360 Research Team (estimación de profundidad en imágenes 360°, ~189 MB) y GeoCalib de ETH Zurich (calibración geométrica de cámara de una sola imagen, ~60 MB). Juntos cubren el pipeline típico de reconstrucción: calibración, profundidad y generación de splats gaussianos.

Su relevancia radica en que permite desplegar estos modelos en producción o en entornos con GPUs de consumo sin necesidad de un stack completo de PyTorch, algo útil para aplicaciones de captura 3D, visores de contenido inmersivo y herramientas de fotogrametría ligera. El repo ocupa 1,6 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales y transformers de visión (SHARP: red de predicción de Gaussian splats; DA360: backbone DINOv2 con convolución circular ERP; GeoCalib: red MSCAN + LightHamHead para campos de perspectiva) |
| Parametros totales | No disponible de forma desglosada; tamaños de peso aproximados: SHARP ~1,25 GB, DA360 ~189 MB, GeoCalib ~60 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con capas seleccionadas mantenidas en FP32 para preservar precisión: `gaussian_composer`, `init_model`, `shift_mlp`, `output_conv2`) |
| Idiomas soportados | No disponible (no son modelos de lenguaje) |
| Licencia | Compuesta: Apple ML Research Model License (SHARP, solo investigación no comercial), MIT (DA360) y Apache-2.0 / CC-BY-4.0 (GeoCalib) |
| Formato de pesos | ONNX FP16 (`.onnx`) acompañado de ficheros `.json` de configuración |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio: los tres modelos se exportan desde checkpoints de PyTorch FP32 ya publicados por sus autores originales (`sharp_2572gikvuh.pt`, `DA360_large.pth` y `geocalib-pinhole.tar`). La conversión a ONNX FP16 aplica modificaciones específicas en cada caso: en SHARP se retienen en FP32 las capas de composición y entrada/salida para no degradar la opacidad y la escala de los splats; en DA360 se reescribe la capa `ERPCircularConv2d` con `torch.cat` puro para compatibilidad con TensorRT y DirectML, se fija el `pos_embed` estático para resolución 518x1036 y se integra la normalización de ImageNet; en GeoCalib se exporta la red de campos de perspectiva con una base NMF determinista y ejes H/W dinámicos en múltiplos de 32.

La fidelidad numérica respecto al original en PyTorch FP32 se cuantifica en la propia model card: error relativo mediano del 0,039 % para DA360 y error de focal del 0,53 % para GeoCalib. En GeoCalib el solver LM de distancia focal se ejecuta fuera del grafo, en NumPy.

## Capacidades

- Reconstrucción 3D con 3D Gaussian Splatting a partir de una sola imagen (SHARP).
- Estimación de profundidad en imágenes panorámicas 360° en proyección ERP (DA360), con invarianza a escala.
- Calibración de cámara de una sola imagen: estimación de distancia focal y campos de perspectiva (GeoCalib).
- Inferencia sobre ONNX Runtime con backends TensorRT RTX, DirectML y CPU, sin PyTorch.
- Normalización de entrada incorporada en el grafo en el caso de DA360.
- Resolución de entrada dinámica en GeoCalib (múltiplos de 32 en altura y anchura).
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Captura 3D desde móvil o dron: una sola fotografía se convierte en una escena de splats gaussianos con SHARP, lo que habilita visores de producto o recorridos inmersivos sin escaneado dedicado.
- Fotogrametría acelerada en escritorio: GeoCalib estima la focal antes de alimentar el pipeline de reconstrucción, reduciendo errores de escala en proyectos con cámaras no calibradas.
- Contenido 360° para VR: DA360 predice profundidad en panoramas equirectangulares, útil para generar mallas o capas de paralaje en experiencias inmersivas.
- Herramientas de edición de imagen con profundidad: DA360 proporciona mapas de profundidad para desenfoque selectivo, reiluminación o composición en aplicaciones de escritorio con DirectML.
- Integración en pipelines de C++ o C#: al ser ONNX, los tres modelos se cargan con ONNX Runtime sin arrastrar PyTorch, lo que simplifica el empaquetado en aplicaciones de escritorio.
- Prototipado de investigación en reconstrucción monocular: SHARP sirve como referencia en experimentos de novel view synthesis sin necesidad de infraestructura de entrenamiento.
- Calibración automática en flujos de inspección industrial: GeoCalib permite derivar la focal de forma determinista en lotes de imágenes con resoluciones variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única información cuantitativa de rendimiento es la fidelidad de la conversión ONNX FP16 frente a PyTorch FP32:

| Modelo | Metrica | Valor |
|---|---|---|
| DA360 | Error relativo mediano vs PyTorch FP32 | 0,039 % |
| GeoCalib | Error de distancia focal vs PyTorch FP32 | 0,53 % |
| SHARP | Error de conversión | No disponible |

## Requisitos de hardware

- VRAM estimada: SHARP requiere aproximadamente 1,25 GB solo en pesos FP16, más activaciones; en la práctica se recomienda disponer de 3-4 GB de VRAM para inferencia a resolución habitual. DA360 (~189 MB) y GeoCalib (~60 MB) funcionan cómodamente en 1-2 GB.
- GPU recomendadas: cualquier GPU con soporte de TensorRT RTX (RTX serie 20 o superior) o DirectML; para SHARP conviene una RTX 3060 12 GB o superior por el tamaño de las activaciones.
- Cabe en GPU de consumo: sí, los tres modelos caben en GPUs de consumo (RTX 3060, 4060 Ti, 4070) y también pueden ejecutarse en CPU mediante ONNX Runtime, con mayor latencia.
- Opciones de despliegue: ONNX Runtime con TensorRT RTX, DirectML o CPU; no se mencionan vLLM, llama.cpp ni Ollama porque no son modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| SharpSplatStudio/onnx-fp16 (SHARP) | ~1,25 GB | Reconstrucción 3D monocular | Apple ML Research (no comercial) | ONNX FP16 en este repo |
| apple/ml-sharp (original) | Checkpoint PyTorch FP32 | Reconstrucción 3D monocular | Apple ML Research (no comercial) | GitHub, PyTorch |
| Insta360-Research-Team/DA360 | ~189 MB | Profundidad 360° | MIT | GitHub, PyTorch |
| cvg/GeoCalib | ~60 MB | Calibración de cámara | Apache-2.0 / CC-BY-4.0 | GitHub, PyTorch |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas alternativas entre sí.

## Limitaciones y advertencias

- SHARP está limitado a investigación científica no comercial y desarrollo académico según la Apple ML Research Model License. No se puede usar en productos comerciales sin autorización de Apple.
- La licencia del repositorio es una combinación de tres licencias distintas; cualquier uso debe respetar la más restrictiva (en el caso de SHARP, la de Apple).
- El repositorio es una conversión comunitaria independiente, no avalada ni promovida por Apple, Insta360 ni ETH Zurich.
- DA360 fija la resolución de entrada en 518x1036 para el `pos_embed` estático, lo que puede limitar la inferencia con otras proporciones sin reexportar el modelo.
- GeoCalib en ONNX no incluye el solver de focal; es necesario implementarlo aparte (el autor lo hace en NumPy) para obtener la calibración final.
- Los errores numéricos de la conversión FP16 (0,039 % en DA360, 0,53 % en focal en GeoCalib) deben tenerse en cuenta en aplicaciones sensibles a precisión métrica.
- No hay información sobre sesgos, idiomas ni evaluación cualitativa de la calidad de reconstrucción en el paquete ONNX frente a los originales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria de la conversión.
- No se especifican requisitos de versión de ONNX Runtime, TensorRT ni DirectML, lo que puede complicar la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SharpSplatStudio/onnx-fp16
- Licencia SHARP: https://huggingface.co/pablogglz/SharpSplatStudio-models/blob/main/LICENSE_SHARP
- Modelo original SHARP (Apple): https://github.com/apple/ml-sharp
- Modelo original DA360 (Insta360 Research Team): https://github.com/Insta360-Research-Team/DA360
- Modelo original GeoCalib (ETH Zurich): https://github.com/cvg/GeoCalib
