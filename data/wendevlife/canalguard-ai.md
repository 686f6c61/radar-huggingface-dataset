# WenDEVLIFE/canalguard-ai

## Resumen

CanalGuard AI es un conjunto de dos detectores de objetos basados en YOLO11n, desarrollados por WenDEVLIFE, orientados a la inspeccion visual preliminar de canales de drenaje de hormigon abiertos. El primero detecta danos estructurales (grietas y desprendimientos) y el segundo detecta residuos flotantes en el agua. No es un modelo de lenguaje: es un par de modelos de vision por computador para deteccion de objetos en el borde (edge), disenados para ejecutarse en el propio dispositivo movil sin enviar imagenes a un servidor.

La relevancia del proyecto reside en su enfoque de despliegue en Android mediante LiteRT y TFLite, con variantes cuantizadas de apenas 2,77 MiB que permiten inferencia en tiempo real en telefonos. El autor documenta de forma inusualmente honesta las limitaciones del modelo, incluyendo un recuento de campo sobre 18 fotografias reales de canales de Davao City que revela falsos positivos significativos del detector de danos en planos amplios.

Ambos modelos comparten arquitectura YOLO11n con entrada de 640x640 pixeles. El detector de residuos obtiene un mAP50 de 0,9133 en test, mientras que el de danos se queda en 0,5432, una diferencia que el propio autor atribuye a la naturaleza de la tarea: las grietas son objetivos de bajo contraste y bordes ambiguos, mientras que los residuos flotantes destacan claramente contra el agua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float32, float16, INT8 dinamico (dynamic-range); INT8 completo no usable |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17), TFLite (float32, float16, dynamic INT8) |
| Entrada | (1, 640, 640, 3) NHWC, float32, rango 0..1, RGB |
| Salida | damage (1, 6, 8400); waste (1, 5, 8400), sin transponer |
| NMS | no embebido; aplicar IoU NMS (0.7) en dispositivo |
| Clases | damage_0 (crack), damage_1 (spalling); floater (residuos) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Ambos modelos son instancias de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, un detector de objetos de una sola etapa basado en una red neuronal convolucional con cuello de botella tipo CSP y cabeza de deteccion con anclas libres. La entrada se procesa a 640x640 pixeles en formato NHWC con valores normalizados a 0..1 en RGB. La salida conserva el layout (1, C, 8400) sin transponer, con las cuatro primeras filas correspondientes a las coordenadas de caja (cx, cy, w, h) en pixeles absolutos (0..640, no normalizadas) y las filas restantes a las puntuaciones por clase entre 0 y 1. La NMS no esta embebida en el grafo y debe aplicarse en el dispositivo con un umbral de IoU de 0,7.

El preprocesamiento debe coincidir exactamente con el del entrenamiento: mantener la relacion de aspecto, redimensionar para que el lado largo mida 640, rellenar hasta 640x640 con gris (114, 114, 114) centrado, convertir de BGR a RGB y dividir por 255. Tras la decodificacion, hay que restar el relleno y dividir por el factor de escala para mapear las cajas a la imagen original. El autor no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento, aunque indica que el detector de danos se entreno con recortes cerrados de hormigon de 640x640 y carece de negativos a nivel de escena, lo que explica su tendencia a dispararse sobre vegetacion, agua y bordes en planos amplios. No se menciona el uso de RLHF ni DPO, algo por otra parte ajeno a un detector de objetos.

## Capacidades

- Deteccion de grietas (damage_0) y desprendimientos (damage_1) en superficies de hormigon de canales de drenaje.
- Deteccion de residuos flotantes (floater) en la superficie del agua.
- Inferencia en dispositivo (on-device) en Android mediante LiteRT, sin enviar imagenes fuera del telefono.
- Ejecucion en Python mediante ONNX Runtime y en otros entornos compatibles con TFLite.
- Dos modelos independientes que se ejecutan por separado sobre la misma imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad de lenguaje.

## Casos de uso

- Inspeccion preliminar de canales en campo desde un movil Android: un operario fotografia el canal y la app ejecuta el detector de danos y el de residuos en el dispositivo, obteniendo una primera senal visual sin conexion ni subida de datos, gracias a las variantes dynamic INT8 de 2,77 MiB.
- Deteccion de vertidos y residuos flotantes: el detector de residuos, con mAP50 de 0,9133, es adecuado para senalar acumulaciones evidentes de basura flotante en fotografias de la superficie del agua, util para priorizar limpiezas.
- Triaje de fotos de inspeccion: integrado en un flujo de captura, el modelo puede marcar automaticamente que imagenes contienen posibles defectos para revision humana posterior, reduciendo el volumen de fotos a examinar.
- Aplicacion ciudadana de reporte: una app movil podria permitir a vecinos fotografiar un canal y obtener una indicacion preliminar de residuos visibles, con la advertencia de que "nada detectado" no implica que el canal este limpio.
- Prototipado rapido en Python: la variante ONNX FP32 (10,09 MiB) permite validar el pipeline de preprocesamiento y postprocesamiento en escritorio antes de portar a Android.
- Despliegue en dispositivos de borde sin GPU: las variantes TFLite dynamic INT8 permiten ejecutar la deteccion en telefonos de gama media o dispositivos embebidos con recursos limitados.
- Investigacion y docencia: el repositorio incluye checksums SHA-256 y un protocolo de captura de fotos documentado, lo que lo hace util como ejemplo de despliegue de YOLO en el borde y de evaluacion honesta de limitaciones.

## Benchmarks y rendimiento

Metricas del autor sobre conjuntos de test reservados, con rect=False, conf=0.001 e iou=0.7:

| Modelo | Version | Clases | mAP50 test | mAP50-95 test |
|---|---|---|---:|---:|
| Damage | damage-yolo11n-640-20261203 | damage_0 (crack), damage_1 (spalling) | 0,5432 | 0,3253 |
| Waste | waste-yolo11n-640-20261207 | floater | 0,9133 | 0,6447 |

AP50 por clase en test para el modelo de danos: damage_0 (crack) 0,4544; damage_1 (spalling) 0,6319.

El autor advierte de que el modelo de residuos es mucho mas fuerte que el de danos, y que esta brecha es una propiedad de las tareas y no del pipeline de entrenamiento. Ademas, documenta un recuento de campo sobre 18 fotografias reales de Davao City que no constituye una cifra de precision sino un conteo: el detector de residuos disparo en 11 de 18 fotos, con aciertos claros en algunas, subconteo en otras y un falso positivo sobre motas en el agua; el detector de danos disparo en las 18 fotos de plano amplio, con cajas sobre vegetacion, agua y bordes (por ejemplo, 19 cajas sobre malas hierbas en una foto y una caja de 0,78 sobre agua abierta en otra). La unica deteccion de dano verificada como correcta fue sobre un recorte cerrado de un cabecero de alcantarilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; al ser un modelo de 2,77 a 10,08 MiB, cabe holgadamente en cualquier GPU consumer e incluso en memoria de telefono.
- GPU recomendadas: no requiere GPU dedicada; las variantes TFLite estan pensadas para CPU/NPU de moviles Android. En escritorio, cualquier GPU (RTX 4090, A100, H100) ejecutaria la variante ONNX sin problema, aunque es sobredimensionada para esta carga.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU y en dispositivos moviles.
- Opciones de despliegue: LiteRT 2.3.0 en Android (artefacto com.google.ai.edge.litert:litert), ONNX Runtime en Python, TFLite en otros entornos, y PyTorch con Ultralytics para la variante .pt.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de cuantizacion: no usar las variantes TFLite de cuantizacion completa (full-integer), ya que una unica escala por tensor no puede abarcar coordenadas de caja (0-672 px) y puntuaciones de clase (0-1), todas las puntuaciones se redondean a cero y el mAP resulta 0,0000. La cuantizacion usable es dynamic-range (dynamic INT8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CanalGuard AI (damage) | no disponible (YOLO11n) | 640x640 | mAP50 0,5432 | AGPL-3.0 | Hugging Face |
| CanalGuard AI (waste) | no disponible (YOLO11n) | 640x640 | mAP50 0,9133 | AGPL-3.0 | Hugging Face |
| YOLO11n base (Ultralytics) | no disponible | 640x640 | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros detectores de grietas especializados | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- El propio autor advierte de que estos modelos son solo una ayuda a la inspeccion preliminar: no pueden certificar la seguridad estructural, no ven defectos ocultos o sumergidos y no prescriben reparaciones. "Nada detectado" significa que no habia nada visible en esa foto, no que el canal sea seguro.
- El detector de danos tiene un mAP50 de solo 0,5432 y, al haberse entrenado con recortes cerrados sin negativos a nivel de escena, produce falsos positivos abundantes en planos amplios (vegetacion, agua, bordes de canal). En el recuento de campo disparo en las 18 fotos de plano amplio.
- El detector de residuos, aunque mas fuerte (mAP50 0,9133), subcuenta residuos (por ejemplo, solo 2 cajas en una foto llena de botellas) y puede fallar residuos visibles o generar falsos positivos sobre motas en el agua.
- Riesgo de alucinacion en el sentido de detecciones espurias: el modelo puede generar cajas sobre elementos que no son el objetivo, especialmente el detector de danos.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se distribuye o se ofrece como servicio en red, el codigo derivado debe publicarse bajo la misma licencia. Es una restriccion relevante para uso comercial propietario.
- No se deben usar las variantes TFLite de cuantizacion completa (full-integer): producen mAP 0,0000 por el conflicto de escalas entre coordenadas y puntuaciones.
- El preprocesamiento debe coincidir exactamente con el de entrenamiento (relleno gris 114, BGR a RGB, division por 255); cualquier desviacion degrada las detecciones.
- La NMS no esta embebida y debe aplicarse en el dispositivo con IoU 0,7; olvidarla produce cajas duplicadas.
- No hay datos publicados sobre sesgos, idiomas ni rendimiento en dominios distintos al de los canales de Davao City; la generalizacion a otros entornos no esta validada.
- Los ejemplos mostrados son seleccionados y no representativos; el autor recomienda leer el recuento de campo completo antes de juzgar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WenDEVLIFE/canalguard-ai
- Repositorio del proyecto con protocolo de captura de fotos (docs/PHOTO_CAPTURE.md): no disponible como URL directa en la informacion proporcionada
- Ultralytics YOLO11: no disponible como URL directa en la informacion proporcionada
- LiteRT (Google AI Edge): no disponible como URL directa en la informacion proporcionada
