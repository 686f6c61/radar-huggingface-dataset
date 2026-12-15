# ThyaTechnology/yolo26-coco

## Resumen

YOLO26n para deteccion de objetos COCO es un export en formato ONNX del modelo Ultralytics YOLO26 en su variante nano (n), redistribuido por ThyaTechnology como copia sin modificar del export publicado por unileon-robotics. El modelo realiza deteccion de objetos sobre las 80 clases del conjunto COCO con una salida de 84 canales (4 coordenadas de caja mas 80 puntuaciones de clase) y una resolucion de entrada fija de 640x640 pixeles.

El export es dinamico en FP32 con opset 12 de ONNX y esta pensado para ejecutarse en ONNX Runtime Web en el navegador, como demuestra la demo movil de Thya. No es un modelo de lenguaje ni un modelo generativo: es un detector de objetos convolucional de proposito general, con vocabulario fijo de 80 clases y sin capacidades de texto, razonamiento ni agente.

Su relevancia actual es limitada: se trata de una copia de terceros con cero descargas y cero likes en el momento de la consulta, y su valor practico depende enteramente del modelo upstream Ultralytics YOLO26 y de su export ONNX. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics); variante nano (n) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); entrada fija 640x640 |
| Tipos de cuantizacion | export FP32; no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | no aplica (deteccion de objetos; clases COCO en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 12, export dinamico FP32) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 de Ultralytics, un detector de objetos de una etapa basado en red convolucional (CNN) con backbone y cabeza de deteccion. La variante nano (n) es la de menor coste computacional de la familia. La informacion disponible no detalla la composicion exacta de capas, el numero de parametros ni los datos de entrenamiento empleados por Ultralytics.

El export ONNX tiene entrada `images` con forma `[1, 3, 640, 640]` en RGB normalizado entre 0 y 1, y salida `output0` con forma `[1, 84, 8400]`. Cada una de las 8400 propuestas contiene centro x, centro y, ancho, alto y 80 puntuaciones de clase COCO. El export no incluye non-maximum suppression (NMS), por lo que la aplicacion consumidora debe aplicarla. El preprocesado de referencia centra la imagen redimensionada en un lienzo negro de 640x640 preservando la relacion de aspecto. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al no ser un modelo de lenguaje.

## Capacidades

- Deteccion de objetos sobre las 80 clases del conjunto COCO (persona, vehiculo, animal, mobiliario, etc.).
- Salida de cajas delimitadoras (centro x, centro y, ancho, alto) y 80 puntuaciones de clase por propuesta.
- Inferencia en navegador mediante ONNX Runtime Web (demo movil de Thya).
- Export dinamico en FP32 compatible con ONNX Runtime.
- No soporta tool calling, function calling ni agentes.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta vision generativa, audio ni modo de pensamiento.
- No es multilingue: el vocabulario de clases es fijo y en ingles.

## Casos de uso

- Deteccion de personas y objetos en aplicaciones web moviles: el export ONNX con ONNX Runtime Web permite ejecutar inferencia en el navegador del cliente sin backend, usando la entrada 640x640 y aplicando NMS en la app.
- Moderacion de imagenes en tiempo real: al detectar clases COCO como persona o ciertos objetos, puede alimentar filtros de contenido en plataformas de subida de imagenes.
- Analisis de aforo y conteo de personas: la clase persona del vocabulario COCO permite contar individuos en escenas controladas, siempre que la oclusion sea moderada.
- Inventario y logistica en interiores: deteccion de clases como silla, mesa, botella o portatil para tareas de reconocimiento de objetos en almacenes o aulas.
- Sistemas de vigilancia y seguridad perimetral: deteccion de vehiculos, personas y animales en camaras fijas, con la advertencia de que objetos pequenos o parcialmente ocultos pueden no detectarse.
- Prototipado rapido de pipelines de vision: al ser un export ONNX ligero, sirve como linea base para comparar con detectores propios antes de invertir en entrenamiento.
- Automatizacion de tareas de etiquetado asistido: usar las detecciones como preanotaciones para revisar manualmente y acelerar la creacion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un export FP32 de variante nano, el consumo es bajo, pero no se cifra.
- GPU recomendadas: no disponible; el export esta pensado para ONNX Runtime Web, por lo que puede ejecutarse en CPU y GPU del navegador.
- Cabe en consumer GPU: si, al tratarse de un export ONNX de variante nano en FP32, aunque no se documenta el modelo de GPU concreto.
- Opciones de despliegue: ONNX Runtime Web (demo de Thya), ONNX Runtime en servidor, y en general cualquier runtime compatible con ONNX opset 12.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThyaTechnology/yolo26-coco (este) | no disponible | entrada 640x640 | AGPL-3.0 | Hugging Face, 0 descargas |
| Ultralytics/YOLO26 (upstream) | no disponible | no disponible | AGPL-3.0 | Hugging Face (Ultralytics) |
| unileon-robotics/YOLO26-ONNX | no disponible | no disponible | AGPL-3.0 | Hugging Face (unileon-robotics) |
| YOLOv8n (Ultralytics) | no disponible | no disponible | AGPL-3.0 | Hugging Face / GitHub |

La comparativa se limita a los modelos referenciados en la propia model card (upstream Ultralytics y export de unileon-robotics); no se dispone de datos de rendimiento ni de parametros para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el conjunto COCO tiene una distribucion de clases desequilibrada que puede sesgar la deteccion hacia clases frecuentes.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en detecciones.
- Limitaciones de contexto o idioma: vocabulario fijo de 80 clases COCO en ingles; no detecta clases fuera de ese conjunto. La model card advierte que objetos pequenos o parcialmente ocultos pueden no detectarse.
- Restricciones de licencia: AGPL-3.0 impone obligaciones copyleft; el uso comercial en servicios en red requiere cumplir con la licencia AGPL, lo que puede obligar a liberar el codigo fuente del servicio.
- Caveat de produccion: el export no incluye NMS, por lo que la aplicacion debe implementarla; el preprocesado (redimensionado con relacion de aspecto preservada sobre lienzo negro 640x640) debe replicarse exactamente.
- El repositorio es una copia sin modificar de un export de terceros; su mantenimiento y soporte no estan garantizados.
- La fecha de creacion y actualizacion del repositorio es 2026-12-14, posterior a la fecha actual de referencia habitual, lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolo26-coco
- Demo movil de Thya: https://demo.thya-technology.com/mobile/
- Export ONNX de origen (unileon-robotics): https://huggingface.co/unileon-robotics/YOLO26-ONNX/blob/e046fc5125ee6b579f1801f0b6df68a60b949c42/dynamic/yolo26n.onnx
- Modelo upstream Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Codigo fuente Ultralytics: https://github.com/ultralytics/ultralytics
- Instrucciones de export: https://docs.ultralytics.com/modes/export/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
