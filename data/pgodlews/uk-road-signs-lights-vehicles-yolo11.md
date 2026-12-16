# pgodlews/uk-road-signs-lights-vehicles-yolo11

## Resumen

`pgodlews/uk-road-signs-lights-vehicles-yolo11` es un detector de objetos basado en YOLO11, afinado por el usuario pgodlews para identificar en una sola pasada señales de tráfico, semáforos y vehículos en vídeo de salpicadero (dashcam) del Reino Unido. El modelo unifica en 17 clases lo que antes requería tres detectores separados (`uk-traffic-signs-yolo11`, `uk-traffic-lights-yolo11` y `uk-vehicles-yolo11`), manteniendo los identificadores 0 a 10 compatibles con el detector combinado anterior.

Se distribuye en tres variantes de la familia YOLO11 (n, s y m) con 2,6 M, 9,4 M y 20,1 M de parámetros respectivamente, todas ellas con resolución de entrada 1280×960 y exportaciones ONNX incluidas para construir motores TensorRT. El entrenamiento se realizó exclusivamente con grabaciones de una única cámara frontal Tesla HW3 (1280×960 a 36 fps) en carreteras británicas, en condiciones de día, crepúsculo y noche.

Su relevancia radica en que ofrece un pipeline de detección único y ligero para percepción vial en el contexto normativo y visual del Reino Unido (señales, semáforos con flechas de filtro y tipologías de vehículos locales), con pesos pequeños (6-41 MB) aptos para dispositivos embebidos y sistemas de asistencia a la conducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 20,1 M (variante m); 9,4 M (variante s); 2,6 M (variante n) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible explícitamente; exportaciones ONNX opset 17 (1×3×960×1280, batch 1) compatibles con TensorRT |
| Idiomas soportados | no disponible (modelo visual, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` y ONNX (`*-960x1280.onnx`) |
| Resolucion de entrada | 1280×960 (imgsz=1280) |
| Numero de clases | 17 (8 grupos de señales, 3 tipos de semáforo, 6 tipos de vehículo) |
| Modelo base | Ultralytics/YOLO11 (finetune) |
| Libreria | ultralytics |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de YOLO11 de Ultralytics, un detector de objetos de una etapa con arquitectura CNN y cabeza de detección anclada libre. Se ofrecen tres escalas de la familia: n (nano, 2,6 M de parámetros), s (small, 9,4 M) y m (medium, 20,1 M), todas con entrada a 1280×960. La salida es una única pasada que devuelve cajas para 17 clases: 8 grupos de señales de tráfico, 3 tipos de cabeza de semáforo y 6 tipos de vehículo.

Los datos de entrenamiento provienen de grabaciones de una sola cámara frontal Tesla HW3 (1280×960 a 36 fps) en carreteras del Reino Unido, en condiciones de día, crepúsculo y noche. El autor indica que el metraje, las etiquetas y el código de construcción no están publicados. No se detalla el número de tokens (no aplica), la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplica a un detector). Se incluye un script `postprocess.py` para filtrar cajas duplicadas de vehículos, heredado de `uk-vehicles-yolo11`, y se documenta que las exportaciones ONNX reproducen la salida del `.pt` con una diferencia máxima de 2,6e-5 sobre el valor máximo en 12 fotogramas de prueba.

## Capacidades

- Detección de objetos en una sola pasada para 17 clases: 8 grupos de señales de tráfico del Reino Unido, 3 tipos de semáforo (incluidas cabezas con flecha de filtro) y 6 tipos de vehículo.
- Compatibilidad de identificadores de clase 0-10 con el detector `uk-road-signs-lights-yolo11`, de modo que los clasificadores auxiliares que nombran señales y leen lámparas encendidas funcionan directamente sobre las cajas producidas.
- Funcionamiento en condiciones de día, crepúsculo y noche, con robustez parcial frente a desenfoque de movimiento (el propio autor señala que algunas cabezas cercanas con flecha de filtro se detectan a través de desenfoque).
- Exportación a ONNX (opset 17, entrada 1×3×960×1280, batch 1) para construir motores TensorRT.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.

## Casos de uso

- Asistencia a la conducción (ADAS) en vehículos que circulen por el Reino Unido: el detector identifica señales, semáforos y vehículos en un único forward pass, lo que simplifica el pipeline de percepción y reduce la latencia frente a encadenar tres detectores separados.
- Sistemas de dashcam con alertas en tiempo real: al ejecutarse sobre vídeo a 36 fps con pesos de 6-41 MB, puede desplegarse en dispositivos embebidos del vehículo para avisar de límites de velocidad, semáforos en rojo o vehículos cercanos.
- Analítica de flota y revisión de incidentes: procesado offline de grabaciones para etiquetar automáticamente señales, semáforos y vehículos, facilitando la búsqueda de eventos concretos (por ejemplo, pasos por semáforo en ámbar) en horas de vídeo.
- Alimentación de clasificadores secundarios: gracias a la compatibilidad de los ids 0-10 con `uk-road-signs-lights-yolo11`, los clasificadores que nombran cada señal y leen cada lámpara encendida pueden reutilizarse sin cambios sobre las cajas de este detector.
- Investigación en percepción vial británica: útil como línea base para comparar detectores en el dominio específico de señales y semáforos del Reino Unido, con métricas publicadas por el autor en tres conjuntos de prueba.
- Despliegue en vehículos comerciales (furgonetas, camiones) que operen en el Reino Unido: la variante n (2,6 M de parámetros, 6 MB) permite integrar la detección en hardware de bajo coste, sacrificando algo de precisión (mAP50 de 0,830 en señales frente a 0,869 de la variante m).
- Construcción de motores TensorRT para producción: las exportaciones ONNX incluidas (opset 17, batch 1) permiten generar engines optimizados para GPUs NVIDIA con una fidelidad numérica verificada frente a los pesos `.pt`.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) en el model-index de la model card son los siguientes. Los conjuntos de prueba son de etiquetado automático y no están publicados.

| Conjunto de prueba | Metrica | unified17-v2-m | unified17-v2-s | unified17-v2-n |
|---|---|---|---|---|
| UK front-dashcam 8-group sign test (742 frames, 1.406 cajas) | mAP50 | 0,869 | 0,853 | 0,830 |
| UK front-dashcam 8-group sign test | mAP50-95 | 0,685 | 0,676 | 0,640 |
| UK front-dashcam traffic-light test, cleaned (570 frames, 1.907 cajas) | mAP50 | 0,727 | 0,699 | 0,680 |
| UK front-dashcam traffic-light test, cleaned | mAP50-95 | 0,584 | 0,562 | 0,529 |
| UK front-dashcam vehicle validation set (3.760 frames, 5.359 cajas) | mAP50 | 0,808 | 0,802 | 0,772 |
| UK front-dashcam vehicle validation set | mAP50-95 | 0,665 | 0,651 | 0,616 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, COCO, MMLU o HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (6-41 MB) y la entrada 1280×960, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; las exportaciones ONNX están pensadas para construir motores TensorRT, lo que apunta a GPUs NVIDIA (por ejemplo, RTX 4090, A100, H100) como objetivo de despliegue acelerado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU NVIDIA moderna con TensorRT; la variante n (2,6 M de parámetros) está pensada para dispositivos pequeños.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime y TensorRT a partir de los ONNX incluidos (`*-960x1280.onnx`, opset 17, batch 1).
- Latencia y throughput estimados: no disponibles; el autor indica que la variante s ofrece aproximadamente el doble de velocidad de motor que la m, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pgodlews/uk-road-signs-lights-vehicles-yolo11` (este) | 2,6 M / 9,4 M / 20,1 M | 1280×960 | mAP50 0,869 (señales), 0,727 (semáforos), 0,808 (vehículos) con variante m | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| `pgodlews/uk-road-signs-lights-yolo11` (predecesor combinado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `pgodlews/uk-vehicles-yolo11` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `pgodlews/uk-traffic-signs-yolo11` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos predecesores en la información proporcionada, por lo que la comparación cuantitativa con ellos no es posible. La ventaja declarada de este modelo es la unificación de tres detectores en una sola pasada con compatibilidad de ids 0-10.

## Limitaciones y advertencias

- Entrenado exclusivamente con metraje de una única cámara (Tesla HW3 frontal, 1280×960 a 36 fps) en carreteras del Reino Unido; la generalización a otras cámaras, montajes, países o condiciones de iluminación no está garantizada.
- El metraje, las etiquetas y el código de construcción no están publicados, lo que impide reproducir el entrenamiento o auditar la calidad del etiquetado; los conjuntos de prueba son de etiquetado automático y no publicados.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- Riesgo de detecciones débiles en objetos distantes y de cajas imprecisas bajo desenfoque de movimiento, según reconoce el propio autor en los ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial en productos propietarios; conviene revisar la compatibilidad antes de integrarlo en producción.
- El modelo no tiene componente de lenguaje ni capacidades de razonamiento, tool calling o agentes; cualquier funcionalidad de ese tipo debe construirse por encima.
- No se especifican sesgos conocidos ni limitaciones idiomáticas (no aplica).
- El repositorio registra 0 descargas y 0 likes, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/uk-road-signs-lights-vehicles-yolo11
- Modelo predecesor combinado: https://huggingface.co/pgodlews/uk-road-signs-lights-yolo11
- Detector de señales: https://huggingface.co/pgodlews/uk-traffic-signs-yolo11
- Detector de semáforos: https://huggingface.co/pgodlews/uk-traffic-lights-yolo11
- Detector de vehículos: https://huggingface.co/pgodlews/uk-vehicles-yolo11
- Modelo base: Ultralytics/YOLO11 (referenciado en la model card; no se proporciona URL directa en la información disponible)
