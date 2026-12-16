# Yesianrohn/OpenOCRv2-TensorRT

## Resumen

OpenOCRv2-TensorRT es la versión de despliegue y cuantizada con NVIDIA TensorRT de OpenOCRv2, un sistema OCR desarrollado por el usuario Yesianrohn. El paquete incluye dos reconocedores (CTC y AR, autorregresivo) en cuatro perfiles de precisión (FP32, FP16, INT8 e INT4), además de un wheel de Python, kernels CUDA y motores precompilados para Linux sobre RTX 3090. No requiere el checkpoint original en tiempo de inferencia.

El modelo resuelve el pipeline completo de OCR: detección de texto, reconocimiento, ordenación de lectura por layout y deduplicación. Su relevancia radica en la eficiencia: la variante CTC INT8 ocupa 51,57 MiB y procesa una página en 28,43 ms de media tras el calentamiento, con una puntuación de 88,80 de Micro F1 en CC-OCR y 74,06 en OCR de página completa, lo que lo hace apto para despliegues de alto rendimiento en GPU de consumo.

La arquitectura subyacente es un detector de texto con entrada de 1600×1600 y un reconocedor de altura fija 32 con anchos dinámicos de 64 a 640 píxeles. El modelo base es Yesianrohn/OpenOCRv2, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de texto + reconocedor CTC o AR (autorregresivo), compilados con TensorRT |
| Parametros totales | No disponible (INT4 cuantiza aproximadamente 13,63 millones de pesos del encoder de reconocimiento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de detección 1600×1600, recortes de altura 32 y anchos 64-640 |
| Tipos de cuantizacion | FP32, FP16, INT8 (Q/DQ por canal de salida y por tensor en activaciones), INT4 (grupos de 64 elementos, dos pesos por byte) |
| Idiomas soportados | No disponible (la evaluación incluye tareas en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT precompilados, wheel de Python, kernels CUDA; sin checkpoint original en inferencia |

## Arquitectura y entrenamiento

OpenOCRv2-TensorRT es un derivado cuantizado de Yesianrohn/OpenOCRv2. El pipeline consta de un detector de texto compartido con entrada de 1600×1600 y dos reconocedores alternativos: CTC (clasificación temporal conexionista) y AR (autorregresivo). El reconocedor opera sobre recortes de altura 32 y anchos dinámicos de 64, 128, 256, 384, 512 o 640 píxeles, con un único motor de ancho dinámico.

La cuantización se aplica de forma diferenciada: FP32 usa el detector y la red de reconocimiento en FP32 (el decodificador AR también); FP16 aplica estrategias TensorRT en FP16 permitidas, manteniendo normalización, estados y algunos operadores en FP32 en el caso AR; INT8 emplea detector FP16, 40 proyecciones constantes del encoder de reconocimiento con Q/DQ explícito INT8 (pesos por canal de salida, activaciones por tensor) y matrices del decodificador AR almacenadas por filas en INT8 y desempaquetadas al cargar; INT4 usa detector FP16 y cuantización de pesos en grupos de 64 elementos que cubre aproximadamente 13,63 millones de pesos, con activaciones en coma flotante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El paquete incluye optimizaciones de despliegue como CUDA Graphs para el encoder (hasta 48 grafos en caché) y decodificación por bloques en AR.

## Capacidades

- Detección de texto en imágenes de página completa con entrada de 1600×1600.
- Reconocimiento de texto en dos modos: CTC (más rápido) y AR (autorregresivo, mayor precisión en tareas complejas).
- Ordenación de lectura por layout (`reading_order="layout"` por defecto).
- Deduplicación de regiones detectadas (`deduplicate=True` por defecto).
- Procesamiento por lotes de páginas (`ocr_batch`) y lotes internos de recortes.
- Entrada flexible: rutas de imagen, bytes de archivo, imágenes PIL y arrays RGB uint8; soporte de lectura con OpenCV mediante `color="bgr"`.
- Umbral de descarte configurable (`drop_score` de 0,60 en CTC y 0,55 en AR).
- Ejecución offline con `local_files_only=True` y verificación SHA-256 de componentes.
- Interfaz de línea de comandos para procesar imágenes o directorios y emitir JSONL.

## Casos de uso

- Digitalización masiva de archivos: el modelo procesa páginas completas con detección, reconocimiento y ordenación de lectura en un solo pipeline; con CTC INT8 a 28,43 ms por página, un servidor con RTX 3090 puede digitalizar decenas de miles de páginas al día.
- Extracción de datos en documentos financieros: la variante AR INT8 (89,57 de Micro F1 en CC-OCR) ofrece mayor precisión en tablas y campos estructurados, adecuada para facturas y extractos donde el orden de lectura importa.
- Servicio de OCR en tiempo real: el modo de larga duración con `encoder_graphs=48` y precalentamiento reduce la latencia de primera inferencia, permitiendo atender peticiones concurrentes con un solo proceso.
- Procesamiento por lotes en entornos sin red: `download_model` permite precargar los motores y ejecutar en máquinas aisladas con `local_files_only=True`, útil en entornos sanitarios o gubernamentales.
- Integración en pipelines de automatización documental: la salida estructurada (`regions` con texto, puntuación y coordenadas `quad`) se integra directamente en sistemas de gestión documental o RPA.
- Digitalización de documentos en chino e inglés: el modelo está evaluado en tareas CC-OCR y OCRBench-v2 en ambos idiomas, lo que lo hace apto para archivos bilingües.
- Despliegue en GPU de consumo: con 45,07 MiB en CTC INT4, cabe en tarjetas de gama media y permite OCR local en estaciones de trabajo sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados medidos en una RTX 3090 con batch 1, tras calentamiento, sobre un subconjunto de 240 páginas (20 por tarea: 4 de localización de texto, 6 de CC-OCR y 2 de OCR de página completa en chino e inglés). Las métricas son porcentuales, mayores es mejor; la latencia en ms/página, menor es mejor.

| kind | precision | MiB | Media (ms) | P95 (ms) | Localización Hmean | CC-OCR Micro F1 | OCR página completa |
|---|---|---:|---:|---:|---:|---:|---:|
| CTC | FP32 | 136,18 | 79,04 | 216,15 | 66,47 | 88,69 | 74,03 |
| CTC | FP16 | 67,42 | 29,17 | 61,28 | 66,94 | 88,72 | 73,96 |
| CTC | INT8 | 51,57 | 28,43 | 58,98 | 67,52 | 88,80 | 74,06 |
| CTC | INT4 | 45,07 | 29,17 | 61,58 | 67,56 | 88,46 | 73,72 |
| AR | FP32 | 191,42 | 148,06 | 469,84 | 66,82 | 89,44 | 73,91 |
| AR | FP16 | 109,40 | 73,66 | 194,01 | 66,80 | 89,53 | 73,99 |
| AR | INT8 | 63,89 | 72,10 | 184,91 | 67,21 | 89,57 | 74,01 |
| AR | INT4 | 47,87 | 74,32 | 219,36 | 66,21 | 89,39 | 73,73 |

En una revisión adicional de 156 páginas, CTC INT8 obtuvo 0,83 puntos más en localización Hmean que el CTC original de Hugging Face, pero 0,32 puntos menos en Micro F1 de CC-OCR y 0,94 puntos menos en OCR de página completa (1,84 puntos menos en chino). El detalle por tarea está en `benchmark.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: no se indica de forma explícita; los motores ocupan entre 45,07 y 191,42 MiB de archivo, a lo que se suman las cachés de CUDA Graphs (48 grafos de encoder) y los tensores de trabajo. En la práctica, el uso de VRAM es bajo para una GPU moderna.
- GPU recomendadas: RTX 3090 (24 GB) es la plataforma validada y para la que están compilados los motores. Otras GPU NVIDIA no están soportadas por el paquete precompilado.
- GPU de consumo: sí, cabe en RTX 3090 y previsiblemente en tarjetas con menos VRAM, aunque solo la RTX 3090 está verificada.
- Opciones de despliegue: wheel de Python `openocrv2_tensorrt`, CLI `python -m openocrv2_tensorrt`, TensorRT 10.8.0.43 con CUDA 11.8 y PyTorch 2.6.0+cu118. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,43 ms/página (P95 58,98 ms) en CTC INT8 y 72,10 ms/página (P95 184,91 ms) en AR INT8 sobre RTX 3090; el procesamiento por lotes entre páginas aumenta el throughput a costa de la latencia individual.
- Entorno validado: Linux x86-64, Python 3.10, TensorRT 10.8.0.43; Windows y otras versiones de TensorRT no están soportadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. La comparación interna entre las ocho variantes del propio modelo se detalla en la sección de benchmarks. Como referencia de categoría, los modelos OCR desplegables comparables serían PaddleOCR, Tesseract o EasyOCR, pero no se han proporcionado métricas de estos en la información disponible.

## Limitaciones y advertencias

- Motores compilados exclusivamente para RTX 3090 con TensorRT 10.8.0.43; otras GPU, Windows u otras versiones de TensorRT no están soportadas en el paquete precompilado.
- Los resultados de benchmarks provienen de un subconjunto de 240 páginas y no sustituyen a las clasificaciones completas.
- En documentos densos en chino, CTC INT8 puede rendir hasta 1,84 puntos por debajo del modelo original; se recomienda validar en un conjunto propio.
- La versión cuantizada puede producir texto, orden de lectura, coordenadas o puntuaciones distintos a los del modelo original.
- Los archivos de plan de TensorRT deben cargarse solo de fuentes confiables.
- Cada forma de recorte no vista previamente provoca una captura de grafo CUDA, lo que incrementa la latencia inicial y el uso de VRAM.
- Una instancia debe reutilizarse de forma serial en el mismo hilo y flujo CUDA.
- No se dispone de información sobre sesgos, idiomas soportados más allá de chino e inglés, ni sobre el proceso de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT
- Modelo base: https://huggingface.co/Yesianrohn/OpenOCRv2
- Resultados de benchmarks: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/blob/main/benchmark.json
- Variantes CTC FP32: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ctc/fp32
- Variantes CTC FP16: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ctc/fp16
- Variantes CTC INT8: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ctc/int8
- Variantes CTC INT4: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ctc/int4
- Variantes AR FP32: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ar/fp32
- Variantes AR FP16: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ar/fp16
- Variantes AR INT8: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ar/int8
- Variantes AR INT4: https://huggingface.co/Yesianrohn/OpenOCRv2-TensorRT/tree/main/ar/int4
