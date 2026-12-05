# wesjos/YOLO26n-face-detection-cut-P3

## Resumen

YOLO26n-face-detection-cut-P3 es un modelo de deteccion de objetos de clase unica especializado en rostros, publicado por el usuario wesjos en Hugging Face. Se construye a partir de la arquitectura Ultralytics YOLO26n, de la que se ha eliminado la rama de deteccion P3 (la de mayor resolucion, sensible a objetos pequenos), conservando unicamente las ramas P4 y P5, orientadas a objetivos de tamano medio y grande. El resultado es un detector mas ligero y rapido, con una resolucion de entrada fija de 320x320 pixeles.

El modelo resuelve el problema de la deteccion de caras en escenarios de primer plano, donde el rostro ocupa al menos un 2% del encuadre: videoconferencia, control de acceso de corta distancia, fotogramas de directos y camaras frontales de movil. La eliminacion completa de la rama P3 reduce el coste computacional en un 17,5% (de 1,450 a 1,196 GFLOPs a 320x320), lo que lo hace atractivo para inferencia en tiempo real sobre CPU o GPUs de gama baja.

La clase almacenada en los pesos se denomina `head`, heredada del conjunto de datos de entrenamiento, aunque las cajas cubren la region facial. El modelo se distribuye como pesos PyTorch y ONNX bajo licencia AGPL-3.0, con 287 descargas registradas en el momento de la consulta y sin likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n con rama de deteccion P3 eliminada (solo P4 y P5) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX |
| Resolucion de entrada | 320x320 fija |
| Clases | 1 (`head`, que corresponde a la region facial) |
| GFLOPs a 320x320 | 1,196 (frente a 1,450 del YOLO26n estandar) |
| mAP50-95 | 0,930 |
| mAP50-95 a 640x640 | 0,686 (degradacion severa fuera de la resolucion de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de YOLO26n, la variante mas pequena de la familia YOLO26 de Ultralytics, y aplica una modificacion estructural: la eliminacion completa de la ruta que conduce a la rama P3, incluyendo el upsample, la concatenacion y las convoluciones asociadas, no solo la cabeza de deteccion. Esta decision reduce el coste de 1,450 a 1,196 GFLOPs a 320x320 (un 17,5% menos), y tras la fusion de capas BatchNorm la comparacion arroja la misma reduccion del 17,5%. Eliminar solo la cabeza habria ahorrado apenas un 2,5% (1,414 GFLOPs) o un 1,2% tras la fusion BN.

El entrenamiento se realizo sobre el conjunto completo de anotaciones, sin descartar ninguna caja delimitadora, segun indica el autor. No se especifican en la informacion disponible el numero de imagenes, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos, RLHF o ajuste fino adicional. La resolucion de entrenamiento es de 320x320, y el autor advierte que cambiarla a 640 degrada la precision de forma notable (mAP50-95 cae de 0,930 a 0,686). El modelo se distribuye con la clase fijada a `{0: 'head'}`.

## Capacidades

- Deteccion de rostros de clase unica con salida de una caja delimitadora y una puntuacion de confianza por cara.
- Orientado a objetivos de tamano medio y grande: el autor define como adecuados los rostros que ocupan un 2% o mas del encuadre (bucket "mid" 2-10% y "large" >10%).
- Inferencia en tiempo real gracias a la reduccion de computo por la eliminacion de P3.
- Ejecucion en CPU con `ultralytics 8.4.211` y ONNX Runtime, segun los ejemplos de la model card.
- Soporte de procesamiento por lotes (b1, b8, b32, b64) para reducir la latencia media por imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Videoconferencia y reunion virtual: el modelo detecta la cara del participante en cada fotograma con entrada 320x320, adecuado para encuadres de primer plano donde el rostro supera el 2% de la imagen, y con coste reducido para ejecucion en tiempo real sobre CPU.
- Control de acceso de corta distancia: en una camara frontal a pocos metros, el rostro ocupa una fraccion grande del encuadre (bucket "large" >10%), justo el regimen para el que se entreno el modelo; la salida de caja y confianza permite disparar el reconocimiento posterior.
- Fotogramas de directos y streaming: al ejecutarse en lotes (b8, b32, b64) reduce la latencia media por imagen, util para procesar secuencias de video en directo con caras en primer plano.
- Camara frontal de movil: la resolucion fija de 320x320 y la eliminacion de P3 encajan con el presupuesto computacional de un dispositivo movil, siempre que el rostro ocupe una porcion significativa del encuadre.
- Preprocesado para pipelines de reconocimiento facial: el detector recorta la region de la cara (clase `head`) antes de pasarla a un modelo de identificacion, evitando el coste de un detector de proposito general.
- Filtrado y anotacion de datasets: el modelo puede generar cajas candidatas sobre imagenes ya capturadas para revision humana, con la advertencia de que no detecta rostros por debajo del 2% del encuadre.
- No es adecuado para vigilancia de largo alcance, multitudes densas vistas desde el aire ni miniaturas de fotos de carnet, segun advierte el propio autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50-95 (resolucion 320x320) | 0,930 |
| mAP50-95 (resolucion 640x640) | 0,686 |
| GFLOPs a 320x320 | 1,196 |
| GFLOPs a 320x320 (YOLO26n estandar, referencia) | 1,450 |
| Reduccion de computo por eliminacion de P3 | 17,5% |

No se han publicado en la informacion disponible resultados de mAP50, precision, recall ni desglose por buckets de tamano (tiny/mid/large) mas alla de los valores citados. Tampoco se aportan cifras de latencia o throughput absolutas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del repositorio (0,0 GB) y la naturaleza del modelo (YOLO26n, la variante nano), el consumo es muy bajo, pero no se documenta una cifra concreta.
- GPU recomendadas: no especificadas; el autor demuestra inferencia en CPU con Ultralytics 8.4.211. Cualquier GPU consumer moderna (por ejemplo, RTX 4090) deberia ejecutarlo con holgura, aunque no se aportan mediciones.
- Cabe en GPU consumer: si, segun la model card, que ejecuta las demos en CPU.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime, OpenCV para preprocesado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no se publican cifras absolutas de ms/imagen; solo se indica que el procesamiento por lotes (b1 a b64) reduce la latencia media por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-face-detection-cut-P3 | no disponible | 320x320 fija | 0,930 | AGPL-3.0 | Hugging Face |
| YOLO26n estandar (referencia del autor) | no disponible | configurable | no disponible | AGPL-3.0 | Ultralytics |
| Detectores faciales de proposito general | no disponible | variable | no disponible | variable | no disponible |

La informacion proporcionada no incluye comparaciones con otros detectores faciales (por ejemplo, RetinaFace, MTCNN o variantes YOLO especificas de caras), por lo que no es posible establecer una comparativa cuantitativa mas alla de la referencia al YOLO26n estandar en GFLOPs.

## Limitaciones y advertencias

- No detecta rostros que ocupan menos del 2% del encuadre (bucket "tiny"), por lo que no sirve para vigilancia de largo alcance, multitudes densas ni miniaturas de fotos.
- La resolucion de entrada debe ser 320x320; cambiarla a 640 degrada el mAP50-95 de 0,930 a 0,686.
- La salida ONNX en bruto requiere NMS (non-maximum suppression); sin este paso, una sola cara genera multiples cajas solapadas.
- La clase almacenada se llama `head`, lo que puede confundir en integraciones que esperen una etiqueta `face`.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede restringir el uso comercial en productos propietarios; conviene revisar con atencion antes de desplegar en produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplica a un detector) ni limitaciones idiomaticas, pero la ausencia de datos sobre la composicion del dataset impide evaluar sesgos demograficos en la deteccion.
- El autor no publica metricas de precision y recall por separado ni desglose por buckets, lo que limita la evaluacion fina del comportamiento en produccion.
- No se aportan datos de latencia absoluta ni de consumo de VRAM, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/YOLO26n-face-detection-cut-P3
- Ultralytics (libreria y documentacion de YOLO26): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos mas alla de los enlaces anteriores.
