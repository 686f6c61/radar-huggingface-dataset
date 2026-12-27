# tahadhiab/shelf-pulse-ai

## Resumen

ShelfPulse AI es un detector de objetos orientado a la auditoria de lineales minoristas, desarrollado por Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`). Se trata de un YOLO11 Nano exportado a NCNN en formato FP16 mediante exportacion dinamica con PNNX y desplegado nativamente en Android `arm64-v8a` mediante JNI en C++17, con conmutacion entre CPU ARM NEON y GPU Vulkan.

El modelo es agnostico a clases: no clasifica SKUs concretos, sino que estima el numero de productos de gran consumo visibles en un lineal, apoyandose en escaneo de codigos de barras offline (`zxing-cpp`) y enriquecimiento con Open Food Facts para el enlace de SKU. Se entrena sobre el conjunto SKU-110K de deteccion densa y se integra en un pipeline mas amplio con tiling SAHI 3x3 Ultra, seguimiento con ByteTrack-cpp (Kalman 8D + LAPJV) y exportacion en PDF bilingue, JPEG anotado, CSV y JSON.

Su relevancia radica en la inferencia 100 % offline en dispositivo, con latencias declaradas de 15,9 ms en GPU Vulkan a 320x320 y 30,2 FPS sostenidos en un Samsung Note 10, lo que permite contar existencias en tienda sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11 Nano (CSPDarknet + C3k2 + SPPF) |
| Parametros totales | No disponible (variante Nano de YOLO11) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resoluciones de entrada 320x320 y 640x640) |
| Tipos de cuantizacion | FP16 (exportacion PNNX Dynamic NCNN FP16) |
| Idiomas soportados | Ingles y arabe (interfaz y exportacion bilingue con soporte RTL) |
| Licencia | Otros (terminos de redistribucion de los pesos no verificados; codigo de la app bajo Apache-2.0) |
| Formato de pesos | NCNN FP16 (exportado desde PNNX) |

Especificaciones adicionales declaradas: motor de inferencia Tencent NCNN v20241226, tensor de salida `[1, 5, N]` con `cx, cy, w, h, conf`, umbral de confianza 0,25 (por defecto en la interfaz 0,32) y umbral NMS IoU de 0,45. Hardware objetivo: Android `arm64-v8a` con NEON y GPU Adreno/Mali via Vulkan.

## Arquitectura y entrenamiento

La red base es YOLO11 Nano de Ultralytics, con backbone CSPDarknet, bloques C3k2 y modulo SPPF. La tarea es deteccion densa agnostica a clases: la salida son cinco canales (`cx, cy, w, h, conf`) sin clase, de modo que el conteo de facings se obtiene del numero de cajas tras NMS. El entrenamiento parte del conjunto SKU-110K, orientado a productos apilados en estanterias con alta densidad y oclusion.

No hay informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de ajuste fino adicionales o aumentos de datos. Tampoco se documenta el uso de decodificacion especulativa ni tecnicas de atencion lineal, dado que no es un modelo generativo. La innovacion tecnica del sistema reside en el pipeline de despliegue: exportacion dinamica PNNX a NCNN FP16, tiling SAHI 3x3 Ultra para mejorar el recuento en imagenes de gran resolucion, seguimiento multiobjeto con ByteTrack-cpp y un multiplicador de profundidad de lineal (1x a 20x) para estimar filas traseras.

## Capacidades

- Deteccion densa de objetos agnostica a clases sobre imagenes de lineales minoristas.
- Recuento de facings de productos de gran consumo, con estimacion de profundidad mediante multiplicador 1x a 20x.
- Tiling SAHI 3x3 Ultra para aumentar la recuperacion de objetos pequenos en imagenes de alta resolucion.
- Seguimiento multiobjeto en tiempo real con ByteTrack-cpp (filtro de Kalman 8D y asignacion LAPJV).
- Escaneo de codigos de barras offline mediante `zxing-cpp` y enriquecimiento de SKU con Open Food Facts (requiere red).
- Sincronizacion opcional con ERP mediante WorkManager: webhooks genericos, REST de InvenTree y conciliacion de stock de ERPNext.
- Exportacion en multiples formatos: PDF bilingue arabe/ingles con soporte RTL, JPEG anotado, CSV de lista de materiales y JSON 2.2.
- Interfaz con conmutador de idioma arabe/ingles y maquetacion RTL completa.
- Inferencia 100 % local en dispositivo, con seleccion dinamica entre CPU ARM NEON y GPU Vulkan.

## Casos de uso

- Auditoria de lineales en tienda: el operario fotografia la estanteria y el modelo cuenta facings con tiling SAHI 3x3 Ultra, que eleva la recuperacion declarada del 57 % (una pasada a 640 px) al 75 % (SAHI 2x2) y hasta un 1,01 normalizado en SAHI 3x3, sin conexion a la nube.
- Recuento de inventario en dispositivos moviles: la inferencia Vulkan a 15,9 ms por fotograma (320x320) y los 30,2 FPS sostenidos en un Samsung Note 10 permiten el modo de escaneo en directo mientras el operario recorre el pasillo.
- Estimacion de existencias en filas traseras: el multiplicador de profundidad de lineal (1x a 20x) permite aproximar unidades ocultas detras de la primera fila a partir del numero de facings detectados.
- Conciliacion de stock con ERP: los conteos se sincronizan con InvenTree REST, ERPNext Stock Reconciliation o webhooks genericos mediante WorkManager, cerrando el ciclo entre tienda y sistema central.
- Enlace de producto con codigo de barras: cuando la camara localiza un EAN, `zxing-cpp` lo lee offline y Open Food Facts completa los metadatos del SKU, combinando conteo visual y identificacion exacta.
- Generacion de informes de auditoria: exportacion de PDF bilingue arabe/ingles con maquetacion RTL, JPEG anotado con las cajas detectadas, CSV de lista de materiales y JSON 2.2 para consumo por otros sistemas.
- Control de reposicion en comercio con plantilla araboparlante: la interfaz conmutable arabe/ingles y las exportaciones RTL cubren operaciones en mercados donde el arabe es el idioma de trabajo.
- Monitorizacion en tiempo real de lineales: el seguimiento ByteTrack-cpp con Kalman 8D permite mantener identidades de cajas entre fotogramas consecutivos mientras la camara se desplaza por la estanteria.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Configuracion | Valor |
|---|---|---|
| Recall (items detectados) | Una pasada, 640 px | 0,57 |
| Recall (items detectados) | SAHI 2x2 HD | 0,75 |
| Recall (items detectados, normalizado) | SAHI 3x3 Ultra | 1,01 |
| Latencia en GPU Vulkan (ms) | 320x320, escaneo en directo | 15,9 |
| FPS sostenidos | Escaneo en directo, CPU, Samsung Note 10 | 30,2 |

Conjunto de evaluacion: SKU-110K. No se han publicado otros resultados de benchmarks (mAP, precision, F1) en la informacion disponible. El valor de recall normalizado de 1,01 en SAHI 3x3 Ultra debe interpretarse con cautela, ya que supera el 100 % tras normalizacion y la cifra no ha sido verificada de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU de escritorio; el modelo se distribuye exclusivamente como binario NCNN FP16 para Android `arm64-v8a`. Por el tamano de la variante Nano de YOLO11 y el formato FP16, la huella en memoria es reducida, aunque no se publica una cifra concreta.
- GPU objetivo: aceleracion Vulkan sobre Adreno o Mali en dispositivos Android. Latencia declarada de 15,9 ms a 320x320 en GPU Vulkan.
- CPU: ARM NEON de 64 bits (`arm64-v8a`). Rendimiento declarado de 30,2 FPS sostenidos en un Samsung Note 10.
- Requisitos de sistema: Android 8.0 o superior (API 26+), NDK r27 con C++17.
- Opciones de despliegue: aplicacion Android con motor nativo NCNN via JNI; APK v2.4.0 disponible en el repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- No se publican estimaciones de VRAM para consumer GPU de escritorio ni latencias en A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ShelfPulse AI (YOLO11n-SKU110K NCNN FP16) | YOLO11 Nano, NCNN FP16 | No disponible | 320x320 / 640x640 | Recall 0,57 (1 pasada) a 1,01 normalizado (SAHI 3x3); 15,9 ms Vulkan; 30,2 FPS | Otros (redistribucion de pesos no verificada) | Hugging Face y GitHub |
| YOLO11 Nano original (Ultralytics) | YOLO11 Nano | No disponible en la informacion | 640x640 tipico | No disponible en la informacion | AGPL-3.0 / licencia comercial Ultralytics | Ultralytics |
| YOLOv8 Nano (Ultralytics) | YOLOv8 Nano | No disponible en la informacion | 640x640 tipico | No disponible en la informacion | AGPL-3.0 / licencia comercial Ultralytics | Ultralytics |

La comparativa con las variantes originales de Ultralytics se limita a la arquitectura base, ya que no se dispone de metricas verificadas de estos modelos en la informacion proporcionada. La diferencia practica de ShelfPulse AI es su exportacion especifica a NCNN FP16 para Android y el pipeline de tiling SAHI y seguimiento ByteTrack integrado.

## Limitaciones y advertencias

- El recuento es experimental: en dos pruebas de humo en emulador el detector conto 0 facings de detergente donde los revisores contaron 2, y 10 facings de sirope de arce donde los revisores contaron 8. El autor recomienda verificar los conteos manualmente antes de guardar.
- El modelo es agnostico a clases: no identifica SKUs por si mismo, por lo que el enlace con producto depende del escaneo de codigos de barras y de Open Food Facts.
- Los terminos de redistribucion de los pesos NCNN exportados no estan verificados. La licencia Apache-2.0 de la aplicacion no concede permiso para redistribuir los pesos, incluido dentro de un APK.
- Todos los resultados de benchmarks figuran como no verificados (`verified: false`) en el `model-index`; no hay evaluacion independiente publicada.
- El recall en una sola pasada a 640 px (0,57) es bajo para lineales densos; el sistema depende del tiling SAHI para alcanzar cifras utilizables.
- La inferencia offline cubre la deteccion, pero la sincronizacion con ERP y las consultas a Open Food Facts requieren red.
- Solo se documentan dos idiomas de interfaz (ingles y arabe) y un unico entorno de despliegue (Android `arm64-v8a`), sin soporte declarado para escritorio, iOS o servidor.
- El repositorio en Hugging Face ocupa 0,0 GB y registra 0 descargas en el momento de la consulta; el modelo se distribuye principalmente a traves de la aplicacion Android y del repositorio de GitHub.
- No se dispone de informacion sobre sesgos del conjunto SKU-110K, distribucion de categorias ni comportamiento ante dominios distintos del entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/shelf-pulse-ai
- Repositorio GitHub: https://github.com/tahadeab-ai/shelf-pulse-ai
- Ultima release Android (APK v2.4.0): https://github.com/tahadeab-ai/shelf-pulse-ai/releases/latest
- Licencia de la aplicacion (Apache-2.0): https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/LICENSE
- Model card y terminos de redistribucion de pesos: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/docs/MODEL_CARD.md
- Documentacion de benchmarks: https://github.com/tahadeab-ai/shelf-pulse-ai/blob/main/docs/BENCHMARKS.md
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- Perfil LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
