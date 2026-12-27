# taha201201/shelf-pulse-ai

## Resumen

ShelfPulse AI es un detector de objetos denso para entornos de retail, entrenado sobre el dataset SKU-110K y orientado a la auditoria de lineales de supermercado. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario `taha201201` en Hugging Face) como pieza central de una aplicacion Android de inventario con inferencia 100 % offline en el dispositivo. El modelo base es YOLO11 Nano (familia Ultralytics, arquitectura CSPDarknet + C3k2 + SPPF) exportado a NCNN en precision FP16 mediante PNNX dynamic export, y se ejecuta de forma nativa con C++17 JNI sobre dispositivos Android `arm64-v8a`, con conmutacion dinamica entre CPU ARM NEON y GPU Vulkan.

El modelo es *class-agnostic*: no clasifica SKU concretos, sino que estima cuantos productos envasados hay visibles en cada facing. La vinculacion al SKU real se resuelve en la aplicacion mediante escaneo de codigo de barras con `zxing-cpp` y enriquecimiento con Open Food Facts. La suite incorpora ademas tiling SAHI 3x3 Ultra (que el autor reporta como +48 % de recall frente a inferencia single-pass), seguimiento con ByteTrack-cpp (Kalman 8D + LAPJV) a 30 FPS, multiplicador de profundidad de estanteria (1x-20x), exportacion en PDF bilingue arabe/ingles con soporte RTL, JPEG anotado, CSV y JSON 2.2, e integracion ERP mediante WorkManager con webhooks genericos, InvenTree REST y ERPNext Stock Reconciliation.

Su relevancia actual reside en la combinacion de deteccion densa de alta ocupacion sobre hardware movil de gama media, sin dependencia de nube, con un pipeline completo de auditoria (deteccion, tracking, conteo, exportacion y sincronizacion). Es un caso de uso de vision por computador en el borde extremo de la cadena de despliegue, pensado para operarios que recorren un pasillo con el telefono en mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11 Nano (CSPDarknet + C3k2 + SPPF), detector denso class-agnostic |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entradas 320x320 en Live Scan y 640x640 en Snap & Verify) |
| Tipos de cuantizacion | FP16 (exportacion PNNX Dynamic NCNN FP16); no se documentan otras precisiones |
| Idiomas soportados | Ingles (en) y arabe (ar) en la interfaz; el modelo en si no procesa texto |
| Licencia | other (modelo con terminos de redistribucion no verificados; el codigo de la app y el motor nativo son Apache-2.0) |
| Formato de pesos | NCNN FP16 (via PNNX dynamic export); no disponible el uso de safetensors, GGUF ni ONNX en el repo |
| Motor de inferencia | Tencent NCNN v20241226 |
| Hardware objetivo | Android `arm64-v8a` (CPU ARM NEON + GPU Adreno/Mali Vulkan) |
| Formato de salida | Tensor `[1, 5, N]`: `cx, cy, w, h, conf` (class-agnostic) |
| Umbral de confianza | 0,25 por defecto (la UI usa 0,32) |
| Umbral NMS IoU | 0,45 |
| Plataforma minima | Android 8.0+ (API 26+), NDK r27, C++17 |
| Tamano del repo | 0,0 GB reportado en Hugging Face |
| Datos de pipeline | `object-detection` |
| Descargas / likes | 0 descargas, 2 likes |
| Fecha de creacion / actualizacion | 2026-11-27 / 2026-12-26 |

## Arquitectura y entrenamiento

El modelo parte de YOLO11 Nano, el nivel mas pequeno de la familia YOLO11 de Ultralytics, con backbone CSPDarknet, modulos C3k2 y bloque SPPF. La tarea es deteccion densa class-agnostic: el tensor de salida tiene cinco canales (`cx, cy, w, h, conf`) sin dimension de clase, lo que significa que el detector localiza y cuenta productos sin distinguir marcas ni referencias. Se entreno sobre SKU-110K, un dataset de deteccion de objetos densa en lineales de supermercado con cientos de productos por imagen y anotaciones por caja delimitadora. El autor no informa del numero de tokens (no aplica), del numero de imagenes exacto usado, de la composicion final del dataset, ni de si hubo fases de refinamiento o calibracion adicionales.

La exportacion se realiza con PNNX dynamic export a NCNN en FP16, lo que permite ejecutar el grafo sin cargadores de runtime pesados. En el dispositivo, el pipeline arranca en CameraX con buffers RGBA_8888 de 640x480, aplica rotacion en JNI (`kanna_rotate_c4` con buffer directo) y conmuta entre inferencia en CPU (ARM NEON) y GPU (Vulkan). Sobre esa salida se anaden dos piezas clave: tiling SAHI 3x3 Ultra, que divide la imagen en ventanas solapadas y fusiona detecciones para entornos de altisima densidad, y ByteTrack-cpp con filtro de Kalman 8D y asignacion LAPJV para mantener identidades entre fotogramas consecutivos. La cuantizacion a FP16 y la combinacion de resolucion 320x320 (modo Live Scan) y 640x640 (modo Snap & Verify) constituyen los principales mecanismos de optimizacion de latencia en movil.

## Capacidades

- Deteccion de objetos densa y *class-agnostic* sobre productos envasados en lineales de retail.
- Conteo de facings con tiling SAHI 3x3 Ultra para escenas con decenas o cientos de objetos por imagen.
- Seguimiento multiobjeto en video en tiempo real con ByteTrack-cpp (Kalman 8D + LAPJV), pensado para mantener identidades mientras el operario mueve el telefono.
- Inferencia 100 % offline en dispositivo (sin llamadas de red), con conmutacion CPU ARM NEON / GPU Vulkan.
- Estimacion de productos en filas traseras mediante el multiplicador de profundidad de estanteria (1x-20x).
- Integracion con escaneo de codigos de barras (`zxing-cpp`) para vincular los conteos a SKU reales.
- Exportacion de resultados en PDF bilingue arabe/ingles con maquetacion RTL, JPEG anotado, CSV tipo BOM y JSON 2.2.
- Sincronizacion con ERP mediante WorkManager: webhooks genericos, InvenTree REST y ERPNext Stock Reconciliation.
- Interfaz con selector de idioma arabe/ingles y soporte RTL completo.
- No soporta generacion de texto, razonamiento simbolico, tool calling de LLM ni agentes conversacionales; su ambito es vision de deteccion y conteo.

## Casos de uso

- **Auditoria de lineales en tienda fisica**: el operario recorre el pasillo grabando video; el modelo detecta facings y ByteTrack mantiene la identidad de cada producto entre fotogramas, generando un conteo por estanteria sin necesidad de fotografiar producto a producto.
- **Reposicion y control de roturas de stock**: el conteo por facing se compara con el planograma esperado y el multiplicador de profundidad estima si hay stock en filas traseras; con InvenTree o ERPNext se genera un ajuste de reconciliacion al terminar la ronda.
- **Escaneo rapido en modo Snap & Verify a 640x640**: cuando el operario necesita mayor precision en una seccion concreta (por ejemplo, lineales con envases pequenos), se cambia a resolucion 640 y se aplica SAHI 3x3 Ultra, que multiplica la cobertura frente al single-pass.
- **Inventario en zonas con poca o nula cobertura**: la inferencia es completamente local; solo la sincronizacion ERP y las consultas a Open Food Facts requieren red, por lo que el modelo sirve en sotanos, camaras frigorificas o almacenes sin Wi-Fi.
- **Auditoria de ejecucion de planograma por terceros**: una empresa de servicios puede equipar a su personal con APKs y exportar PDF bilingue arabe/ingles como evidencia de la visita, con el JPEG anotado como soporte.
- **Verificacion de exposiciones y promociones**: el conteo por bandeja permite confirmar si una promocion ocupa el numero de facings acordado con el proveedor, exportando los resultados en CSV o JSON para ingesta en un BI.
- **Digitalizacion de ticket o etiquetado en comercio minorista en el mundo arabe**: la combinacion de interfaz arabe RTL, escaneo de codigo de barras y consulta a Open Food Facts facilita el despliegue en mercados donde la oferta de herramientas equivalentes en arabe es limitada.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (`yolo11n-sku110k-ncnn-fp16`, dataset SKU-110K, todos los valores marcados como `verified: false`):

| Metrica | Configuracion | Valor |
|---|---|---|
| Recall (items detectados) | Single-pass 640 | 0,57 |
| Recall (items detectados) | SAHI 2x2 HD | 0,75 |
| Recall (items detectados, normalizado) | SAHI 3x3 Ultra | 1,01 |
| Latencia GPU Vulkan (ms) @ 320x320 | live-scan-vulkan | 15,9 |
| FPS sostenido (Live Scan, Samsung Note 10) | live-scan-cpu | 30,2 |

El recall normalizado de 1,01 en SAHI 3x3 Ultra se reporta tal cual en la model card y sugiere que el denominador usado por el autor admite duplicados o conteos por encima de la referencia; conviene tratarlo como dato no verificado y no como precision directa. No se han publicado resultados de mAP, precision, F1, MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo. El autor indica ademas que, en dos pruebas de humo en emulador, el detector conto 0 facings de detergente donde revisores manuales contaron 2, y 10 facings de jarabe de arce donde se contaron 8, lo que confirma que el conteo debe validarse manualmente en produccion.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. El modelo se exporta en NCNN FP16 y esta pensado para inferencia en movil, con memoria compartida entre CPU y GPU en Android.
- **GPU recomendadas**: el objetivo documentado es Android arm64-v8a con GPU Adreno o Mali con soporte Vulkan; el benchmark de 15,9 ms a 320x320 se midio en modo Vulkan sobre el propio dispositivo de referencia (Samsung Note 10).
- **CPU recomendada**: ARM NEON; el benchmark sostenido de 30,2 FPS en modo live-scan-cpu se tomo en un Samsung Note 10.
- **Cabe en GPU consumer**: no aplica; el modelo esta empaquetado para Android, no para escritorio con CUDA.
- **Opciones de despliegue**: NCNN v20241226 en Android via JNI C++17/NDK r27, con APK publicado en GitHub releases (v2.4.0) para Android 8.0+ (API 26+). No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector YOLO en NCNN.
- **Latencia y throughput**: 15,9 ms por inferencia en Vulkan GPU a 320x320 y 30,2 FPS sostenidos en CPU ARM NEON sobre Samsung Note 10 (Live Scan). No dispone de latencia medida para el modo Snap & Verify a 640x640 ni para el tiling SAHI 3x3 Ultra.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Dataset | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ShelfPulse AI (`yolo11n-sku110k-ncnn-fp16`) | YOLO11 Nano, class-agnostic | no disponible | SKU-110K | Deteccion densa + ByteTrack + SAHI, NCNN FP16 Android | other (redistribucion de pesos no verificada; app Apache-2.0) | Hugging Face + GitHub (APK v2.4.0) |
| YOLO11 Nano original (Ultralytics) | YOLO11 Nano, detector generico | no disponible en la informacion | COCO | Deteccion de 80 clases, sin tiling ni tracker integrado | AGPL-3.0 / licencia comercial Ultralytics | Ultralytics |
| SKU-110K detectores de referencia (TensorBox / RetinaNet sobre SKU-110K) | RetinaNet / Faster R-CNN | no disponible en la informacion | SKU-110K | Deteccion densa class-agnostic, orientada a servidor GPU | no disponible | Repos publicos de investigacion |

La comparativa disponible es limitada porque la model card no publica parametros ni resultados de mAP frente a baselines, y el autor solo reporta recall bajo sus propias configuraciones. Como referencia de categoria, ShelfPulse AI se situa en la interseccion de detector YOLO11 Nano y pipeline de auditoria movil, diferenciandose de un YOLO11 generico por la especializacion en SKU-110K, el tiling SAHI y el tracking integrado. No se han publicado comparaciones numericas con alternativas en la informacion disponible.

## Limitaciones y advertencias

- **Modelo class-agnostic**: no identifica marca ni SKU; la asignacion de producto depende del escaneo de codigo de barras (`zxing-cpp`) y de la consulta a Open Food Facts. Los conteos por si solos no son inventario valorizado.
- **Recall limitado en single-pass**: el autor reporta 0,57 de recall a 640 px sin tiling; para entornos reales con alta densidad es necesario aplicar SAHI 2x2 o 3x3, con el coste de latencia correspondiente.
- **Conteos erroneos documentados**: en pruebas de humo en emulador el detector conto 0 facings donde revisores manuales vieron 2, y 10 donde se contaron 8. La propia model card advierte de que hay que comprobar los conteos a mano antes de guardar.
- **Recall normalizado de 1,01**: valor superior a 1 en SAHI 3x3 Ultra; conviene no interpretarlo como recall real sin conocer la definicion exacta usada por el autor.
- **Metricas no verificadas**: todos los valores del `model-index` llevan `verified: false`; no hay mAP, precision ni F1 publicados.
- **Licencia y redistribucion de pesos**: los terminos de redistribucion de los pesos NCNN exportados estan marcados como no verificados. La licencia Apache-2.0 de la aplicacion no autoriza redistribuir los pesos, ni siquiera dentro de un APK. Antes de uso comercial hay que aclarar la titularidad del checkpoint derivado de Ultralytics YOLO11 (AGPL-3.0 o licencia comercial) y del export PNNX/NCNN.
- **Idiomas**: solo ingles y arabe en la interfaz; el modelo no procesa texto, por lo que no hay soporte multilingue mas alla de la UI.
- **Hardware**: disenado para Android arm64-v8a con Vulkan; no se documenta soporte para escritorio, iOS ni servidores GPU. La latencia en dispositivos de gama baja respecto al Samsung Note 10 no esta medida.
- **Contexto temporal**: es un detector por imagen/fotograma; sin el tracker ByteTrack no hay asociacion entre vistas sucesivas, y el multiplicador de profundidad (1x-20x) es una estimacion heuristica, no una medicion fisica.
- **Datos**: no se documenta tamano del dataset empleado, particiones, ni si hubo ajuste fino adicional sobre SKU-110K; el repositorio declara 0,0 GB y no se han podido inspeccionar los artefactos desde la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/taha201201/shelf-pulse-ai
- GitHub del proyecto: https://github.com/tahadeab-ai/shelf-pulse-ai
- Releases Android (APK v2.4.0): https://github.com/tahadeab-ai/shelf-pulse-ai/releases/latest
- Licencia de la app: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/LICENSE
- Terms de redistribucion de pesos: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/docs/MODEL_CARD.md
- Benchmarks del proyecto: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/docs/BENCHMARKS.md
- Perfil del autor en GitHub: https://github.com/tahadeab-ai
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- README original (asset de logo): https://raw.githubusercontent.com/tahadeab-ai/shelf-pulse-ai/main/docs/assets/logo.svg
- Referencias externas de la model card: Tencent NCNN (https://github.com/Tencent/ncnn), Ultralytics YOLO11 (https://github.com/ultralytics/ultralytics), SKU-110K (https://github.com/eg4000/SKU110K_CVPR19), SAHI (https://github.com/obss/sahi), ByteTrack (https://github.com/ifzhang/ByteTrack), Open Food Facts (https://openfoodfacts.org), Android NDK (https://developer.android.com/ndk)
