# tysirai/UltraLight-RFB640-FaceDet

## Resumen

UltraLight-RFB640-FaceDet es un modelo de detección de rostros publicado por TysirAI en Hugging Face, empaquetado como modelo `hosted` de su librería `tysirai`. La variante RFB640 corresponde al modelo Ultra-Light-Fast-Generic-Face-Detector-1MB (version-RFB-640) de Linzaer, un detector de caras ultraligero orientado a inferencia en CPU y dispositivos con recursos limitados. El modelo recibe imágenes RGB y devuelve cajas delimitadoras (x, y, w, h en píxeles), puntuaciones de confianza y una máscara `valid`; los landmarks se devuelven como ceros y no son funcionales.

La relevancia actual del modelo radica en su coste computacional mínimo: el nombre original hace referencia a un fichero de pesos de 1 MB y a inferencia en CPU, lo que lo hace útil para pipelines de visión en tiempo real en dispositivos periféricos, preprocesado de caras para modelos mayores o sistemas de control de acceso sin GPU. En la validación de WIDER FACE declara 85.45 AP en el subconjunto easy, 82.26 AP en medium y 58.72 AP en hard.

La licencia del empaquetado es MIT para los pesos y Apache-2.0 para el código, pero los datos de entrenamiento (WIDER FACE) están bajo CC-BY-NC-ND-4.0, lo que introduce una restricción importante para uso comercial. No hay información sobre arquitectura interna más allá de la referencia al detector original, ni datos de parámetros totales o cuantización publicados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de caras de una etapa tipo SSDLite/RFB, basado en Ultra-Light-Fast-Generic-Face-Detector-1MB (version-RFB-640); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre del modelo original alude a ~1 MB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el grafo carga pesos ONNX del repositorio original |
| Idiomas soportados | no aplica (detección de rostros sobre imágenes) |
| Licencia | Pesos: MIT; código: Apache-2.0; datos de entrenamiento: CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX (cargado desde Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB en el commit dffdddda); repo en safetensors y librería `tysirai` |

## Arquitectura y entrenamiento

El modelo es un detector de rostros de una etapa derivado de Ultra-Light-Fast-Generic-Face-Detector-1MB, en su variante version-RFB-640. El grafo `tysirai` descarga el ONNX desde el repositorio original de Linzaer en el commit `dffdddda9794a50607cba8f318507a28c1c27cab` (licencia MIT) y lo verifica mediante SHA-256; los pesos no se copian en el repositorio de Hugging Face. No se detalla en la información proporcionada el número de capas, canales ni tamaño de entrada exacto interno más allá del nombre RFB640.

El entrenamiento se realizó sobre la partición train de CUHK-CSE/wider_face (WIDER FACE), con licencia CC-BY-NC-ND-4.0 según la ficha del dataset. La configuración de inferencia corresponde al script WIDER FACE del repositorio original: redimensionado a 640 x 480, umbral de score 0.1, hasta 800 candidatos y como máximo 400 caras por imagen. Los landmarks no están entrenados y se rellenan con ceros. No se documenta uso de RLHF, DPO ni técnicas de ajuste adicionales, ni datos de aumentación o duplicaciones del dataset.

## Capacidades

- Detección de rostros en imágenes RGB con salida de cajas (x, y, w, h en píxeles de la imagen de entrada).
- Puntuaciones de confianza por detección y máscara booleana `valid` para filtrar salidas de relleno.
- Procesamiento por lotes: las salidas se rellenan hasta el máximo número de caras del lote y se ordenan por score.
- Inferencia en CPU viable, según el ejemplo de la model card con `tysirai 0.1.8`.
- No soporta landmarks funcionales: la salida `landmarks` es siempre cero.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje.
- No hay capacidades multilingües por ser un modelo puramente visual.

## Casos de uso

- Preprocesado de rostros para modelos de reconocimiento facial o análisis: el detector localiza y recorta caras antes de pasarlas a un modelo de embeddings, aprovechando su baja latencia en CPU.
- Control de acceso y presencia en dispositivos periféricos: al ejecutarse en CPU y con pesos mínimos, puede integrarse en Raspberry Pi o similar para detectar caras en flujo de cámara.
- Moderación y anonimización de imágenes: detectar caras para aplicar desenfoque automático en plataformas que requieren privacidad antes de publicar contenido.
- Analítica de afluencia en comercio o eventos: contar personas por fotograma en vídeo de baja resolución, con umbral de score configurable para ajustar sensibilidad.
- Pipelines de fotografía: autodetección de caras para organizar álbumes, generar miniaturas centradas en la cara o etiquetado automático previo a revisión humana.
- Sistemas de videovigilancia con recursos limitados: cribar fotogramas en el borde con el modelo ligero y enviar solo los que contienen rostros a un modelo mayor en servidor.
- Validación de calidad de imagen en cámaras: comprobar si hay una cara bien encuadrada antes de capturar, usando `scores` y `valid`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`) sobre WIDER FACE val (`tysirai/WIDER-FACE-Detection`, revisión v1), run `7f6e3532be8092c6` del TysirAI face-detection board 2026.1:

| Metrica | Valor |
|---|---|
| AP@easy | 85.45 |
| AP@medium | 82.26 |
| AP@hard | 58.72 |

Los mismos valores se repiten en el agregado `face/wider@v1 average` de `tysirai/Face-Detection-Leaderboard-results` (revisión 2026.1). No se han publicado otras métricas (latencia, throughput, mAP global) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU y el ejemplo de la model card se ejecutó en CPU con `tysirai 0.1.8`.
- GPU recomendadas: no disponibles; no se documentan requisitos de GPU.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido del detector original (~1 MB de pesos), aunque no hay dato oficial en la ficha.
- Opciones de despliegue: librería `tysirai` (`tysirai.load("hf://tysirai/UltraLight-RFB640-FaceDet@v1")`) cargando el ONNX del repositorio Linzaer; también puede usarse directamente el ONNX version-RFB-640 del repositorio original con ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WIDER FACE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UltraLight-RFB640-FaceDet | no disponible (~1 MB según nombre del original) | no aplica | AP easy 85.45 / medium 82.26 / hard 58.72 | Pesos MIT; datos CC-BY-NC-ND-4.0 | Hugging Face, librería tysirai |
| Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB | ~1 MB (según nombre) | no aplica | no disponible en la información proporcionada | MIT | Hugging Face y GitHub |
| Otras alternativas (RetinaFace, SCRFD, YOLO-face) | no disponible en la información proporcionada | no aplica | no disponible en la información proporcionada | no disponible | no disponible |

La comparativa se limita al modelo original de Linzaer, del que este empaquetado es un envoltorio; no se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- Landmarks no funcionales: la salida `landmarks` devuelve siempre ceros, por lo que no sirve para alineación facial.
- Rendimiento modesto en caras difíciles: 58.72 AP en el subconjunto hard de WIDER FACE, muy por debajo de easy y medium; caras pequeñas, ocluidas o con pose extrema se detectarán con peor precisión.
- Licencia de datos restrictiva: los datos de entrenamiento (WIDER FACE) están bajo CC-BY-NC-ND-4.0, lo que prohíbe uso comercial y obras derivadas sobre el dataset; conviene revisar la implicación legal antes de desplegar en producto comercial, aunque pesos y código sean MIT/Apache-2.0.
- Falsos positivos: el ejemplo de la model card muestra una detección principal con score 1.00 y otra con score 0.13, lo que indica que el umbral de score (por defecto 0.1 en la configuración WIDER) debe ajustarse según el caso de uso.
- Sesgos: no se documentan análisis de sesgo por género, edad, tono de piel ni etnia.
- Dependencia externa: los pesos no están en el repositorio de Hugging Face; se descargan del repositorio de Linzaer en un commit fijo y se validan por SHA-256, lo que implica una dependencia de red en la carga.
- Sin datos de cuantización ni de latencia publicados, lo que dificulta la planificación de presupuestos de inferencia.
- Resultados de benchmark no verificados (`verified: false`) y procedentes de un leaderboard del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/UltraLight-RFB640-FaceDet
- Repositorio de pesos original: https://huggingface.co/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Código original: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Pesos ONNX originales: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB/tree/dffdddda9794a50607cba8f318507a28c1c27cab/models/onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/face/portrait.jpg
