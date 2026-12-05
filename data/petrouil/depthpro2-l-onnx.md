# Petrouil/DepthPro2-L-ONNX

## Resumen

Depth Pro 2 L ONNX es la exportación a formato ONNX del modelo de estimación de profundidad monocular métrica DepthPro2-L desarrollado por Apple, con 334 millones de parámetros. El modelo original toma una imagen RGB junto con su longitud focal en píxeles y devuelve un mapa de profundidad en metros, sin necesidad de calibración estéreo ni de datos LiDAR. Esta conversión, publicada por el usuario independiente Petrouil, permite ejecutar el modelo fuera del ecosistema PyTorch mediante ONNX Runtime, tanto en CPU como en GPU.

La aportación principal de esta ficha es la cuantización: el repositorio ofrece cinco precisiones de pesos (fp32, fp16, bf16, int8 group-32 y un grafo mixto de 4 bits GPTQ con capas sensibles en 8 bits), reduciendo el tamaño en disco desde 1339 MB hasta 360 MB. Además, los grafos admiten formas dinámicas de altura y anchura (múltiplos de 32), de modo que un único archivo sirve para resoluciones de 480x640, 736x1280 y 1088x1920 sin reexportar.

El paquete incluye grafos complementarios: un modelo de clip de 4 fotogramas para profundidad temporalmente consistente en vídeo y un estimador de longitud focal para imágenes sin datos EXIF. Todos los grafos superan una puerta de paridad numérica contra el modelo PyTorch original. La licencia es Apple AML R, restringida a investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de estimación de profundidad monocular (DepthPro2-L), exportado a ONNX |
| Parámetros totales | 334 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada dinámica en altura y anchura (múltiplos de 32) |
| Tipos de cuantización | fp32, fp16, bf16, int8 group-32, 4-bit GPTQ mixto con capas sensibles en 8 bits |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo investigación no comercial |
| Formato de pesos | ONNX (grafos individuales por precisión) |

## Arquitectura y entrenamiento

El modelo base es DepthPro2-L de Apple, un estimador de profundidad monocular métrica de 334 M de parámetros. La arquitectura procesa la imagen RGB junto con la longitud focal horizontal en píxeles (`f_px`) y produce dos salidas: profundidad inversa normalizada por focal (`inverse_depth`, con valor 0 en el infinito) y profundidad en metros (`depth_meters`, calculada como `f_px / (W · inverse_depth)`, con valor infinito en el cielo). La normalización ImageNet está integrada dentro del grafo, por lo que la entrada debe ser RGB en el rango [0, 1] sin normalizar.

Esta exportación no reentrena el modelo: los códigos de cuantización proceden directamente del cuantizador de PyTorch, no de una segunda recuantización. El proceso de conversión incluye formas dinámicas para altura y anchura, lo que permite variar la resolución de entrada sin reexportar el grafo. La validación de paridad se realizó sobre 300 imágenes de NYUv2, 150 fotogramas LiDAR de KITTI y 96 fotogramas de TUM RGB-D, con una metodología documentada en BENCHMARKS.md del repositorio.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una única imagen RGB y su longitud focal.
- Salida dual: profundidad inversa normalizada por focal y profundidad en metros.
- Resolución de entrada dinámica: un mismo grafo procesa 480x640, 736x1280 y 1088x1920 (altura y anchura múltiplos de 32).
- Modo clip de 4 fotogramas para profundidad temporalmente consistente en secuencias de vídeo.
- Estimación de longitud focal para imágenes sin metadatos EXIF (grafo `model_focal`).
- Ejecución en CPU y GPU mediante ONNX Runtime (proveedores CPU y CUDA).
- Cinco niveles de precisión para ajustar el equilibrio entre tamaño y exactitud.

## Casos de uso

- **Reconstrucción 3D y modelado de escenas:** el modelo proporciona profundidad métrica directamente utilizable para generar nubes de puntos o mallas a partir de fotografías, sin calibración estéreo. Es adecuado porque la salida en metros elimina la ambigüedad de escala típica de los modelos de profundidad relativos.
- **Realidad aumentada y virtual:** inserción de objetos virtuales con oclusión correcta requiere profundidad por píxel; el grafo int8 de 420 MB puede desplegarse en dispositivos con recursos limitados manteniendo un error del 0,19 % frente a fp32.
- **Vídeo con profundidad temporalmente consistente:** el grafo `model_clip4_int8.onnx` procesa ventanas de 4 fotogramas y reduce el parpadeo entre fotogramas (0,99–1,02x respecto a fp32 en TUM RGB-D), lo que lo hace apto para postproducción o efectos visuales.
- **Robótica y navegación:** la profundidad métrica con formas dinámicas permite adaptar la resolución al presupuesto computacional del robot; el grafo int8 reduce el coste de inferencia manteniendo la exactitud en exteriores (variación de +0,0006 en AbsRel sobre KITTI).
- **Procesamiento por lotes en servidores sin GPU:** al ser ONNX, el modelo se ejecuta en CPU con ONNX Runtime; el grafo fp16 de 674 MB ofrece una exactitud prácticamente idéntica a fp32 (AbsRel_inv de 0,0001) para pipelines de procesamiento masivo de imágenes.
- **Análisis de imágenes sin EXIF:** el grafo `model_focal_fp16.onnx` (49 MB) estima la longitud focal necesaria para la profundidad métrica cuando la imagen carece de metadatos, integrándose como paso previo en el mismo pipeline.
- **Investigación en visión por computador:** la disponibilidad de cinco precisiones con paridad verificada permite estudiar el impacto de la cuantización en tareas de profundidad sin depender de PyTorch.

## Benchmarks y rendimiento

Desviación respecto al modelo PyTorch fp32 sobre 300 imágenes de validación NYUv2 a 480x640, con longitud focal fijada en `f_px = 484.20`. La métrica principal es el error relativo absoluto ponderado sobre profundidad inversa.

| Archivo | Precisión | Disco | AbsRel_inv | delta1 | Edge F1 |
|---|---|---:|---:|---:|---:|
| `onnx/model.onnx` | FP32 | 1339 MB | 0 | 1,0000 | 1,0000 |
| `onnx/model_fp16.onnx` | FP16 pesos, cómputo FP32 | 674 MB | 0,0001 | 1,0000 | 0,9997 |
| `onnx/model_bf16.onnx` | BF16 pesos, cómputo FP32 | 674 MB | 0,0014 | 1,0000 | 0,9942 |
| `onnx/model_int8.onnx` | INT8 group-32 | 420 MB | 0,0019 | 0,9998 | 0,9966 |
| `onnx/model_w4mixed.onnx` | GPTQ 4-bit, capas sensibles 8-bit | 360 MB | 0,0108 | 0,9963 | 0,9905 |
| `onnx/model_clip4_int8.onnx` | INT8 group-32, ventana de 4 fotogramas | 420 MB | 0,0013* | — | — |

\* Respecto al mismo modelo en modo clip fp32; el modo clip cambia la salida un 2–5 % respecto a fotogramas independientes, por lo que las referencias no son intercambiables.

Validación adicional: en 150 imágenes de completado de profundidad KITTI (352x1216, LiDAR real), int8 varía el AbsRel absoluto frente a la verdad terreno en +0,0006 y la receta de 4 bits en −0,0005 respecto a fp32 (0,0714). En 96 fotogramas de TUM RGB-D, los pesos cuantizados modifican el parpadeo entre fotogramas en 0,99–1,02x respecto a fp32. La paridad agrupada con el grafo fuente es de 0,0001 (fp16), 0,0014 (bf16), 0,0027 (int8) y 0,0103 (4-bit) sobre 12 imágenes NYU.

## Requisitos de hardware

- **VRAM estimada:** el grafo int8 de 420 MB requiere aproximadamente 1–2 GB de VRAM para inferencia a resoluciones moderadas; el fp32 de 1339 MB requiere del orden de 3–4 GB. Las cifras exactas dependen de la resolución de entrada y del proveedor de ejecución.
- **GPU recomendadas:** cualquier GPU con soporte CUDA para ONNX Runtime; para producción a alta resolución se recomiendan A100, H100 o RTX 4090. El grafo int8 cabe holgadamente en GPUs de consumo como RTX 3060 o superiores.
- **Consumer GPU:** sí, el grafo int8 (420 MB) y el mixto de 4 bits (360 MB) caben en cualquier GPU de consumo con 4 GB o más de VRAM.
- **Opciones de despliegue:** ONNX Runtime (CPU y CUDA), con los proveedores `CPUExecutionProvider` y `CUDAExecutionProvider`. No se mencionan integraciones con vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DepthPro2-L ONNX (este) | 334 M | Dinámica (múltiplos de 32) | apple-amlr (no comercial) | Hugging Face, ONNX | Cinco precisiones, grafos de vídeo y focal |
| DepthPro2-L (original) | 334 M | Dinámica | apple-amlr (no comercial) | Hugging Face, PyTorch | Referencia fp32; requiere PyTorch |
| Otros modelos de profundidad monocular | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- **Licencia restrictiva:** los pesos son una obra derivada bajo la Apple Machine Learning Research Model License, limitada a investigación y uso académico no comercial. No se permite uso comercial sin licencia adicional de Apple.
- **No es un modelo lingüístico:** no procesa texto ni idiomas; la fila de idiomas no aplica y se indica como no disponible.
- **Dependencia de la longitud focal:** la precisión métrica depende de un `f_px` correcto; si se estima mal (por ejemplo, con el grafo focal en imágenes sin EXIF), la profundidad en metros se desvía proporcionalmente.
- **Resolución restringida:** altura y anchura deben ser múltiplos de 32; el pipeline debe redimensionar y ajustar `f_px` en consecuencia.
- **Modo clip no intercambiable:** las salidas del modo clip de 4 fotogramas difieren un 2–5 % de los fotogramas independientes, por lo que no deben compararse directamente.
- **Riesgo de alucinación en profundidad:** en regiones sin textura, superficies reflectantes o el cielo, el modelo puede producir estimaciones erróneas; la salida `depth_meters` es infinita en el cielo por diseño.
- **Exportación independiente:** este port no está respaldado por Apple; la paridad se verificó contra el modelo PyTorch, pero no hay garantía de soporte oficial.
- **Sesgos del dataset:** el modelo se entrena con datos de escenas principalmente urbanas e interiores (NYUv2, KITTI); su comportamiento en dominios muy distintos no está documentado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Petrouil/DepthPro2-L-ONNX
- Modelo base: https://huggingface.co/apple/DepthPro2-L
- Documentación de benchmarks: BENCHMARKS.md (en el repositorio)
- Script de ejemplo: example.py (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Paper de referencia: arXiv:2611.26603
