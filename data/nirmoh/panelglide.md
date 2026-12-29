# nirmoh/panelglide

## Resumen
PanelGlide es un modelo de detección de objetos especializado en localizar las viñetas de páginas de cómic y manga. Lo publica el usuario nirmoh dentro del proyecto PanelGlide, un lector de cómics autoalojado que avanza viñeta a viñeta, y el modelo es el componente que identifica dónde está cada viñeta en la página. Se distribuye como un único fichero ONNX de 126.665.532 bytes (unos 0,3 GB en el repositorio) con una clase, `panel`.

Técnicamente es un RF-DETR Medium de Roboflow afinado sobre 38.240 páginas (12.706 de Manga109-s y 25.534 de una colección privada, mayoritariamente cómic estadounidense). La entrada es una única página RGB redimensionada a 576 × 576 sin respetar la relación de aspecto, y la salida son 300 cajas en formato centro-x, centro-y, ancho, alto, normalizadas como fracciones de la página, más sus logits. Según el autor, procesa una página en aproximadamente 0,2 segundos en un procesador de escritorio, lo que permite ejecutarlo en CPU sin GPU.

Su relevancia actual es de nicho pero concreta: cubre la tarea de segmentación de viñetas en un formato ejecutable con ONNX Runtime y sin dependencias pesadas, con métricas publicadas por idioma y tipo de cómic (entre el 77 % y el 88 % de páginas con todas las viñetas correctas en los conjuntos principales) y con advertencias explícitas sobre sus fallos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector basado en DETR, de Roboflow) |
| Parámetros totales | no disponible (fichero ONNX de 126.665.532 bytes, unos 126,7 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 576 × 576 píxeles RGB) |
| Tipos de cuantización | no disponible; se distribuye un único fichero ONNX sin cuantizar declarado |
| Idiomas soportados | no disponible (el modelo no procesa texto; el autor reporta resultados en manga japonés, cómic estadounidense, cómic hindi y cómic coreano y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`panelglide.onnx`) |
| Pipeline | object-detection |
| Librería | onnx (onnxruntime) |
| Interfaz de entrada | `input`: página RGB redimensionada a 576 × 576, sin recorte, valores como fracciones de 1, normalizada con media y desviación de ImageNet |
| Interfaz de salida | `dets`: 300 cajas (centro x, centro y, ancho, alto) como fracciones de la página; `labels`: puntuaciones antes de la sigmoide, columna 0 = `panel` |
| Integridad | SHA-256 `b8a83c47e22749ddaf9b1f35afc7981751b0df9f76f59ceaffd4ca3025c91eb4` |

## Arquitectura y entrenamiento
El modelo parte de los pesos RF-DETR Medium de Roboflow (Apache 2.0) y se ha afinado como detector de una sola clase para cajas de viñeta. La entrada se fuerza a 576 × 576 sin preservar la relación de aspecto, de modo que las páginas alargadas se deforman antes de la inferencia; la salida se expresa en coordenadas normalizadas respecto a la página, lo que permite reescalar las cajas al tamaño original. El modelo devuelve 300 candidatos por página con sus logits y no proporciona orden de lectura.

El entrenamiento se realizó sobre 38.240 páginas: 12.706 páginas de manga del conjunto Manga109-s con las cajas de viñeta propias del dataset, y 25.534 páginas de cómics de una colección privada, en su mayoría estadounidenses. En esta segunda parte, la mayoría de las anotaciones provienen de versiones anteriores del propio modelo, entrenadas solo con estas mismas fuentes, y de la detección de calles (gutters) de PanelGlide; unas 1.450 páginas tienen cajas marcadas o revisadas por un modelo de IA (Claude). No se documenta uso de RLHF, DPO ni datos sintéticos adicionales, ni detalles de hiperparámetros, épocas o estrategia de aumento de datos.

## Capacidades
- Detección de viñetas en páginas de cómic y manga: devuelve hasta 300 cajas con su puntuación asociada por página.
- Salida con puntuaciones pre-sigmoide en la columna 0 para la clase `panel`, lo que permite aplicar cualquier umbral (el autor mide con 0,5).
- Inferencia en CPU: alrededor de 0,2 segundos por página en un procesador de escritorio, según el autor.
- Ejecución mediante ONNX Runtime con dependencias mínimas (`onnxruntime`, `opencv-python`, `numpy`).
- Funcionamiento independiente del idioma del cómic: el autor reporta pruebas en manga japonés, cómic estadounidense, hindi y coreano/chino.
- No realiza ordenación de viñetas ni lectura de texto: el modelo solo entrega cajas, sin orden de lectura.
- No incluye capacidades de generación de texto, visión general, tool calling ni razonamiento multi-paso.

## Casos de uso
- Lector de cómics autoalojado con navegación viñeta a viñeta: es el caso para el que se creó, dentro de PanelGlide. El lector carga la página, obtiene las cajas, ordena las viñetas y hace zoom en cada una; los 0,2 s por página en CPU permiten servir la detección desde el propio servidor doméstico sin GPU.
- Digitalización y catalogación de archivos de manga: se puede pasar un lote de páginas escaneadas por el modelo para extraer las cajas de viñeta e indexar o recortar cada viñeta como imagen independiente en una base de datos.
- Preprocesado para OCR en cómics: al aislar las viñetas se pueden recortar y enviar a un motor de OCR o a un modelo de visión para transcribir diálogos, reduciendo el ruido de los márgenes y las calles entre viñetas.
- Generación de datos de entrenamiento: las cajas del modelo sirven como preetiquetado masivo que un humano o un modelo de visión revisa después, tal como se hizo en la propia colección de entrenamiento (unos 25.534 páginas con etiquetas derivadas de versiones previas y detección de calles).
- Control de calidad de escaneos: la detección de cajas permite detectar páginas mal recortadas, portadas partidas en viñetas (el autor reporta 1 de 260 portadas mal segmentada) o páginas con disposiciones atípicas que requieran revisión manual.
- Investigación en comprensión de cómic: como modelo ligero y con licencia permisiva, sirve de línea base reproducible para tareas de análisis de layout, comparación de detectores o estudios de robustez por tipo de página (por ejemplo, cómics de los años 40 o páginas oscuras).
- Integración en aplicaciones de lectura en navegador o móvil: al ser un único ONNX de ~127 MB, puede ejecutarse en el cliente con ONNX Runtime Web o en un backend sin infraestructura de GPU.

## Benchmarks y rendimiento
El autor publica resultados de detección por conjunto de prueba. Una página se considera correcta solo si se encuentran **todas** las viñetas, sin cajas extra, y cada caja tiene un IoU superior a 0,75 con la real. Umbral de puntuación: 0,5.

| Conjunto de prueba | Páginas | Páginas con todas las viñetas correctas |
|---|---|---|
| Manga: 17 volúmenes de Manga109-s | 2.877 | 2.379 (83 %) |
| Manga: cinco series en inglés | 117 | 103 (88 %) |
| Manga: dos series más | 52 | 45 (87 %) |
| Cómic estadounidense | 459 | 384 (84 %) |
| Cómics de Batman y Superman | 128 | 108 (84 %) |
| Cómic estadounidense de los años 40 (Planet Comics) | 51 | 41 (80 %) |
| Cómics en hindi | 76 | 64 (84 %) |
| Cómics coreanos y chinos | 205 | 158 (77 %) |
| Un cómic con disposiciones difíciles | 46 | 27 (59 %) |
| Un cómic con páginas oscuras | 20 | 16 (80 %) |

Datos adicionales reportados por el autor:
- Portadas: de 260 portadas, 1 se dividió erróneamente en viñetas.
- Tasa de falsos positivos en el conjunto estadounidense: cajas incorrectas en 69 de 459 páginas; con una comprobación de consenso (repetir la inferencia con la página reflejada y aceptar solo si ambas respuestas coinciden), baja a 44.
- Fiabilidad de las anotaciones de referencia: salvo Manga109-s y los cómics coreanos y chinos, las viñetas reales fueron marcadas a ojo por un modelo de IA (Claude), no por anotadores humanos, y el autor advierte de que los conjuntos pequeños tienen amplios márgenes de error.
- No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un detector de objetos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con un fichero ONNX de ~126,7 MB y entrada de 576 × 576, el consumo es del orden de cientos de megabytes a menos de 1 GB en RAM/VRAM, y el propio autor indica que funciona en CPU.
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU. Cualquier GPU con soporte de ONNX Runtime (por ejemplo CUDA o DirectML) puede ejecutarlo, pero no hay datos de latencia en GPU.
- Encaje en GPU de consumo: sí, por tamaño (modelo de ~127 MB) cabe en cualquier GPU de consumo; no hay mediciones publicadas por modelo concreto.
- Opciones de despliegue: ONNX Runtime en Python con `onnxruntime`, `opencv-python` y `numpy` (el `example.py` del repositorio hace todo el proceso); ONNX Runtime Web para cliente; cualquier runtime compatible con ONNX. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: alrededor de 0,2 segundos por página en un procesador de escritorio según el autor; no se publica throughput ni latencia en GPU.

## Comparativa con modelos similares
No se han publicado en la información disponible comparativas con otros detectores de viñetas, ni el autor cita alternativas. Como referencia estructural, el propio modelo deriva de RF-DETR Medium (Roboflow, Apache 2.0), pero no hay datos de rendimiento de ese detector base sobre esta tarea en la información proporcionada.

| Modelo | Arquitectura | Parámetros | Tarea | Licencia | Comparativa de rendimiento |
|---|---|---|---|---|---|
| PanelGlide (nirmoh) | RF-DETR Medium | no disponible (~127 MB ONNX) | Detección de viñetas (1 clase) | Apache 2.0 | 77 %–88 % de páginas perfectas en los conjuntos principales |
| RF-DETR Medium (Roboflow) | RF-DETR | no disponible | Detección de objetos genérica | Apache 2.0 | no disponible sobre viñetas de cómic |
| Otros detectores de viñetas | no disponible | no disponible | Detección de viñetas | no disponible | no disponible |

## Limitaciones y advertencias
- Viñetas contiguas o separadas por una línea fina se fusionan a veces en una sola caja.
- Las imágenes sin borde definido se pasan por alto en ocasiones.
- Una viñeta puede dividirse por error en un rótulo (caption) o en una forma interior.
- Las viñetas inclinadas solo reciben una caja recta alineada con los ejes, con la pérdida de precisión que eso implica.
- Cuando falla, a menudo lo hace con confianza alta: en el conjunto estadounidense dio cajas incorrectas en 69 de 459 páginas. El autor recomienda que el lector ofrezca siempre una vista de página completa como alternativa; el consenso con la página reflejada reduce los fallos a 44 de 459.
- No devuelve orden de lectura: cualquier aplicación que avance viñeta a viñeta debe implementar su propia ordenación.
- La entrada se redimensiona a 576 × 576 sin mantener la relación de aspecto, lo que deforma páginas muy alargadas y puede degradar la detección en formatos extremos.
- Calidad de las etiquetas de entrenamiento y prueba: la mayor parte de las cajas del cómic estadounidense provienen de versiones anteriores del modelo y de la detección de calles de PanelGlide, no de anotación humana; las referencias de prueba, salvo Manga109-s y los cómics coreanos y chinos, fueron marcadas por un modelo de IA. Existe riesgo de circularidad en las métricas.
- Datos de entrenamiento con derechos de terceros: la colección privada incluye en su mayoría obras comerciales cuyos editores no dieron permiso; las páginas no se publican, pero la licencia Apache 2.0 cubre solo el fichero del modelo y el ejemplo, y no otorga derechos sobre ningún cómic.
- Obligación de atribución: el modelo se entrenó con Manga109-s, cuyos términos exigen que los modelos publicados lo mencionen; hay que mantener esa cita en cualquier publicación derivada. El dataset no puede redistribuirse.
- Sesgos conocidos: no se documentan sesgos demográficos, pero el entrenamiento está dominado por cómic estadounidense y manga japonés; los resultados bajan al 77 % en cómics coreanos y chinos y al 59 % en el cómic de disposiciones difíciles.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir cajas con puntuación alta sobre regiones que no son viñetas; el umbral de 0,5 es el único control documentado.
- Sin soporte declarado de GPU, cuantización ni versiones reducidas: solo existe el fichero ONNX publicado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 28 de diciembre de 2026, sin historial de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nirmoh/panelglide
- Proyecto PanelGlide (lector de cómics autoalojado): https://github.com/rgathub/panelglide
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Referencia Manga109-v2026 (Baek, Miyai, Onohara, Ikuta, Aizawa; Culture × AI Workshop, ICML 2026): no disponible enlace directo en la información proporcionada
- Referencia Building a Manga Dataset "Manga109" with Annotations for Multimedia Applications (Aizawa et al., IEEE MultiMedia 27(2), 2020): no disponible enlace directo en la información proporcionada
- Referencia Sketch-based Manga Retrieval using Manga109 Dataset (Matsui et al., Multimedia Tools and Applications 76(20), 2017): no disponible enlace directo en la información proporcionada
