# taha201201/shelf-pulse-ai

## Resumen

ShelfPulse AI es un detector de objetos para estanterias de retail desarrollado por Taha Mohammed Mohammed Saleh Dhiab (usuario de Hugging Face `taha201201`, GitHub `tahadeab-ai`). Se trata de un YOLO11 Nano entrenado sobre el dataset SKU-110K y exportado a NCNN en FP16 mediante PNNX, pensado para ejecutarse íntegramente en local en dispositivos Android `arm64-v8a` con conmutación dinámica entre CPU ARM NEON y GPU Vulkan.

El modelo resuelve la detección densa de productos en lineales minoristas sin clasificación granular de SKU: es class-agnostic y devuelve un tensor `[1, 5, N]` con `cx, cy, w, h, conf`. La identificación de SKU se complementa en la suite con escaneo offline de códigos de barras (`zxing-cpp`) y enriquecimiento con Open Food Facts. La relevancia actual reside en su enfoque de despliegue en el borde: inferencia offline a 30,2 FPS sostenidos en un Samsung Note 10 y tiling SAHI 3×3 Ultra para aumentar la recall en panorámicas densas.

La ficha se publica bajo licencia Apache-2.0, con soporte declarado de inglés y árabe en la aplicación (interfaz con conmutador AR/EN y RTL). El repositorio en Hugging Face no ocupa espacio (0,0 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11 Nano (CSPDarknet + C3k2 + SPPF) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (NCNN FP16); no se declaran otras |
| Idiomas soportados | en, ar (interfaz y documentación de la app) |
| Licencia | Apache-2.0 |
| Formato de pesos | NCNN FP16 (exportación dinámica vía PNNX) |

Otras especificaciones declaradas por el autor:

| Parametro | Valor |
|---|---|
| Tarea | Detección de objetos class-agnostic en retail |
| Dataset de entrenamiento | SKU-110K |
| Motor de inferencia | Tencent NCNN v20241226 |
| Hardware objetivo | Android arm64-v8a (CPU ARM NEON + GPU Adreno/Mali Vulkan) |
| Resoluciones de entrada | 320×320 (Live Scan) / 640×640 (Snap & Verify) |
| Tensor de salida | `[1, 5, N]` con `cx, cy, w, h, conf` |
| Umbral de confianza | 0,25 por defecto (UI: 0,32) |
| Umbral NMS IoU | 0,45 |
| Pipeline | object-detection |
| Librería | ncnn |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO11 Nano, una red convolutional de un solo estadio con columna CSPDarknet, bloques C3k2 y módulo SPPF. La tarea es detección densa class-agnostic de productos: no predice clases SKU, solo cajas y confianza. El entrenamiento se realizó sobre el dataset SKU-110K, orientado a estanterías muy pobladas. No se especifican en la información disponible el número de tokens (no aplica), el tamaño exacto del dataset, el número de épocas ni si se aplicaron técnicas de refinamiento como RLHF o DPO, que además no son habituales en detección de objetos.

La innovación técnica destacable está en el pipeline de despliegue más que en la arquitectura de la red: exportación dinámica PNNX a NCNN FP16, inferencia nativa en C++17 vía JNI, conmutación entre CPU NEON y GPU Vulkan, y un sistema de tiling SAHI 3×3 Ultra que ejecuta diez pases sobre la imagen para elevar la recall en panorámicas de estantería. La suite incorpora además seguimiento con ByteTrack-cpp (Kalman 8D y asignación LAPJV) a 30 FPS y un multiplicador de profundidad de estantería (1×–20×) para estimar productos en filas traseras. El pipeline incluye rotación directa sobre buffer JNI (`kanna_rotate_c4`, 1,3–2,2 ms), filtrado geométrico FP (área y relación de aspecto), normalización letterbox y mapeo de coordenadas subpíxel.

## Capacidades

- Detección densa de productos en estanterías, class-agnostic, con salida de cajas y confianza.
- Recuento de ítems visibles en el lineal, con multiplicador de profundidad (1×–20×) para estimar filas traseras.
- Tiling SAHI (2×2 y 3×3 Ultra) para aumentar la recall en imágenes de alta resolución con gran densidad de objetos.
- Seguimiento multiobjeto en tiempo real con ByteTrack-cpp (Kalman 8D + LAPJV) a 30 FPS.
- Escaneo offline de códigos de barras con `zxing-cpp` y enriquecimiento con Open Food Facts para vincular SKU.
- Inferencia 100 % offline en Android `arm64-v8a`, con conmutación dinámica CPU NEON / Vulkan GPU.
- Exportación de resultados en PDF bilingüe AR/EN con RTL, JPEG anotado, CSV BOM y JSON 2.2.
- Integración con ERP mediante WorkManager: webhooks genéricos, InvenTree REST y ERPNext Stock Reconciliation.
- Interfaz con conmutador árabe/inglés y soporte completo de RTL.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling; es exclusivamente un detector de objetos.

## Casos de uso

- Auditoría de inventario en tienda: el operario recorre el lineal con la cámara del móvil y el modelo cuenta los productos visibles en tiempo real a 30 FPS, sin conexión, lo que permite cerrar el recuento en la propia tienda sin depender de la red.
- Verificación de reposición y facings: con el modo Snap & Verify a 640×640 y tiling SAHI 2×2, se comprueba que cada referencia ocupa el número de facings previsto y se detectan huecos en la estantería.
- Reconciliación de stock con ERP: los recuentos exportados (CSV BOM, JSON 2.2) se envían mediante WorkManager a InvenTree REST o ERPNext Stock Reconciliation, cerrando el ciclo entre tienda y sistema central.
- Gestión de almacén y almacén de gran densidad: en panorámicas de 1920×1080 con cientos de ítems, el tiling SAHI 3×3 Ultra eleva la recall frente a la inferencia de un solo pase, adecuado para inventarios de trastienda.
- Vinculación de producto por código de barras: cuando se requiere SKU concreto, se combina la detección con el escáner `zxing-cpp` y el enriquecimiento con Open Food Facts para asociar caja y producto.
- Despliegue en dispositivos de gama media sin conectividad: al ejecutarse en NCNN sobre Android con CPU NEON, funciona en terminales sin GPU Vulkan y sin acceso a Internet, útil en países con cobertura intermitente y en entornos con requisitos de privacidad de datos.
- Informes de auditoría en árabe e inglés: la exportación a PDF bilingüe con RTL permite entregar resultados a equipos de operaciones en mercados de Oriente Medio sin postprocesado.
- Seguimiento de productos durante una grabación: ByteTrack mantiene identidades entre fotogramas, útil para contar ítems en vídeo de pasillo y evitar dobles conteos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), modelo `yolo11n-sku110k-ncnn-fp16`:

| Metrica | Configuracion | Valor |
|---|---|---|
| Recall (items detectados) | Single-Pass 640px | 0,57 |
| Recall (items detectados) | SAHI 2×2 HD | 0,75 |
| Recall (items detectados, normalizada) | SAHI 3×3 Ultra | 1,01 |
| Latencia Vulkan GPU (ms) @ 320×320 | live-scan-vulkan | 15,9 |
| FPS sostenidos (Live Scan, Samsung Note 10) | live-scan-cpu | 30,2 |

Tabla adicional del autor sobre panorámica de almacén 1920×1080 (Samsung Galaxy Note 10, SM-N970U):

| Modo | Inferencias | Candidatos brutos | Detecciones finales | Latencia total |
|---|---|---|---|---|
| Single-Pass 640px | 1 | 57 | 57 items | ~149 ms |
| SAHI 2×2 HD | 5 | 1.184 | no disponible en el extracto | no disponible en el extracto |
| SAHI 3×3 Ultra | 10 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Otras latencias declaradas en el pipeline: `kanna_rotate_c4` 1,3–2,2 ms; Live Scan CPU NEON ~21 ms; Live Scan Vulkan GPU ~54,5 ms; Single-Pass 640px ~85 ms. No se han publicado métricas estándar como mAP, MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser YOLO11 Nano en FP16 y ejecutarse en NCNN sobre móvil, la huella es propia de un modelo de borde (por debajo de 1 GB), aunque el autor no publica cifras.
- GPU recomendadas: GPU integradas Adreno o Mali con soporte Vulkan FP16 en Android; en escritorio no se declaran GPU concretas (A100, H100, RTX 4090 no están indicadas por el autor).
- Cabe en hardware de consumo: sí, en smartphones Android `arm64-v8a` con API 26+ (Android 8.0+); el autor reporta 30,2 FPS en un Samsung Galaxy Note 10.
- Opciones de despliegue: NCNN v20241226 con JNI C++17 y NDK r27; exportación PNNX; app Android con APK v2.4.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector NCNN.
- Latencia y throughput: 15,9 ms en Vulkan @ 320×320; 30,2 FPS sostenidos en Live Scan; ~21 ms en CPU NEON; ~54,5 ms en Vulkan; ~85 ms en Single-Pass 640px; ~149 ms en Single-Pass 640px sobre panorámica 1080p.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShelfPulse AI (YOLO11n, NCNN FP16) | no disponible (YOLO11 Nano) | 320×320 y 640×640, con tiling SAHI hasta 3×3 | Recall 0,57 / 0,75 / 1,01; 30,2 FPS en Note 10 | Apache-2.0 | Hugging Face (`taha201201/shelf-pulse-ai`) y GitHub |
| YOLO11 Nano original (Ultralytics) | ~2,6 M (no confirmado en la información disponible) | Entrada configurable | no disponible en la información proporcionada | AGPL-3.0 / licencia comercial Ultralytics | Repositorio Ultralytics |
| Otros detectores SKU-110K | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye comparativas con otros detectores de SKU-110K, por lo que la tabla se limita a los datos declarados por el autor y a la referencia genérica a YOLO11 Nano. No se dispone de cifras de modelos comparables para una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo es class-agnostic: no identifica SKU ni categoría de producto; requiere el escáner de códigos de barras y Open Food Facts para asociar productos concretos.
- Todas las métricas del model-index están marcadas como `verified: false`; proceden del autor y no han sido verificadas de forma independiente.
- El valor de recall de 1,01 en SAHI 3×3 Ultra está normalizado y supera 1,0, lo que indica un criterio de normalización propio del autor; no es directamente comparable con una recall convencional.
- Riesgo de falsos positivos en estanterías con texturas repetitivas, reflejos o productos apilados; el pipeline aplica filtros geométricos por área y relación de aspecto, pero no se reportan tasas de precisión ni de falsos positivos.
- El entrenamiento se limita al dominio de SKU-110K (estanterías densas); el rendimiento en otros dominios (lineales poco poblados, iluminación adversa, perspectivas oblicuas) no está documentado.
- Soporte de idiomas limitado a inglés y árabe en la interfaz y los informes; el modelo en sí no procesa texto.
- Dependencia de Android `arm64-v8a` (API 26+) para el pipeline nativo; no se documenta soporte en escritorio, iOS ni servidor.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia de los pesos base de YOLO11 y del dataset SKU-110K, cuyos términos no se detallan en la información disponible.
- El repositorio de Hugging Face no contiene pesos visibles (tamaño 0,0 GB) en el momento de la consulta; el código y los artefactos se distribuyen en GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/taha201201/shelf-pulse-ai
- Hugging Face (referencia alternativa en la model card): https://huggingface.co/tahadhiab/shelf-pulse-ai
- GitHub: https://github.com/tahadeab-ai/shelf-pulse-ai
- Logo del proyecto: https://raw.githubusercontent.com/tahadeab-ai/shelf-pulse-ai/main/docs/assets/logo.svg
- Releases (APK v2.4.0): https://github.com/tahadeab-ai/shelf-pulse-ai/releases/latest
- Licencia: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/LICENSE
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Android Developers: https://developer.android.com
- Vulkan: https://www.vulkan.org/
