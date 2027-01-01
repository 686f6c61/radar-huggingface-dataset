# shottrick/card-detector

## Resumen

`shottrick/card-detector` es un detector de objetos en formato ONNX entrenado para reconocer cartas de trick-taking repartidas en abanico en capturas de juego. Lo publica el usuario `shottrick` como componente del sistema de asistencia en directo `assist_vision` para el juego PUKEY GODDESS SHOT TRICK (`pgstrl`). El modelo resuelve un problema muy concreto de visión por computador aplicada a videojuegos: localizar y clasificar cartas visibles en pantalla en tiempo real, con una entrada de resolución reducida y un fichero de apenas ~13 MB.

Según la model card, se trata de un modelo de la familia LibreYOLO, variante `LibreYOLO26n`, con 10 clases activas de cartas de trick. La entrada esperada es una imagen RGB de 192x640 píxeles normalizada en el rango `[0, 1]` con relleno letterbox de valor 114, y se distribuye junto a un fichero `card_detector.meta.json` con los parámetros de preprocesado, los nombres de clase y los umbrales por defecto de confianza e IoU. El repositorio no incluye información sobre el número de parámetros, la longitud de contexto (no aplica, es un detector) ni los idiomas.

Su relevancia es acotada pero clara: es un ejemplo de modelo de visión ligero, exportado a ONNX Runtime y con licencia MIT, pensado para integrarse en un pipeline de inferencia local de baja latencia. El repositorio se creó el 1 de enero de 2027 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia YOLO (LibreYOLO26n) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; las 10 clases de cartas son etiquetas, no idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`card_detector.onnx`, ~13 MB) + metadatos JSON (`card_detector.meta.json`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como `LibreYOLO26n`, lo que sitúa la arquitectura en la familia de detectores YOLO de una etapa con backbone convolucional y cabeza de detección densa. No se especifica si emplea anclas o detección sin anclas, ni se describe la composición de la cabeza, la función de pérdida o el diseño del backbone. La única información operativa sobre la arquitectura es la resolución de entrada fijada en 192x640 píxeles RGB, el rango de normalización `[0, 1]` y el valor de relleno letterbox de 114.

No hay datos publicados sobre el conjunto de entrenamiento: no se indica el número de imágenes, la procedencia de las capturas (si provienen de partidas reales de `pgstrl` o de renderizados sintéticos), ni si hubo aumentos de datos, destilación o ajuste fino posterior. Tampoco se documenta decodificación especulativa, atención lineal ni ninguna otra innovación técnica. El fichero `card_detector.meta.json` acompaña al ONNX y contiene el preprocesado esperado, los nombres de las 10 clases activas y los umbrales por defecto de confianza e IoU, datos imprescindibles para reproducir el postprocesado que usa `assist_vision`.

## Capacidades

- Detección de cartas en abanico (fanned trick cards) en capturas de juego, con 10 clases activas de trick.
- Localización con cajas delimitadoras sobre la imagen de entrada, siguiendo el pipeline estándar de detección de objetos (clase + caja + puntuación).
- Inferencia mediante ONNX Runtime, con soporte para ejecución local y multiplataforma según los backends disponibles en esa biblioteca.
- Integración automática con `assist_vision`, que descarga y cachea los ficheros mediante `huggingface_hub`.
- Sobrescritura de la configuración por variables de entorno: ruta local del fichero ONNX, repositorio de Hugging Face alternativo y revisión (rama, etiqueta o commit SHA) fijada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Asistencia en directo para `pgstrl`: el modelo es el componente de visión que localiza y clasifica las cartas repartidas en pantalla para que la aplicación `assist_vision` construya la información de juego en tiempo real. Es su propósito declarado y el uso para el que se publicó.
- Análisis de repeticiones (replays): aplicar el detector fotograma a fotograma sobre grabaciones de partidas para reconstruir qué cartas aparecían en cada momento y generar estadísticas de juego.
- Etiquetado y control de calidad de imágenes de entrenamiento: usar el detector como preanotador sobre capturas nuevas para acelerar el etiquetado manual de cajas y clases antes de reentrenar.
- Desarrollo de visores y overlays de cartas: integrar las cajas detectadas en una capa de dibujo superpuesta a la captura para resaltar valores, palos o jugadas.
- Integración en pipelines ONNX Runtime multiplataforma: al ser un único fichero de ~13 MB con metadatos JSON, puede desplegarse en entornos de escritorio o servidores ligeros sin dependencias de frameworks de aprendizaje profundo.
- Pruebas de regresión de visión: servir de referencia para detectar cambios visuales en la interfaz del juego (cambios de resolución, escalado, temas) que degraden la detección.
- Análisis de partidas para investigación en juegos de cartas: extraer secuencias de cartas visibles en pantalla con un coste computacional muy bajo, aunque no se documentan métricas de precisión que respalden resultados analíticos publicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de detección (mAP, precisión, recall, IoU medio), ni latencias medidas, ni comparaciones cuantitativas con otros detectores. Tampoco se indica el número de parámetros, lo que impide calcular números teóricos de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no publicarse el número de parámetros ni un perfil de memoria. Por el tamaño del fichero ONNX (~13 MB, equivalente a unos 13 MB de pesos en coma flotante de 32 bits), el modelo es de escala muy pequeña y cabe holgadamente en cualquier acelerador con unos pocos cientos de megabytes libres.
- GPU recomendadas: no se indican en la documentación. Dado el tamaño, cualquier GPU NVIDIA (incluso de gamas de entrada), Apple Silicon o GPU integrada compatible con ONNX Runtime debería ser suficiente.
- Cabe en GPU de consumo: sí, con alta probabilidad, y también en CPU, por la baja resolución de entrada (192x640) y el tamaño del artefacto.
- Opciones de despliegue: ONNX Runtime (declarado en la librería del repo); también compatible en principio con `onnxruntime-web` o backends que acepten ONNX, aunque no se documenta ninguno. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector ONNX).
- Latencia y throughput estimados: no disponible. No hay mediciones publicadas.

## Comparativa con modelos similares

No se documentan modelos comparables en la información proporcionada. Los detectores genéricos de la familia YOLO (YOLOv8, YOLO11, etc.) comparten categoría, pero sus resoluciones, clases y datos de entrenamiento difieren, y la ficha no aporta cifras que permitan una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shottrick/card-detector` (LibreYOLO26n) | no disponible | no aplica | no disponible | MIT | Hugging Face, ~13 MB ONNX |
| Otros detectores YOLO genéricos | no disponible | no aplica | no disponible | varía (AGPL/GPL en algunas variantes) | público |
| `no disponible` | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy estrecho: está entrenado para el juego PUKEY GODDESS SHOT TRICK (`pgstrl`) y para cartas en abanico; no se ha validado en otros juegos, otras interfaces ni cartas distribuidas de forma distinta.
- Condiciones de entrada fijas: la entrada debe ajustarse a RGB de 192x640, rango `[0, 1]` y letterbox con relleno 114. Desviaciones en el preprocesado degradan la detección y requieren usar `card_detector.meta.json`.
- Sin métricas publicadas: no hay mAP, precisión, recall ni umbrales justificados; los umbrales de confianza e IoU por defecto están en el JSON pero no se describe cómo se eligieron.
- Riesgo de falsos positivos y falsos negativos no cuantificado: en pantallas con animaciones, solapamientos, cambios de escala o compresión de vídeo, la detección puede fallar de forma no medida.
- Sesgos: no se documenta la composición del conjunto de entrenamiento, por lo que se desconoce el sesgo en cuanto a palos, valores, orientaciones, resoluciones o regiones de pantalla.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene conservar el texto de licencia y comprobar si el proyecto `assist_vision` impone restricciones adicionales al uso en juegos.
- Uso en juego competitivo: no es una limitación técnica del modelo, pero conviene revisar los términos de servicio del juego antes de usar la asistencia en directo.
- Contexto e idiomas: el modelo no maneja lenguaje natural; los idiomas figuran como "no disponibles" porque no aplica.
- Datos del repositorio: 0 descargas y 0 likes en el momento de la ficha; es un modelo recién publicado sin validación comunitaria.
- Repositorio de tamaño 0.0 GB reportado por Hugging Face frente a los ~13 MB del fichero ONNX citados en la model card; la discrepancia sugiere que el artefacto puede no estar correctamente indexado o que el tamaño real difiere. Conviene verificar la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shottrick/card-detector
- Paper, blog, repositorio de `assist_vision` y demo: no disponibles en la información proporcionada.
