# obraia/depthpro2-s-onnx-webgpu

## Resumen

Depth Pro 2 S — ONNX para WebGPU (BothEyes) es una conversión del modelo de estimación de profundidad Depth Pro 2 S de Apple Machine Learning Research, publicada por el usuario independiente obraia. El repositorio no contiene un modelo nuevo: son derivados en formato ONNX del modelo original, adaptados para ejecutarse en el navegador mediante ONNX Runtime Web con el backend WebGPU, dentro de un proyecto de estudio llamado BothEyes orientado a convertir vídeo 2D en estéreo 3D.

La aportación técnica principal es la exportación del paso causal de streaming del modelo original a un grafo ONNX con estado explícito: las cachés de la ventana temporal (claves, valores, prefijos y el indicador de posiciones rellenas) pasan a ser entradas y salidas del grafo en lugar de buffers internos. Esto permite inferencia cuadro a cuadro con memoria temporal entre fotogramas, algo necesario para estimación de profundidad sobre vídeo.

El repositorio incluye nueve grafos fijos (tres niveles de resolución por tres proporciones de aspecto), en precisión fp16 y con una variante fp32 para el nivel medio con ventana temporal de 4. La licencia es la Apple Machine Learning Research Model License Agreement, que restringe el uso a investigación no comercial. El proyecto no está afiliado ni respaldado por Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención temporal causal y estado explícito de streaming (derivado de Depth Pro 2 S de Apple); grafo ONNX con `MultiHeadAttention` fundida |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de 1 o 4 fotogramas según variante) |
| Tipos de cuantizacion | fp16 (mayoría de grafos) y fp32 (nivel medio, ventana 4) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement); uso restringido a investigación no comercial |
| Formato de pesos | ONNX (opset 18) con pesos externos en `.onnx.data` y metadatos en `.json` |
| Resoluciones de entrada | 512×512, 384×672, 672×384 (bajo); 768×768, 576×1024, 1024×576 (medio); 1024×1024, 768×1344, 1344×768 (alto) |
| Entradas | `frame` (1, 3, H, W) RGB en [0, 1] más cachés de ventana temporal |
| Salidas | `inverse_depth` (1, H, W) = f_px / (W · z) más cachés actualizadas |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Pro 2 S de Apple, un estimador de profundidad monocular. Esta conversión no reentrena ni modifica los pesos: reproduce el paso causal de streaming del código de exportación oficial de Apple (`demo/export/stream.py`, clase `CausalStep`) como un grafo ONNX con estado explícito. Las cachés de la ventana temporal —claves, valores, prefijos y el flag `filled`— se exponen como entradas y salidas, de modo que el consumidor debe encadenar la salida de caché de un fotograma como entrada del siguiente, y reiniciarlas a cero al inicio de cada vídeo.

La conversión aplica además el ajuste de faixa float16 del propio Apple (`demo/export/fp16.py`): el flujo residual se divide por potencias de 2 (operación exacta en fp16) y los logits de atención se dividen en los bloques que lo requieren (el bloque 0, por 2048). Los bloques sin divisor de logits usan una `MultiHeadAttention` fundida con `attention_bias` para enmascarar las posiciones vacías de la ventana. La paridad con la implementación PyTorch de referencia (`CausalStep` en fp32, 6 fotogramas reales) es de un error relativo mediano del 0,03 % en fp32 y del 0,09 % en fp16 sobre la profundidad inversa.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni el proceso de alineación, ya que la model card de esta conversión no los detalla.

## Capacidades

- Estimación de profundidad monocular a partir de un fotograma RGB, con salida de profundidad inversa normalizada.
- Procesamiento de vídeo con coherencia temporal gracias a la ventana de atención causal de 4 fotogramas (o modo cuadro a cuadro con ventana 1).
- Soporte de tres niveles de resolución (bajo, medio, alto) y tres proporciones de aspecto (cuadrada, paisaje, retrato) mediante grafos fijos independientes.
- Ejecución en navegador con ONNX Runtime Web y WebGPU, sin servidor ni GPU dedicada en la nube.
- Estado de streaming explícito que permite pausar, reanudar o paralelizar secuencias reiniciando las cachés.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Conversión de vídeo 2D a estéreo 3D en el navegador: el caso de uso original del proyecto BothEyes; se estima la profundidad por fotograma y se desplaza la imagen para generar el par estereoscópico, aprovechando la coherencia temporal de la ventana de 4.
- Efectos de desenfoque de profundidad (bokeh) en postproducción web: la salida de profundidad inversa permite aplicar un desenfoque selectivo en tiempo real sobre vídeo capturado con la cámara del navegador.
- Reconstrucción 3D de escenas a partir de vídeo: la profundidad por fotograma, combinada con el movimiento de cámara, sirve para generar nubes de puntos o mallas en aplicaciones de fotogrametría ligera.
- Segmentación por profundidad en herramientas de edición: separar primer plano y fondo en un vídeo sin necesidad de un modelo de segmentación adicional, usando el mapa de profundidad como máscara.
- Realidad aumentada web: colocar objetos virtuales en una escena capturada por la cámara del dispositivo, usando la profundidad estimada para ocluir correctamente los objetos según su posición.
- Demostraciones educativas de estimación de profundidad en el navegador: el repositorio permite ejecutar un modelo de investigación de Apple sin instalación local, útil para docencia y prototipado rápido.
- Previsualización ligera en pipelines de VFX: estimar profundidad aproximada en el navegador antes de lanzar un procesado offline de mayor calidad con el modelo PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo de profundidad. La model card sí reporta latencias medidas en Chrome sobre un Apple M4 en fp16:

| Nivel | Ventana 1 (ms/fotograma) | Ventana 4 (ms/fotograma) |
|---|---|---|
| Bajo | 141 | 169 |
| Medio | 365 | 537 |
| Alto | 898 | 1528 |

También se reporta la paridad numérica con PyTorch: error relativo mediano del 0,03 % (fp32) y 0,09 % (fp16) sobre la profundidad inversa con 6 fotogramas reales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 1,1 GB, por lo que la memoria necesaria para cargar los pesos en el navegador ronda ese orden de magnitud, repartido entre los grafos que se carguen.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (Apple M-series, GPUs Intel Arc, AMD RDNA, NVIDIA RTX). Las latencias reportadas corresponden a un Apple M4.
- Cabe en GPU de consumo: sí, el diseño está pensado para ejecución en navegador con WebGPU, incluyendo equipos portátiles.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU; también puede ejecutarse con ONNX Runtime nativo u otros runtimes compatibles con ONNX.
- Latencia: entre 141 ms y 1528 ms por fotograma según resolución y ventana temporal (medido en Chrome sobre Apple M4, fp16). El throughput equivale a entre 0,65 y 7 fotogramas por segundo en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Depth Pro 2 S — ONNX WebGPU (este) | no disponible | 1 o 4 fotogramas | ONNX fp16/fp32 | apple-amlr (no comercial) | Sí, WebGPU |
| apple/DepthPro2 (original) | no disponible | no disponible | PyTorch | apple-amlr | No |
| Otros estimadores de profundidad monocular (p. ej. MiDaS, Depth Anything) | no disponible en esta ficha | no disponible | PyTorch, ONNX en algunos casos | varía (MIT, Apache, etc.) | Parcial, según exportación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License Agreement limita el uso a investigación no comercial; cualquier uso comercial requiere consultar los términos con Apple.
- El proyecto no está afiliado ni respaldado por Apple; es una conversión de un tercero.
- Resoluciones fijas: cada grafo admite una única resolución de entrada; no hay soporte para resoluciones arbitrarias sin reexportar.
- Ventana temporal máxima de 4 fotogramas: no apta para dependencias temporales largas.
- El estado de streaming debe gestionarse manualmente (reiniciar cachés al inicio de cada vídeo); un error en la cadena de cachés produce artefactos.
- Riesgo de alucinación de profundidad en regiones ambiguas o con superficies reflectantes, inherente a los estimadores monoculares.
- Sesgos del modelo original no documentados en esta conversión.
- Sin soporte de idiomas, texto ni tool calling; no es un modelo de lenguaje.
- Precisión fp16 con posibles diferencias menores frente al original en fp32 (0,09 % de error relativo mediano reportado).
- Sin descargas ni validación comunitaria en el momento de la consulta (0 descargas, 0 likes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/obraia/depthpro2-s-onnx-webgpu
- Modelo original: https://huggingface.co/apple/DepthPro2
- Código de Apple: https://github.com/apple-aiml-research/ml-depth-pro-2
- Artículo: https://arxiv.org/abs/2611.26603
- Licencia del modelo: https://huggingface.co/obraia/depthpro2-s-onnx-webgpu/blob/main/LICENSE_MODEL
