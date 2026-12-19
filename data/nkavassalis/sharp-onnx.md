# nkavassalis/sharp-onnx

## Resumen

SHARP (Sharp Monocular View Synthesis) es un modelo de Apple Machine Learning Research para síntesis de vistas monoculares: a partir de una única fotografía genera aproximadamente 1,18 millones de gaussianas 3D en un solo paso de inferencia. La conversión aquí descrita, publicada por el usuario nkavassalis, transforma el checkpoint original de PyTorch a formato ONNX (opset 18) con pesos y activaciones en float16, manteniendo las entradas y salidas en float32.

El interés de esta versión radica en que permite ejecutar el modelo fuera del ecosistema PyTorch mediante ONNX Runtime, con soporte para DirectML, CUDA, WebGPU y CPU, lo que facilita su integración en aplicaciones nativas de escritorio. Está empaquetado específicamente para Diorama, un proyecto de código abierto que convierte fotos o fotogramas de vídeo en escenas 3D navegables.

La arquitectura subyacente es un modelo de predicción de gaussianas 3D a partir de una imagen de entrada fija de 1536×1536 píxeles, con un factor de disparidad derivado de la distancia focal. El modelo no fue reentrenado ni ajustado: la conversión solo cambia el formato y la precisión numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de predicción de gaussianas 3D (3D Gaussian Splatting) a partir de imagen monocular; arquitectura interna no detallada en la model card |
| Parametros totales | No disponible (el archivo de pesos ocupa 1,31 GB en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija 1536×1536) |
| Tipos de cuantizacion | Float16 (pesos y activaciones), con entradas y salidas en float32 |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr), solo uso no comercial en investigación científica |
| Formato de pesos | ONNX (opset 18); archivos `sharp.onnx` (4,5 MB) y `sharp.onnx.data` (1,31 GB) |

## Arquitectura y entrenamiento

El modelo original SHARP de Apple realiza síntesis de vistas monoculares: dado un único fotograma, predice directamente un conjunto de 1.179.648 gaussianas 3D con sus parámetros de covarianza, color y opacidad. La entrada es una imagen RGB en espacio sRGB normalizada a 0..1, redimensionada bilinealmente a 1536×1536 con `align_corners=True`, junto con un `disparity_factor` (distancia focal en píxeles dividida por el ancho de la imagen), que se obtiene de los metadatos EXIF o se asume como equivalente a 30 mm.

La conversión a ONNX se realizó con `torch.onnx.export` a partir del checkpoint PyTorch `sharp_2572gikvuh.pt`. Posteriormente, los pesos y activaciones se convirtieron a float16 mediante el conversor de ONNX Runtime, dejando las entradas y salidas en float32. No hubo reentrenamiento ni ajuste fino. El grafo en float32 coincide con PyTorch con un error absoluto medio inferior a 5e-6 en las posiciones, y las renderizaciones en float16 son visualmente equivalentes a float32 (diferencia media de píxel de aproximadamente 3/255).

La salida se expresa en un espacio de cámara normalizado: las medias deben multiplicarse por W/(2f) y H/(2f) para obtener metros en el marco de cámara OpenCV (x derecha, y abajo, z hacia delante). La unproyección final a espacio métrico y el preprocesamiento de tamaño fijo quedan a cargo del llamador.

## Capacidades

- Síntesis de vistas 3D a partir de una sola imagen (monocular) en un único paso de inferencia.
- Generación de aproximadamente 1,18 millones de gaussianas 3D con posición, escala, orientación (cuaterniones), color y opacidad.
- Renderizado de escenas 3D navegables (inclinación y desplazamiento de cámara) a partir de fotografías o fotogramas de vídeo.
- Estimación de parámetros de cámara a partir de EXIF (distancia focal equivalente a 35 mm).
- Ejecución multiplataforma mediante ONNX Runtime: DirectML (Windows), CUDA (Windows/Linux), WebGPU/Metal (macOS) y CPU.
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Aplicaciones de escritorio de visualización 3D: integrar el modelo ONNX en una app nativa (como Diorama) para convertir una foto en una escena 3D interactiva que el usuario puede inclinar y mover, aprovechando la inferencia en 0,5-0,6 s en GPU consumer.
- Reconstrucción 3D a partir de vídeo: procesar fotograma a fotograma para generar escenas navegables, con la ventaja de que cada fotograma se resuelve en un solo paso y sin necesidad de múltiples vistas.
- Prototipado de investigación en síntesis de vistas: usar la versión ONNX para experimentar con pipelines de renderizado o integración en herramientas existentes sin depender de PyTorch.
- Demostraciones interactivas en navegador: la ejecución mediante WebGPU en macOS (aproximadamente 6,2 s por imagen en un M4 Pro) permite desplegar demos web sin backend GPU dedicado.
- Generación de activos 3D para previsualización: convertir fotos de producto o escenas en representaciones gaussianas para inspección rápida en herramientas de diseño.
- Investigación académica no comercial: evaluación y comparación de métodos de síntesis monocular de vistas bajo la licencia apple-amlr, que restringe el uso a investigación científica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la conversión y tiempos de inferencia:

| GPU | Execution provider | Tiempo por imagen |
|---|---|---|
| RTX 5070 Ti (Windows) | DirectML | ~0,5 s |
| RTX 5070 Ti (Windows) | CUDA 13 | ~0,6 s |
| DGX Spark, GB10 (Linux, ARM) | CUDA 13 | ~1,35 s |
| M4 Pro, 64 GB (macOS) | WebGPU (Metal) | ~6,2 s |
| M4 Pro, 64 GB (macOS) | CPU | ~24 s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB de memoria GPU durante la inferencia.
- GPU recomendadas: RTX 5070 Ti (0,5-0,6 s), DGX Spark GB10 (1,35 s); cualquier GPU con al menos 6 GB de VRAM y soporte CUDA 13 o DirectML.
- Cabe en GPU consumer: sí, con 6 GB de VRAM o más (por ejemplo, RTX 5070 Ti). No se especifican modelos inferiores.
- Opciones de despliegue: ONNX Runtime 1.31 con providers DirectML (Windows), CUDA 13 (requiere cuDNN 9), WebGPU/Metal (macOS) y CPU. El provider Core ML no completó la conversión tras 25 minutos en macOS 27 con ONNX Runtime 1.31.
- Latencia y throughput: 0,5-0,6 s por imagen en RTX 5070 Ti; 1,35 s en DGX Spark; 6,2 s en M4 Pro con WebGPU; 24 s en M4 Pro con CPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de síntesis de vistas monoculares en la información proporcionada. Como referencia, el modelo original de Apple (ml-sharp) está disponible en PyTorch en el repositorio apple-aiml-research/ml-sharp, pero no se han publicado métricas comparativas en esta ficha.

| Modelo | Formato | Licencia | Disponibilidad |
|---|---|---|---|
| SHARP (ONNX, float16) | ONNX | apple-amlr (solo investigación no comercial) | Hugging Face (nkavassalis/sharp-onnx) |
| SHARP original (PyTorch) | PyTorch | apple-amlr | GitHub apple-aiml-research/ml-sharp |

## Limitaciones y advertencias

- Licencia restrictiva: apple-amlr permite únicamente uso en investigación científica no comercial; prohíbe uso comercial, desarrollo de productos o integración en productos o servicios comerciales. Esta conversión es una obra derivada y hereda los mismos términos.
- No está respaldada ni avalada por Apple; la conversión es de un tercero (nkavassalis).
- Entrada fija: requiere redimensionar la imagen a 1536×1536 con alineación de esquinas; el preprocesamiento y la unproyección métrica corren a cargo del llamador.
- Dependencia de la distancia focal: si no hay EXIF, se asume un equivalente a 30 mm, lo que puede degradar la calidad geométrica en imágenes con focales muy distintas.
- Riesgo de artefactos en renderizado: la conversión a float16 introduce diferencias de píxel de aproximadamente 3/255 por desplazamientos subpíxel en texturas finas.
- Requiere cuDNN 9 además de las librerías CUDA 13 para el provider CUDA; el provider Core ML no completó la conversión en las pruebas del autor.
- No es un modelo de texto ni multilingüe; no dispone de capacidades de razonamiento, código o tool calling.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/nkavassalis/sharp-onnx
- Licencia: https://huggingface.co/nkavassalis/sharp-onnx/blob/main/LICENSE
- Repositorio original de Apple: https://github.com/apple-aiml-research/ml-sharp
- Proyecto Diorama: https://github.com/nkavassalis/diorama
