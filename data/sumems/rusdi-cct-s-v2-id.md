# sumems/rusdi-cct-s-v2-id

## Resumen

`rusdi-cct-s-v2-id` es un modelo compacto de reconocimiento óptico de caracteres (OCR) especializado en matrículas de vehículos de Indonesia, publicado por el usuario `sumems`. Se trata de un ajuste fino de `cct-s-v2-global`, la arquitectura Compact Convolutional Transformer (CCT) del proyecto `fast-plate-ocr`, entrenado con Keras 3 sobre backend de PyTorch y exportado a ONNX. El modelo resuelve la lectura de recortes de matrícula indonesia en un único paso de inferencia, sin detector de caracteres intermedio, emitiendo directamente la secuencia alfanumérica.

Con 977.468 parámetros y un grafo ONNX de 3,75 MB, está pensado para despliegue en CPU o en dispositivos con recursos limitados dentro de pipelines ALPR/ANPR. La salida es un tensor de logits `[1, 9, 37]` que se decodifica por `argmax` por posición, lo que evita dependencias de decodificadores CTC complejos.

Su relevancia actual radica en que mejora al modelo base `cct-s-v2-global` en +7,27 puntos de exact match en validación y +4,25 puntos en test sobre matrículas reales de Indonesia, manteniendo un tamaño muy reducido y licencia MIT, lo que facilita su integración comercial en sistemas de control de acceso, peajes o gestión de flotas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Compact Convolutional Transformer (CCT), slot-based OCR |
| Parámetros totales | 977.468 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; salida fija de 9 slots) |
| Tipos de cuantización | no disponible (exportación en FP32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32, logits crudos) y PyTorch state dict (`.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura CCT de `fast-plate-ocr`, un transformer convolucional compacto que procesa la imagen de la matrícula como una secuencia de parches y predice, para cada uno de los 9 slots de salida, una distribución sobre un vocabulario de 37 tokens (`0-9`, `A-Z` y el token de relleno `_` en el índice 36). Durante la exportación se eliminaron la capa softmax final y la cabeza de región de 66 clases, de modo que el grafo ONNX devuelve logits sin normalizar y permanece en 3,75 MB. La entrada es un tensor NCHW `[1, 3, 64, 128]` en `float32` con RGB escalado a `[0.0, 1.0]`, y se recomienda usar el recorte completo de la matrícula (`trim_bottom = 0.0`), que rinde +2,73 puntos frente al recorte inferior del 25 %.

El ajuste fino se realizó sobre 3.102 muestras de entrenamiento (2.637 reales, 85,01 %, y 465 sintéticas, 14,99 %), con 330 de validación y 330 de test, todas reales. El alfabeto de etiquetas se restringió estrictamente a `[A-Z0-9]`, eliminando puntuación y símbolos. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3060 de 12 GiB (pico de VRAM de 1.328,44 MB) con Keras 3.16.0 sobre backend PyTorch 2.14.1+cu126, durante 100 épocas con `batch_size = 128` y `lr = 2.5e-4`; el mejor checkpoint se obtuvo en la época 55. Se verificó la paridad Keras/PyTorch frente a ONNX sobre 330 muestras, con una diferencia máxima de logits de 0,01126 y una coincidencia de texto del 100 %.

## Capacidades

- Reconocimiento de matrículas indonesias a partir de recortes de imagen, con salida de hasta 9 caracteres alfanuméricos.
- Decodificación por `argmax` por slot, sin necesidad de CTC ni de detector de caracteres.
- Inferencia en CPU mediante ONNX Runtime, con latencia mediana de 25,17 ms.
- Salida en logits crudos, lo que permite aplicar umbrales de confianza o post-procesado personalizado.
- Validación de formato mediante expresiones regulares (tasa de validez del 98,79 % en el conjunto de test).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.

## Casos de uso

- Control de acceso en parkings y garajes: el modelo lee la matrícula del recorte capturado por la cámara y compara la cadena resultante con una lista blanca, con latencia de ~25 ms en CPU suficiente para un flujo en tiempo real.
- Peajes y vías de pago automático: integrado en un pipeline ALPR junto a un detector de matrícula, el modelo convierte el recorte en texto para conciliar con el registro de vehículos, aprovechando su tasa de validez regex del 98,79 %.
- Gestión de flotas y logística: lectura de matrículas en cámaras de entrada y salida de naves para registrar movimientos de vehículos, con despliegue en dispositivos de borde sin GPU.
- Auditoría de infracciones y multas: extracción automática de matrículas desde fotografías de cámaras de tráfico para generar expedientes, usando el modelo como etapa de OCR tras el recorte.
- Verificación en aplicaciones móviles de seguros o asistencia en carretera: el usuario fotografía la matrícula y el modelo, de 3,75 MB, puede ejecutarse en el propio dispositivo vía ONNX Runtime.
- Sistemas de vigilancia y seguridad perimetral: reconocimiento de matrículas de vehículos no autorizados en accesos restringidos, combinado con reglas de negocio sobre la cadena leída.
- Digitalización de registros históricos: procesamiento por lotes de imágenes de matrículas archivadas para poblar bases de datos, aprovechando la inferencia en CPU y el bajo consumo de memoria.

## Benchmarks y rendimiento

Resultados de ajuste fino frente al modelo base (conjuntos de validación y test de 330 muestras reales cada uno):

| Checkpoint | Val exact match | Val CER (Char Acc) | Test exact match | Test CER (Char Acc) |
|---|---:|---:|---:|---:|
| `cct-s-v2-global` (zero-shot) | 79,70 % | 4,94 % (95,07 %) | 80,30 % | 5,13 % (94,88 %) |
| `rusdi-cct-s-v2-id` (época 55) | 86,97 % | 2,77 % (97,23 %) | 84,55 % | 3,44 % (96,56 %) |
| Delta | +7,27 pts | -2,17 pts | +4,25 pts | -1,69 pts |

Comparativa de cinco modelos independientes (sin ensamblado ni fallback) sobre las mismas 330 matrículas reales de test:

| Rank | Modelo | Rol | Tamaño | CPU p50 | Exact (330) | CER post (Char Acc) | O/Q/D/0 (151) | Tight (293) | Full Frame (37) | Regex válido |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `rusdi-cct-s-v2-id` | Ajustado (recorte completo) | 3,75 MB | 25,17 ms | 84,55 % | 3,49 % (96,51 %) | 82,78 % | 84,64 % | 83,78 % | 98,79 % |
| 2 | `cct-s-v2-global` | Base (recorte completo) | 5,02 MB | 15,22 ms | 80,30 % | 5,29 % (94,71 %) | 77,48 % | 80,55 % | 78,38 % | 98,18 % |
| 3 | `PP-OCRv6_small_rec` | PaddleOCR CTC | 20,18 MB | 7,61 ms | 63,64 % | 13,12 % (86,88 %) | 60,93 % | 64,85 % | 54,05 % | 86,97 % |
| 4 | `PP-OCRv5_mobile_rec` | PaddleOCR CTC | 15,77 MB | 7,22 ms | 60,91 % | 17,43 % (82,57 %) | 54,97 % | 60,75 % | 62,16 % | 82,73 % |
| 5 | `carlravel/indonesian-plate-recognizer-yolo11` | Detector de caracteres | 10,14 MB | 45,30 ms | 59,39 % | 18,12 % (81,88 %) | 56,29 % | 58,70 % | 64,86 % | 75,76 % |

Paridad Keras/PyTorch frente a ONNX sobre 330 muestras: diferencia máxima de logits 0,01126, diferencia media 0,0001714, diferencia máxima de probabilidad 0,0018861 y coincidencia de texto del 100 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el entrenamiento registró un pico de 1.328,44 MB en una RTX 3060 de 12 GiB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 3060. Para inferencia no se requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch con el state dict `.pt`, y cualquier runtime compatible con ONNX (por ejemplo, TensorRT o OpenVINO) siempre que se respete el contrato de entrada `[1, 3, 64, 128]` y la decodificación por `argmax`.
- Latencia y throughput estimados: 25,17 ms de mediana en CPU con ONNX Runtime; el modelo base exportado desde TensorFlow rinde 15,22 ms, por lo que este ajuste es ~10 ms más lento debido a los patrones de transposición y atención introducidos por la exportación PyTorch→ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto / salida | Rendimiento (test exact) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rusdi-cct-s-v2-id` | 977.468 / 3,75 MB | 9 slots, 37 tokens | 84,55 % | MIT | Hugging Face (`sumems/rusdi-cct-s-v2-id`) |
| `cct-s-v2-global` (`fast-plate-ocr`) | no disponible / 5,02 MB | 9 slots, 37 tokens | 80,30 % | MIT | Hugging Face (`fast-plate-ocr`) |
| `PP-OCRv6_small_rec` | no disponible / 20,18 MB | CTC, vocabulario general | 63,64 % | no disponible | PaddleOCR |
| `PP-OCRv5_mobile_rec` | no disponible / 15,77 MB | CTC, vocabulario general | 60,91 % | no disponible | PaddleOCR |
| `carlravel/indonesian-plate-recognizer-yolo11` | no disponible / 10,14 MB | detector de caracteres | 59,39 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con matrículas indonesias y su alfabeto se limita a `[A-Z0-9]`; no reconoce símbolos, puntuación ni caracteres de otros países.
- Riesgo de alucinación: al ser un OCR de slots fijos, puede rellenar posiciones con caracteres plausibles cuando la imagen es ambigua; la tasa de exact match en test es del 84,55 %, por lo que conviene aplicar validación regex y umbrales de confianza.
- Limitaciones de contexto o idioma: solo indonesio; no es un modelo multilingüe ni de propósito general.
- Restricciones de licencia: MIT, lo que permite uso comercial; el autor remite a la tarjeta del dataset `sumems/rusdi-alpr-recognition-id` para citas y atribuciones del conjunto de entrenamiento.
- Caveats para producción: la latencia en CPU es ~10 ms superior a la del modelo base exportado desde TensorFlow; el recorte debe ser completo (`trim_bottom = 0.0`) para no perder los +2,73 puntos de rendimiento; el repo no publica variantes cuantizadas ni pesos en GGUF, por lo que el despliegue en `llama.cpp` u Ollama no está soportado directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumems/rusdi-cct-s-v2-id
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/sumems/rusdi-alpr-recognition-id
- Proyecto base `fast-plate-ocr`: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
