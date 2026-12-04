# tahadhiab/shelf-pulse-ai

## Resumen

ShelfPulse AI es un detector de objetos de tipo denso orientado a la auditoría de estanterías en entornos minoristas, empaquetado como modelo NCNN FP16 y publicado por el desarrollador tahadhiab bajo licencia Apache 2.0. Se basa en la arquitectura Ultralytics YOLO11 Nano (CSPDarknet con bloques C3k2 y SPPF) y está entrenado sobre el conjunto de datos SKU-110K, un corpus de referencia para detección de productos densamente apilados en estanterías. El modelo es agnóstico a la clase: no clasifica SKU concretas, sino que detecta y cuenta todos los productos envasados visibles en las baldas.

La relevancia del modelo radica en su enfoque de despliegue en el borde (edge): está exportado a NCNN FP16 mediante PNNX dinámico y se ejecuta de forma nativa en dispositivos Android arm64-v8a a través de JNI en C++17, con conmutación entre CPU ARM NEON y GPU Vulkan. Esto permite inferencia 100 % offline, algo crítico en almacenes y tiendas con conectividad limitada, y habilita casos de uso como el recuento de inventario en tiempo real con seguimiento mediante ByteTrack.

El modelo forma parte de una suite más amplia (ShelfPulse AI) que incluye barcode scanning offline con zxing-cpp, enriquecimiento con Open Food Facts, integración ERP vía WorkManager y exportación multiformato. Con un tamaño de repositorio de 0.0 GB y cero descargas registradas en el momento de la consulta, se trata de una publicación reciente y de nicho, pero con una propuesta técnica concreta y medible para el sector retail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11 Nano (CSPDarknet + C3k2 + SPPF) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (exportacion NCNN); no se documentan otras |
| Idiomas soportados | en, ar (interfaz y documentacion de la suite) |
| Licencia | Apache 2.0 |
| Formato de pesos | NCNN FP16 (exportado via PNNX dinamico) |
| Tarea | Deteccion de objetos densa, agnostica a clase |
| Entrada | 320x320 (Live Scan) / 640x640 (Snap & Verify) |
| Tensor de salida | [1, 5, N] con cx, cy, w, h, conf |
| Umbral de confianza | 0.25 (UI por defecto: 0.32) |
| Umbral NMS IoU | 0.45 |
| Motor de inferencia | Tencent NCNN v20241226 |
| Hardware objetivo | Android arm64-v8a (ARM NEON CPU + Adreno/Mali Vulkan GPU) |
| Dataset de entrenamiento | SKU-110K |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 Nano de Ultralytics, una red convolucional de tipo CSPDarknet con bloques C3k2 y módulo SPPF, optimizada para detección de objetos en el borde. La particularidad del modelo es que se entrena como detector agnóstico a la clase: la cabeza de salida produce únicamente cinco componentes por caja (centro x, centro y, ancho, alto y confianza), sin dimensión de clase. Esto reduce el coste computacional y permite contar productos sin necesidad de un catálogo cerrado de SKU.

El entrenamiento se realiza sobre SKU-110K, un dataset de referencia para detección densa de productos en estanterías de supermercado y almacén. No se documenta en la información disponible el número de tokens (no aplica), la composición exacta del dataset, ni si hubo fases de ajuste fino con RLHF/DPO (no procede en visión). La exportación se realiza mediante PNNX dinámico a NCNN FP16, lo que permite ejecutar el modelo en dispositivos Android sin dependencias de frameworks pesados. La innovación técnica destacable es la integración de SAHI (Slicing Aided Hyper Inference) con teselado 3×3 Ultra, que multiplica por diez el número de inferencias para mejorar la recall en imágenes de alta resolución, y el seguimiento con ByteTrack-cpp (Kalman 8D + LAPJV) para mantener identidades estables entre fotogramas.

## Capacidades

- Detección densa de productos envasados en estanterías, agnóstica a la clase, con conteo de instancias visibles.
- Inferencia en tiempo real en dispositivos Android mediante NCNN FP16, con conmutación entre CPU ARM NEON y GPU Vulkan.
- Teselado SAHI 3×3 Ultra para mejorar la recall en panorámicas de alta resolución (hasta +77 % de detecciones frente a una sola pasada).
- Seguimiento multiobjeto con ByteTrack-cpp (Kalman 8D + LAPJV) a 30 FPS sostenidos.
- Escaneo de códigos de barras offline integrado mediante zxing-cpp, con enriquecimiento de producto vía Open Food Facts.
- Multiplicador de profundidad de estantería (1×–20×) para estimar productos en filas traseras.
- Exportación multiformato: PDF bilingüe árabe/inglés con soporte RTL, JPEG anotado, CSV BOM y JSON 2.2.
- Integración ERP mediante WorkManager: webhooks genéricos, REST de InvenTree y conciliación de stock de ERPNext.
- Interfaz bilingüe árabe/inglés con conmutación en la app y soporte completo de diseño RTL.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de visión puro, no un LLM.

## Casos de uso

- **Auditoría de estanterías en tienda física**: el operario captura una panorámica de la balda con el móvil y el modelo detecta y cuenta los productos visibles. Gracias al teselado SAHI 3×3 Ultra, la recall en imágenes de 1920×1080 alcanza 101 ítems frente a 57 en una sola pasada, lo que permite inventarios más completos sin hardware especializado.
- **Recuento de inventario en almacén**: con el multiplicador de profundidad de estantería (1×–20×), el modelo estima productos en filas traseras a partir de la detección de la fila frontal, reduciendo el tiempo de recuento manual en estanterías de gran profundidad.
- **Escaneo en vivo con seguimiento**: en modo Live Scan a 320×320, el modelo corre a 30.2 FPS sostenidos en un Samsung Note 10 con CPU ARM NEON, lo que permite al operario recorrer la estantería con la cámara y ver el conteo actualizarse en tiempo real con identidades estables gracias a ByteTrack.
- **Verificación de planogramas y reposición**: el modelo detecta huecos y productos mal colocados al comparar el conteo esperado con el detectado, útil para tareas de reposición y cumplimiento de planograma en cadenas de retail.
- **Integración con ERP para conciliación de stock**: los conteos se envían vía WorkManager a InvenTree REST o ERPNext Stock Reconciliation, lo que permite cerrar el ciclo entre la auditoría física y el sistema de gestión sin intervención manual.
- **Generación de informes de auditoría**: exportación automática a PDF bilingüe (árabe/inglés con RTL), JPEG anotado, CSV BOM y JSON 2.2, adecuada para auditorías internas y reportes a proveedores.
- **Despliegue en entornos sin conectividad**: al ser 100 % offline y ejecutarse en Android 8.0+ (API 26+), el modelo es adecuado para almacenes remotos, sótanos o tiendas con red limitada donde no se puede depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Configuracion | Metrica | Valor |
|---|---|---|
| Single-Pass 640px | Recall (items detectados) | 0.57 |
| SAHI 2×2 HD | Recall (items detectados) | 0.75 |
| SAHI 3×3 Ultra | Recall (items detectados, normalizada) | 1.01 |
| Vulkan GPU @ 320×320 | Latencia de inferencia | 15.9 ms |
| Live Scan en Samsung Note 10 | FPS sostenidos | 30.2 |

Desglose de la comparativa de teselado sobre panorámica de 1920×1080 (Samsung Galaxy Note 10, SM-N970U):

| Modo | Inferencias | Candidatos brutos | Detecciones finales | Latencia total |
|---|---|---|---|---|
| Single-Pass 640px | 1 | 57 | 57 items | ~149 ms |
| SAHI 2×2 HD | 5 | 1.184 | 75 items | ~421 ms |
| SAHI 3×3 Ultra | 10 | 2.460 | 101 items (+77 %) | ~835 ms |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar como mAP, precision o F1 sobre SKU-110K.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el sentido tradicional; el modelo se ejecuta en dispositivos Android con memoria unificada. El repositorio ocupa 0.0 GB, lo que sugiere un modelo muy ligero (YOLO11 Nano en FP16).
- **GPU recomendadas**: GPU integradas Adreno o Mali con soporte Vulkan en dispositivos Android; en el benchmark se usa un Samsung Galaxy Note 10 (SM-N970U) con GPU Adreno.
- **CPU**: ARM arm64-v8a con extensiones NEON; el modo Live Scan a 320×320 corre a ~21 ms por inferencia en CPU NEON.
- **¿Cabe en GPU de consumo?**: sí, está diseñado para GPUs móviles integradas; no requiere GPU de escritorio.
- **Opciones de despliegue**: NCNN v20241226 con JNI en C++17, integrado en una app Android (APK v2.4.0). No se documentan despliegues en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: 15.9 ms por inferencia en Vulkan GPU a 320×320; 30.2 FPS sostenidos en Live Scan con CPU; ~149 ms para una sola pasada a 640px; ~835 ms para SAHI 3×3 Ultra (10 inferencias) en una panorámica de 1920×1080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShelfPulse AI (YOLO11n-SKU110K) | no disponible (YOLO11 Nano) | 320×320 / 640×640 | Recall 0.57 single-pass, 1.01 SAHI 3×3; 30.2 FPS | Apache 2.0 | Hugging Face, GitHub, APK Android |
| YOLO11 Nano estándar (Ultralytics) | ~2.6 M (referencia pública) | 640×640 | mAP COCO variable; no especializado en SKU-110K | AGPL-3.0 / Enterprise | Ultralytics, Hugging Face |
| YOLOv8 Nano (Ultralytics) | ~3.2 M (referencia pública) | 640×640 | mAP COCO variable; no especializado en SKU-110K | AGPL-3.0 / Enterprise | Ultralytics, Hugging Face |
| Detectores SKU-110K genéricos (p. ej. Faster R-CNN) | decenas de millones | 800×800+ | mAP SKU-110K variable según implementación | variable | Papers with Code, GitHub |

No se dispone de datos verificados de benchmarks comparativos directos entre ShelfPulse AI y estos modelos en la información proporcionada; la comparativa se basa en características públicas de referencia y debe tomarse con cautela.

## Limitaciones y advertencias

- **Modelo agnóstico a la clase**: no identifica SKU concretas; solo detecta y cuenta productos. La vinculación a SKU requiere el escaneo de códigos de barras y el enriquecimiento con Open Food Facts de la suite.
- **Recall limitada en single-pass**: con una sola pasada a 640px la recall es de 0.57, lo que puede infracontar productos en estanterías muy densas; se recomienda usar SAHI 3×3 Ultra para auditorías críticas.
- **Latencia en SAHI 3×3 Ultra**: ~835 ms por panorámica, lo que puede ser excesivo para aplicaciones que requieran respuesta inmediata en vídeo.
- **Sesgos de dataset**: entrenado sobre SKU-110K, un dataset de productos de supermercado; el rendimiento puede degradarse en otros tipos de retail (ferretería, moda, electrónica) o en condiciones de iluminación y ángulos distintos a los del dataset.
- **Riesgo de falsos positivos y negativos**: la normalización de recall a 1.01 en SAHI 3×3 Ultra sugiere que la métrica está normalizada y no es directamente comparable con métricas estándar de detección; no se reportan precision ni mAP, por lo que el riesgo de falsos positivos no está cuantificado.
- **Idiomas**: la suite soporta inglés y árabe; no se documentan otros idiomas para la interfaz ni para los informes exportados.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base YOLO11 de Ultralytics está bajo AGPL-3.0 o licencia Enterprise; conviene verificar la compatibilidad de licencias antes de un despliegue comercial.
- **Madurez**: cero descargas y cero likes en Hugging Face en el momento de la consulta; el proyecto es reciente y no cuenta con validación independiente de la comunidad.
- **Dependencia de Android**: el despliegue está atado a Android 8.0+ (API 26+) con NDK r27 y C++17; no hay soporte documentado para iOS, Linux embebido ni otros sistemas.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/shelf-pulse-ai
- Hugging Face (alternativo citado en la model card): https://huggingface.co/taha201201/shelf-pulse-ai
- GitHub: https://github.com/tahadeab-ai/shelf-pulse-ai
- Releases Android APK: https://github.com/tahadeab-ai/shelf-pulse-ai/releases/latest
- Licencia: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/LICENSE
- Logo del proyecto: https://raw.githubusercontent.com/tahadeab-ai/shelf-pulse-ai/main/docs/assets/logo.svg
- Documentación Android (API 26+): https://developer.android.com
- Documentación NDK: https://developer.android.com/ndk
- Vulkan: https://www.vulkan.org/
- Ultralytics YOLO11: no disponible en la información proporcionada
- Dataset SKU-110K: no disponible en la información proporcionada
