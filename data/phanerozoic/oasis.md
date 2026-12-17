# phanerozoic/oasis

## Resumen

Oasis es un modelo multimodal de visión y texto desarrollado por Phanerozoic, derivado mediante fine-tuning del modelo Mirage de Cactus Compute. Convierte una fotografía en un registro JSON estructurado que contiene la descripción de la escena, los objetos detectados con cajas delimitadoras y máscaras de instancia, el texto legible (OCR), las relaciones entre objetos y una breve traza de razonamiento. También es capaz de rellenar formularios a partir de una imagen, extrayendo opciones, conteos, texto y coordenadas.

Su relevancia radica en la extrema compresión: el modelo completo en siete idiomas ocupa 14,1 MB en disco (frente a los 21,6 MB de Mirage), con un conjunto de trabajo de decodificación de 10,4 MiB que cabe íntegramente en la caché L3 de una CPU. El motor de inferencia es un único archivo C++17 que se compila con GCC, Clang o MSVC y se ejecuta en CPU, sin necesidad de GPU. Incorpora cuantización agresiva (1, 2 y 3 bits) mediante entrenamiento con conciencia de cuantización, y garantiza salida JSON válida en todos los casos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Mirage; motor C++17 con atención cruzada, atención propia por grupos y bandas HConvGLU) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1-bit, 2-bit, 3-bit (tablas de engrama a 1-bit, embeddings a 3-bit, bandas HConvGLU a 6-bit, matrices de enrutamiento a 4-bit) |
| Idiomas soportados | en, de, fr, es, it, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | `oasis.oasis` (motor, 14,1 MB), `oasis.safetensors` (float32 para entrenamiento) |

## Arquitectura y entrenamiento

Oasis parte de Cactus-Compute/mirage y se reentrena de extremo a extremo con entrenamiento con conciencia de cuantización. El encoder dispone de 84 bandas HConvGLU cuantizadas a enteros de 6 bits por canal (2,1 MB frente a 4,3 MB a 12 bits) mediante destilación de características sobre COCO train2017. El cuello y la cabeza de detección de objetos se refinan sobre COCO train2017 con regresión de cajas GIoU y calibración de picos, preservando propuestas de vocabulario abierto. Las ramas de prototipos de máscara y coeficientes combinan destilación de fronteras del profesor con supervisión soft-Dice sobre polígonos.

El decodificador comprime ambas tablas de engrama a códigos de signo y escala Walsh-Hadamard de 1 bit y la tabla de embeddings de tokens a 3 bits (14,10 MB totales en disco), entrenado con destilación KL de vocabulario completo sobre descripciones en siete idiomas y formularios calibrados sobre cajas detectadas por el estudiante. El lector de texto de 2 bits se entrena con TextOCR, ICDAR2013 train, IIIT5K train y líneas sintéticas ajustadas en los siete idiomas, activando las 306 clases del conjunto de caracteres. El motor mantiene el bucle de decodificación por token dentro de una caché L3 de 12 MiB (10,38 MiB de conjunto de trabajo activo, 144 MiB de RSS pico), con cachés KV en float de 16 bits sobre AVX2/F16C y Arm de 64 bits, y kernels AVX2 de 4 celdas para las bandas HConvGLU.

## Capacidades

- Descripción de escenas en JSON estructurado con objetos, cajas y máscaras.
- Detección de objetos con cajas delimitadoras en escala 0–1000 por eje.
- Segmentación de instancias con formatos de máscara: `largest`, `polygons`, `merged` y `bitmap`.
- OCR multilingüe en siete idiomas (en, de, fr, es, it, nl, pl) con soporte de caracteres acentuados.
- Extracción de formularios: relleno de campos con tipos enum, integer, texto y referencias a cajas.
- Traza de razonamiento opcional (`reasoning`).
- Control de descripción mediante palabras clave (`keywords`).
- Salida JSON siempre válida (0 registros inválidos de 300 fotos COCO, frente a 58 en Mirage).
- Ejecución en CPU sin GPU, con motor C++17 compilable en GCC, Clang y MSVC.
- Soporte de peticiones solo de texto que omiten el decodificador.

## Casos de uso

- Digitalización de formularios en oficina: el modelo rellena campos con tipos enum, enteros y referencias a cajas directamente desde una foto, devolviendo JSON válido que se puede insertar en un sistema de gestión documental sin postprocesado.
- Lectura de matrículas y señalética en movilidad: el OCR multilingüe con caracteres acentuados y la detección de objetos permiten extraer texto de señales y vehículos en dispositivos sin GPU, con latencias de 39 ms por lectura de texto en x86.
- Inventario automático en comercio: la detección de objetos con máscaras de instancia y el conteo estructurado permiten generar registros de estanterías o almacenes en formato JSON consumible por un ERP.
- Accesibilidad para personas con discapacidad visual: la descripción de escena con relaciones entre objetos y traza de razonamiento se puede integrar en aplicaciones móviles que narran el entorno, ejecutándose en CPU de teléfono o portátil.
- Moderación y análisis de imágenes en edge: al ocupar 14,1 MB y ejecutarse en CPU con 144 MiB de RSS pico, es viable desplegarlo en dispositivos con recursos limitados para clasificar y describir contenido sin enviar imágenes a la nube.
- Extracción de datos de documentos escaneados: el lector de texto de 2 bits entrenado con TextOCR, ICDAR2013 e IIIT5K permite procesar lotes de documentos en servidores sin GPU, con CER de 0,124 en ICDAR2013.
- Automatización de auditorías de obra o campo: la combinación de detección, segmentación y formularios permite que un operario fotografíe una instalación y obtenga un registro estructurado con conteos y ubicaciones de elementos.

## Benchmarks y rendimiento

Datos comparativos publicados en la model card (medianas sobre 24 fotos en x86; objetos evaluados sobre 100 imágenes de COCO val2017 a IoU 0,5):

| Metrica | Mirage | Oasis |
|---|---:|---:|
| Tamano del archivo de pesos | 21,6 MB | 14,1 MB |
| Describir una foto, x86 | 912 ms | 204 ms |
| Leer texto en una foto, x86 | 848 ms | 39 ms |
| Rellenar formulario de cuatro campos, x86 | 650 ms | 85 ms |
| Registros no JSON validos (de 300 fotos COCO) | 58 | 0 |
| Registros vacios a conf 0,5 (de 300 fotos COCO) | 2 | 0 |
| Palabras ICDAR2013 leidas (CER) | 80,9% (0,145) | 81,9% (0,124) |
| Palabras IIIT5K leidas (CER) | 77,6% (0,520) | 79,1% (0,504) |
| Palabras con acentos en recorte ajustado (CER) | 35,4% (0,425) | 57,8% (0,250) |
| Letras acentuadas recuperadas | 0,7% | 28,9% |
| Objetos COCO encontrados, F1 (P / R) | 0,273 (0,249 / 0,302) | 0,342 (0,382 / 0,309) |
| IoU de mascara bitmap COCO | 0,670 | 0,685 |
| IoU de contorno relleno COCO | 0,673 | 0,681 |

## Requisitos de hardware

- VRAM: no requiere GPU; el motor es CPU-only. El conjunto de trabajo de decodificación es de 10,38 MiB y el RSS pico de 144 MiB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU x86 con AVX2/F16C y Arm de 64 bits.
- Cabe en cualquier CPU moderna con caché L3 de al menos 12 MiB; usa todos los procesadores menos uno en máquinas de cuatro o menos núcleos.
- Opciones de despliegue: motor C++17 propio incluido en el repositorio (`python oasis.py build` compila con GCC, Clang o MSVC; variable `CXX` para elegir compilador); `OASIS_EXACT=1` selecciona el fallback en float32 puro; `OMP_NUM_THREADS` controla el número de hilos.
- Latencia estimada (x86): 204 ms para describir una foto, 39 ms para leer texto, 85 ms para rellenar un formulario de cuatro campos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oasis | No disponible (14,1 MB en disco) | No disponible | F1 COCO 0,342; CER ICDAR2013 0,124; 0 JSON invalidos de 300 | Apache 2.0 | Hugging Face |
| Mirage (Cactus-Compute) | No disponible (21,6 MB en disco) | No disponible | F1 COCO 0,273; CER ICDAR2013 0,145; 58 JSON invalidos de 300 | No disponible | Hugging Face |
| Otros modelos de visión y OCR en CPU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está orientado a ejecución en CPU con cuantización extrema; el rendimiento en tareas de razonamiento general no está documentado y no debe asumirse equiparable a modelos de visión de mayor tamaño.
- El F1 de detección de objetos en COCO es de 0,342, moderado; no es adecuado para aplicaciones que requieran detección de alta precisión.
- El CER en palabras con acentos es de 0,250, todavía lejos de un OCR dedicado; el soporte de caracteres acentuados es parcial (28,9% de letras acentuadas recuperadas).
- Solo soporta siete idiomas (en, de, fr, es, it, nl, pl); las etiquetas de idioma no soportadas devuelven error.
- La longitud de contexto y el número de parámetros no están publicados, lo que dificulta planificar despliegues con requisitos de contexto largo.
- El modelo base Mirage y el motor propietario de Cactus Compute pueden imponer restricciones adicionales no detalladas en la model card.
- Riesgo de alucinación en descripciones y trazas de razonamiento no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mirage antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/phanerozoic/oasis
- Modelo base: https://huggingface.co/Cactus-Compute/mirage
- Dataset TextOCR: https://huggingface.co/datasets/MiXaiLL76/TextOCR_OCR
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
