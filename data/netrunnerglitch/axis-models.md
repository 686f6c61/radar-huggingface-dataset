# NeTRuNNeRGLiTCH/axis-models

## Resumen
Axis Studio TensorRT‑RTX Production Models es un paquete de motores de inferencia precompilados para la aplicación Axis Studio, orientado a tareas de visión por ordenador sobre manga y manhwa: detección de viñetas, generación de máscaras de texto a nivel de píxel, OCR unificado CJK e inglés con metadatos de estilo y clasificación de bocadillos en 20 clases, eliminación de marcas de agua en dos pasadas e inpainting sensible al fondo.

Lo publica el usuario NeTRuNNeRGLiTCH en Hugging Face con el identificador `NeTRuNNeRGLiTCH/axis-models`. No se trata de un modelo único con pesos entrenables, sino de un conjunto de diez motores `.trt` compilados con NVIDIA TensorRT‑RTX 1.8.2.18 para Windows AMD64 y restringidos a lote estricto `B = 1`.

La relevancia actual radica en el despliegue: los motores vienen separados por arquitectura de GPU (Turing SM 7.5, Ampere SM 8.6, Ada SM 8.9 y Blackwell SM 12.0), lo que permite ejecutar el pipeline completo en GPUs RTX de consumo sin recompilación y con perfiles dinámicos definidos en el manifiesto. El repositorio ocupa 1.8 GB y no registra descargas ni valoraciones en el momento de la ficha.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (motores TensorRT‑RTX compilados; arquitectura de red subyacente no documentada) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (modelos de visión; ventana en píxeles no disponible) |
| Tipos de cuantización | No disponible (precisión de cada motor no indicada; los perfiles dinámicos figuran en `manifest.json`) |
| Idiomas soportados | CJK e inglés (OCR unificado CJK+EN) |
| Licencia | No disponible |
| Formato de pesos | Motores TensorRT `.trt` (10 por carpeta de arquitectura) + `ocr_vocab_16384.json` + `manifest.json` |
| Biblioteca | tensorrt-rtx |
| Versión de runtime | TensorRT‑RTX 1.8.2.18, `WINDOWS_AMD64` |
| Plataforma | Windows AMD64, GPU NVIDIA RTX |
| Tamaño de lote | Estricto `B = 1` |
| Tamaño del repositorio | 1.8 GB |
| Hashes | SHA‑256 incluidos en `manifest.json` |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura de las redes subyacentes, el número de parámetros, los datos de entrenamiento, el número de tokens o imágenes procesadas, ni si hubo fases de ajuste supervisado o preferencial. La model card describe únicamente el empaquetado de despliegue: diez motores `.trt` por carpeta de arquitectura, cada una autocontenida y con selección automática en función de la compute capability de la GPU.

Las innovaciones documentadas son de ingeniería de inferencia, no de modelado: compilación AOT con TensorRT‑RTX, restricción de lote `B = 1` (escenario de escritorio con una sola imagen por paso), perfiles dinámicos exactos por arquitectura, vocabulario OCR de 16 384 entradas compartido y verificación de integridad mediante SHA‑256. El pipeline funcional indicado en las etiquetas y la descripción cubre detección de manga/manhwa, enmascarado de texto a nivel de píxel, OCR CJK+EN con estilado y clasificación de 20 clases de bocadillo, eliminación de marca de agua en dos pasadas e inpainting condicionado por el fondo.

## Capacidades
- Detección de regiones y viñetas en manga y manhwa.
- Generación de máscaras de texto a nivel de píxel.
- OCR unificado de chino, japonés y coreano (CJK) más inglés.
- Extracción de metadatos de estilado junto al texto reconocido.
- Clasificación de bocadillos en 20 clases.
- Eliminación de marcas de agua en dos pasadas.
- Inpainting sensible al fondo para rellenar las zonas eliminadas o enmascaradas.
- Selección automática de motores según la compute capability de la GPU (SM 7.5, 8.6, 8.9 y 12.0).
- Soporte exclusivo de lote 1 y de plataforma Windows AMD64.
- No se documenta tool calling, uso como agente, modo de razonamiento ni multimodalidad de audio o vídeo.

## Casos de uso
- Traducción de manga: el OCR CJK+EN extrae el texto de cada bocadillo y los metadatos de estilo, lo que permite posteriormente maquetar la traducción respetando tipografía y jerarquía en lugar de sustituir el texto a ciegas.
- Limpieza de scans: la máscara de texto a nivel de píxel y el inpainting dependiente del fondo eliminan los caracteres originales antes de reinsertar la traducción, reduciendo artefactos en tramas y degradados.
- Digitalización de archivos de editoriales: los motores `.trt` pueden integrarse en una herramienta C++ de escritorio en Windows (las especificaciones de integración están en `docs/`) para procesar cada página de forma determinista con `B = 1`.
- Reclasificación de páginas en catálogos: el clasificador de 20 clases de bocadillo facilita el filtrado y la anotación automática de narrado, diálogo, pensamiento o efectos, útil para indexación y control de calidad.
- Restauración de archivos con marcas de agua: la eliminación en dos pasadas permite recuperar páginas de material promocional o de previsualizaciones antes de su publicación en plataformas de lectura.
- Procesado por lotes en estaciones con GPU de consumo: al haber carpeta para SM 7.5, 8.6, 8.9 y 12.0, un mismo flujo funciona en RTX 20, 30, 40 y 50 series sin recompilar, lo que simplifica dar soporte a equipos heterogéneos.
- Análisis de estilo sin reentrenamiento: los metadatos de estilado y la segmentación por píxeles permiten estudios comparativos de tipografía y composición entre series o editoriales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- GPU: NVIDIA con compute capability 7.5, 8.6, 8.9 o 12.0. La model card enumera RTX 20 series (2060–2080 Ti) y Quadro RTX 4000–8000 para SM 7.5; RTX 30 series (3050–3090 Ti) y RTX A2000–A6000 para SM 8.6; RTX 40 series (4050–4090) y RTX 2000–6000 Ada para SM 8.9; RTX 50 series (5060–5090) y RTX PRO Blackwell para SM 12.0.
- VRAM estimada: no disponible. No se detallan huellas de memoria por motor ni el total simultáneo de los diez motores.
- Sistema operativo y plataforma obligatorios: Windows AMD64 (`WINDOWS_AMD64`), con TensorRT‑RTX 1.8.2.18.
- Lote: `B = 1` estricto; no se admiten lotes mayores ni procesado concurrente de varias imágenes por paso.
- Despliegue: motores `.trt` cargados por la biblioteca `tensorrt-rtx`; la model card remite a `docs/` para las especificaciones de integración en C++. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.
- Cabe en GPU de consumo: sí, en RTX 20, 30, 40 y 50 series según la carpeta de arquitectura adecuada, siempre que haya VRAM suficiente para los diez motores, extremo no cuantificado en la documentación.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos de referencia con los que comparar pipelines de OCR e inpainting para manga, ni datos de parámetros, contexto o rendimiento de los motores incluidos.

## Limitaciones y advertencias
- Licencia no disponible: sin datos de licencia no puede asumirse que el uso comercial o la redistribución de los motores estén permitidos.
- Restricción de plataforma: los motores están compilados solo para Windows AMD64 y GPUs NVIDIA con las compute capabilities indicadas; no funcionan en Linux, macOS, AMD ni en GPU no listadas.
- Restricción de lote: el lote estricto `B = 1` impide cobertura de servidores con batched inference y obliga a iterar página por página.
- Volumen del repositorio: 1.8 GB, con cuatro carpetas de arquitectura autocontenidas; en equipos con poca VRAM no está claro que puedan mantenerse los diez motores residentes a la vez.
- Advertencia funcional: la etiqueta `watermark-removal` describe eliminación de marcas de agua; debe emplearse solo sobre material propio o con autorización, y existen implicaciones legales y de derechos de autor en su uso sobre obra ajena.
- Idiomas: el OCR cubre CJK e inglés; no hay mención a otros alfabetos, lo que limita su uso en mangas traducidos a idiomas latinos distintos del inglés.
- Alucinación en OCR: no se documentan métricas de precisión del reconocimiento ni tasas de error, por lo que la salida debe validarse en materiales complejos.
- Verificación de integridad: el manifiesto incluye SHA‑256, pero no se indica firma criptográfica ni procedencia del entrenamiento de las redes subyacentes.
- Sin actividad en la plataforma: 0 descargas y 0 valoraciones al publicarse la ficha, sin evidencia externa de uso en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/NeTRuNNeRGLiTCH/axis-models
- No se han encontrado más enlaces (papers, blogs, repositorios o demos) en la información disponible.
