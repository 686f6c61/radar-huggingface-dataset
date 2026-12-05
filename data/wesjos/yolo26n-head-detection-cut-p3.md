# wesjos/YOLO26n-head-detection-cut-P3

## Resumen

YOLO26n-head-detection-cut-P3 es un modelo de deteccion de objetos de clase unica orientado a la deteccion de rostros, desarrollado por el usuario wesjos y publicado en Hugging Face. Se construye a partir de la arquitectura Ultralytics YOLO26n, pero con una modificacion estructural clave: se elimina la rama de deteccion P3 (la de mayor resolucion, especializada en objetos pequenos), conservando unicamente las ramas P4 y P5, que trabajan con objetos de tamano medio y grande. El resultado es un detector mas ligero y rapido, con una entrada fija de 320x320 pixeles, pensado para escenarios donde los rostros ocupan al menos un 2% del encuadre.

El modelo es relevante por su enfoque de compromiso entre coste computacional y precision en un rango de tamanos concreto. Frente al YOLO26n estandar, eliminar la rama P3 completa reduce el coste en GFLOPs en torno a un 17,5% (de 1,450 a 1,196 GFLOPs a 320), a cambio de renunciar a la deteccion de rostros muy pequenos. Esto lo hace adecuado para videoconferencia, control de acceso de corto alcance o camaras frontales de movil, y no para vigilancia de largo alcance o multitudes densas vistas desde el aire.

La clase almacenada en los pesos se denomina `head`, heredada del dataset de entrenamiento, aunque las cajas cubren la region facial. El modelo se distribuye con pesos en formato PyTorch y ONNX, licencia AGPL-3.0 y pipeline de object-detection. El repositorio tiene un tamano declarado de 0,0 GB y registra 287 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n (detector de una etapa), con rama de deteccion P3 eliminada; solo P4 y P5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 320x320) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26n, un detector de objetos de una etapa basado en red neuronal convolucional con backbone multiescala y cabezas de deteccion sobre mapas de caracteristicas P3, P4 y P5. La innovacion principal es la eliminacion completa de la rama P3: no solo se suprime la cabeza de deteccion, sino todo el camino que conduce a ella (upsample, concatenacion y convoluciones). Segun la model card, eliminar solo la cabeza ahorra alrededor de un 2,5% de computo (de 1,450 a 1,414 GFLOPs a 320), mientras que eliminar la rama completa ahorra un 17,5% (de 1,450 a 1,196 GFLOPs). Tras la fusion de BatchNorm, la comparacion arroja un 1,2% y un 17,5% respectivamente.

El entrenamiento se realizo sobre el conjunto completo de anotaciones, sin descartar ninguna caja delimitadora, a una resolucion fija de 320x320. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un detector de vision). La clase unica almacenada es `head`, aunque las cajas cubren la region facial. El modelo incluye una etapa de post-procesado NMS (non-maximum suppression) necesaria para eliminar cajas solapadas sobre el mismo rostro; la salida ONNX en crudo debe pasar por este paso para evitar multiples detecciones por cara.

## Capacidades

- Deteccion de rostros de clase unica: devuelve una caja delimitadora y una puntuacion de confianza por cada rostro detectado.
- Entrada fija de 320x320 pixeles; cambiar la resolucion degrada gravemente la precision (la mAP50-95 cae de 0,930 a 0,686 al pasar a 640).
- Orientado a objetivos de tamano medio y grande: rostros que ocupan un 2% o mas del encuadre.
- Inferencia en tiempo real gracias a la reduccion de computo por la eliminacion de la rama P3.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente perceptivo).
- No dispone de capacidades multilingues ni de generacion de texto.
- No incluye modo thinking, vision multimodal, audio ni funciones generativas.

## Casos de uso

- Videoconferencia: el modelo detecta rostros que ocupan una fraccion relevante del encuadre, adecuado para encuadre automatico, difuminado de fondo o seguimiento del hablante en tiempo real gracias a su bajo coste computacional.
- Control de acceso de corto alcance: en camaras situadas a pocos metros del usuario, los rostros superan el 2% del encuadre, por lo que el modelo ofrece detecciones fiables para activar flujos de autenticacion.
- Camaras frontales de movil: la entrada de 320x320 y la reduccion de GFLOPs permiten ejecucion en dispositivos con recursos limitados para tareas de deteccion facial en captura de selfies o desbloqueo.
- Analisis de fotogramas de directos y streaming: el modelo procesa frames individuales con baja latencia, util para contar o localizar rostros en emisiones en vivo donde las caras son grandes.
- Preprocesado para pipelines de reconocimiento facial: las cajas generadas sirven como recorte previo antes de un modelo de identificacion, reduciendo el area a procesar.
- Moderacion de contenido en imagenes de primer plano: deteccion de rostros presentes en imagenes subidas por usuarios donde la cara ocupa una porcion significativa del frame.
- Automatizacion de recorte y encuadre en edicion de video: localizacion de rostros para reencuadre automatico en planos medios y primeros planos.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento propios del modelo, aunque no una tabla comparativa completa con otros modelos. Los datos disponibles son:

| Metrica | Valor |
|---|---|
| mAP50-95 a 320 (resolucion de entrenamiento) | 0,930 |
| mAP50-95 a 640 | 0,686 |
| GFLOPs a 320 (rama P3 eliminada) | 1,196 |
| GFLOPs a 320 (YOLO26n estandar) | 1,450 |
| Reduccion de computo vs. estandar | 17,5% |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un detector de vision. Tampoco se detallan metricas de precision y recall por bucket de tamano (tiny, mid, large) mas alla de la definicion de los umbrales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (variante n, la mas pequena de YOLO26) y la entrada de 320x320, la huella de memoria es reducida y cabe en GPUs de gama baja.
- GPU recomendadas: no especificadas en la model card; por el perfil del modelo, GPUs consumer como RTX 3060, RTX 4060 o superiores son suficientes, y tambien es viable en CPU (la demo se ejecuto en CPU con ultralytics 8.4.211).
- Cabe en GPU consumer: si, por el bajo coste computacional (1,196 GFLOPs a 320).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime; la model card menciona `pip install ultralytics onnxruntime opencv-python`.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card menciona mediciones en ms/imagen por tamano de batch (b1, b8, b32, b64) pero no incluye los valores en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50-95 | GFLOPs | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26n-head-detection-cut-P3 | no disponible | 320x320 fija | 0,930 (a 320) | 1,196 | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO26n estandar | no disponible | configurable | no disponible | 1,450 (a 320) | AGPL-3.0 | Ultralytics |
| Otros detectores faciales de una etapa | no disponible | variable | no disponible | no disponible | variable | variable |

La comparacion cuantitativa con alternativas de deteccion facial especifica no esta disponible en la informacion proporcionada. El unico contraste documentado es frente al YOLO26n estandar, del que se diferencia por la eliminacion de la rama P3 y la consiguiente reduccion de computo.

## Limitaciones y advertencias

- No detecta rostros muy pequenos: los objetivos por debajo del 2% del encuadre (menos de 45x45 px a 320) quedan fuera del rango de diseno; no es apto para vigilancia de largo alcance, multitudes densas desde el aire ni miniaturas de fotos de carnet.
- La resolucion de entrada debe ser 320x320; usar 640 degrada la mAP50-95 de 0,930 a 0,686.
- La salida ONNX en crudo requiere post-procesado NMS; sin el, un mismo rostro genera multiples cajas.
- La clase almacenada se llama `head` aunque las cajas cubren la region facial, lo que puede confundir en integraciones.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede restringir el uso comercial propietario; conviene revisar las condiciones antes de desplegar en produccion.
- No se documentan sesgos conocidos, riesgos de alucinacion (no aplica a un detector) ni limitaciones de idioma (no aplica).
- No se dispone de informacion sobre el dataset de entrenamiento, su composicion ni posibles sesgos demograficos, lo que limita la evaluacion de equidad.
- El modelo esta pensado para rostros en primer plano; su uso en escenarios fuera de ese rango dara lugar a falsos negativos.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/YOLO26n-head-detection-cut-P3
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
