# Yifei2vec/dino-idm

## Resumen

DINO IDM es un modelo de dinámica inversa para robótica que estima el movimiento del efector final de un robot a partir de vídeo. Lo desarrolla el usuario Yifei2vec y se publica bajo licencia Apache 2.0 en Hugging Face, con un repositorio de 7,1 GB que contiene únicamente pesos. El modelo parte del backbone DINOv3 ViT-L/16 de Meta (`facebook/dinov3-vitl16-pretrain-lvd1689m`), afinado por completo, y añade capas cruzadas entre fotogramas de estilo DA3 y una rama de acción basada en mezcla de transformers.

El repositorio agrupa dos familias de modelos no intercambiables: un IDM bimanual de tres vistas (clase `DinoDA3MoTMV`, 505,9-506,9 M de parámetros) que observa cámara de cabeza y muñecas y devuelve el cambio de pose relativo al inicio de la ventana para ambos brazos, y un IDM de muñeca para un solo brazo (clase `DinoDA3MoT`, unos 2,0 GB en fp32) que devuelve la pose absoluta del efector en el marco base del robot. Ambos trabajan a 30 Hz con horizontes de 1 s (32 pasos) y, en el caso monobrazo, también de 4 s (128 pasos).

Su relevancia radica en que permite recuperar trayectorias de efector final a partir de vídeo sin necesidad de instrumentación adicional, con errores de posición de 1,79 mm en el conjunto de robots con tres vistas y de 9,57 mm en una morfología no vista (HyUMI) usando solo cámaras de muñeca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 afinado por completo, con capas cruzadas entre fotogramas estilo DA3 y rama de acción de mezcla de transformers (MoE de transformers) |
| Parametros totales | 505,9 M (Stage 2 y Stage 3B) / 506,9 M (Stage 3A) en la familia de tres vistas; no disponible para la familia de muñeca monobrazo |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana temporal de 1,07 s (32 pasos a 30 Hz) en tres vistas; 1 s (32 pasos) o 4 s (128 pasos) en monobrazo |
| Tipos de cuantizacion | no disponible (pesos en bf16 para tres vistas y fp32 para monobrazo) |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints EMA) |

## Arquitectura y entrenamiento

Ambas familias comparten el backbone DINOv3 ViT-L/16, afinado íntegramente, al que se añaden capas de atención cruzada entre fotogramas con el diseño de DA3 y una rama de acción de mezcla de transformers que produce las salidas de pose y pinza. La entrada son fotogramas RGB redimensionados a 224 × 288 con interpolación bicúbica y normalización ImageNet aplicada dentro del modelo. Cada cámara aporta cinco fotogramas en los instantes t = 0, 8, 16, 24 y 32 (a 30 Hz), de modo que la ventana total observada es de 1,07 s.

El entrenamiento de la familia de tres vistas se organiza en etapas: la Stage 1 (70k pasos, no incluida en el repositorio) parte de DINOv3 con supervisión completa de tres vistas sobre 13 fuentes de robots bimanuales y vídeo egocéntrico humano; la Stage 2 (20k pasos) continúa con cámaras eliminadas u ocluidas aleatoriamente a una tasa annealed del 60 % al 20 %; y las Stage 3A y 3B (16k pasos cada una) parten de los pesos EMA de la Stage 2 y entrenan sobre ventanas remuestreadas hacia el movimiento de la pinza (90 % robot, 10 % egocéntrico) con un peso mayor en la pérdida de pinza. Los ajustes comunes son batch global de 2048, optimizadores GMuon + AdamW, EMA de 0,995 y pérdida Smooth L1 sobre pose normalizada por cuantiles.

## Capacidades

- Estimación de movimiento de efector final a partir de vídeo: 32 pasos de cambio de posición (en metros) y rotación relativa en representación 6D para ambos brazos en una sola pasada (familia de tres vistas).
- Predicción de pose absoluta del efector en el marco base del robot para un solo brazo, con horizontes de 1 s o 4 s (familia de muñeca monobrazo).
- Estimación de apertura de pinza: apertura absoluta en [0, 1] (Stage 2 y 3A) o cambio respecto a t = 0 (Stage 3B).
- Robustez a cámaras ausentes: el modelo acepta cualquier subconjunto de las tres vistas (cabeza, muñeca izquierda, muñeca derecha) omitiendo sus fotogramas, con degradación controlada de la precisión.
- Condicionamiento opcional en el estado inicial: la Stage 3A acepta las aperturas de pinza en t = 0 y, si no se proporcionan, recurre a un token aprendido de sustitución.
- Generalización a morfologías no vistas en entrenamiento (evaluado en HyUMI con solo cámaras de muñeca).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe: es un modelo puramente visomotor.

## Casos de uso

- Aprendizaje por imitación a partir de vídeo: el IDM de tres vistas puede etiquetar automáticamente clips de demostración con trayectorias de efector final y apertura de pinza a 30 Hz, generando datos de entrenamiento para políticas robóticas sin necesidad de instrumentación de movimiento.
- Teleoperación y reproducción de trayectorias: la familia monobrazo devuelve la pose absoluta en el marco base, lo que permite reconstruir la trayectoria ejecutada por un brazo a partir de la cámara de muñeca y replicarla en otro robot del mismo tipo.
- Evaluación de políticas en producción: comparando la trayectoria estimada por el IDM con la comandada se puede detectar desviaciones, atascos o fallos de agarre en un robot bimanual sin sensores adicionales.
- Robots bimanuales con configuración variable de cámaras: al aceptar cualquier subconjunto de las tres vistas, el modelo sirve en plataformas donde solo hay cámara de cabeza o solo muñecas, con errores de 4,00-4,31 mm en el conjunto de robots.
- Transferencia a nuevas morfologías: la Stage 3B, con salida de pinza en forma de delta, obtiene un MAE de pinza de 0,0168 en HyUMI (morfología no vista) frente a 0,0741 de la Stage 2, lo que la hace adecuada para desplegar en robots nuevos sin recalibrar la escala de la pinza.
- Análisis de vídeo egocéntrico humano: el modelo se entrenó también con vídeo egocéntrico y logra 5,36-5,53 mm de error de posición con tres vistas, útil para estudiar manipulación humana y transferirla a robots.
- Detección de eventos de agarre: la salida de apertura de pinza a 32 pasos permite segmentar automáticamente episodios de apertura y cierre en grabaciones de tareas de manipulación.

## Benchmarks y rendimiento

Error medio de posición (mm) sobre ambos brazos y los 32 pasos, con pesos EMA. El conjunto Robot son 831 clips reservados de 13 fuentes de robots; el conjunto Ego son 512 clips reservados de vídeo egocéntrico humano; HyUMI es una morfología no vista en entrenamiento (32 episodios, 4 clips cada uno, solo cámaras de muñeca).

| Conjunto y camaras visibles | Stage 2 | Stage 3A | Stage 3B |
|---|---|---|---|
| Robot, tres vistas | 1,84 mm | **1,79 mm** | 1,80 mm |
| Robot, solo muñecas | 4,31 mm | **4,16 mm** | 4,17 mm |
| Robot, solo cabeza | **4,00 mm** | 4,18 mm | 4,07 mm |
| Ego, tres vistas | 5,53 mm | 5,44 mm | **5,36 mm** |
| Ego, solo muñecas | **8,02 mm** | 8,05 mm | 8,09 mm |
| HyUMI (no vista), solo muñecas | 10,24 mm | **9,57 mm** | 9,68 mm |

Conjunto Robot, tres vistas:

| | Posicion | Rotacion | Gripper MAE |
|---|---|---|---|
| Stage 2 | 1,84 mm | 0,35° | 0,0073 |
| Stage 3A | **1,79 mm** | 0,35° | **0,0047** |
| Stage 3B | 1,80 mm | 0,35° | 0,0062 |

Gripper MAE en HyUMI (morfología no vista):

| Stage 2 | Stage 3A, sin apertura inicial | Stage 3A, con apertura inicial | Stage 3B |
|---|---|---|---|
| 0,0741 | 0,0770 | 0,0499 | **0,0168** |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB para los pesos de la familia de tres vistas en bf16 (505,9-506,9 M de parámetros) y unos 2,0 GB para la familia monobrazo en fp32; el consumo real de memoria debe añadir las activaciones de la ventana de entrada (hasta 15 fotogramas de 224 × 288 por muestra con tres cámaras).
- GPU recomendadas: no hay datos publicados de latencia ni de GPU de referencia; por tamaño de pesos, cualquier GPU con 4 GB o más de VRAM debería poder cargar los pesos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se han publicado mediciones que lo confirmen.
- Opciones de despliegue: los checkpoints son archivos PyTorch `.pt` con clases propias (`DinoDA3MoTMV` y `DinoDA3MoT`); no se mencionan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que en cualquier caso no aplican a un modelo visomotor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de dinámica inversa en la información disponible. Los únicos puntos de referencia internos son las tres etapas de la familia de tres vistas, comparadas entre sí en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Las aperturas de pinza son medidas, no comandadas: un objeto agarrado se lee parcialmente abierto, por lo que umbralizar la apertura absoluta de la Stage 2 o 3A puede informar de un objeto sujeto como abierto.
- La Stage 3B requiere una regla de decisión para convertir su salida (un delta) en comandos de abrir/cerrar; la model card se interrumpe en este punto y no detalla la regla.
- La precisión cae cuando faltan cámaras: con solo muñecas el error sube de 1,79 mm a 4,16 mm en el conjunto de robots, y con solo cabeza a 4,18 mm.
- La generalización a morfologías no vistas empeora notablemente: 9,57 mm en HyUMI frente a 1,79 mm en robots vistos, y los errores en vídeo egocéntrico humano son de 5,36-8,09 mm.
- La Stage 1 del entrenamiento (70k pasos) no está incluida en el repositorio, lo que limita reproducir el pipeline completo desde cero.
- No se documentan sesgos, riesgos de alucinación ni restricciones de idioma porque el modelo no procesa lenguaje; la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- La model card está truncada en la sección de limitaciones, por lo que puede haber advertencias adicionales no recogidas aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Yifei2vec/dino-idm
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
