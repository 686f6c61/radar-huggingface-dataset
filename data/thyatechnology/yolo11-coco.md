# ThyaTechnology/yolo11-coco

## Resumen

YOLO11n for COCO object detection es un modelo de deteccion de objetos en formato ONNX exportado a partir de Ultralytics YOLO11, la version nano de la familia YOLO11. Detecta las 80 clases del conjunto COCO y esta pensado para inferencia general de deteccion de objetos en aplicaciones web y moviles mediante ONNX Runtime Web. El repositorio ThyaTechnology/yolo11-coco es una copia sin modificaciones del export ONNX publicado por unileon-robotics.

El modelo emplea la arquitectura YOLO11 en su variante nano, con pesos exportados en FP32 dinamico y opset 12 de ONNX. La entrada esperada es un tensor de forma `[1, 3, 640, 640]` con valores RGB normalizados entre 0 y 1, y la salida `output0` tiene forma `[1, 84, 8400]`, donde cada propuesta contiene centro x, centro y, ancho, alto y 80 puntuaciones de clase COCO. Requiere aplicar supresion no maxima (NMS) en la aplicacion que lo consume.

Su relevancia radica en que ofrece un detector ligero y desplegable directamente en navegador o dispositivo movil sin dependencias de framework de aprendizaje profundo, lo que facilita prototipos de vision por computador en entornos web. La licencia AGPL-3.0 impone obligaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante nano, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (export dinamico ONNX); no se documentan otras |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 12, FP32 dinamico) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO11 en su variante nano, una red convolucional de una etapa que predice cajas delimitadoras y puntuaciones de clase directamente sobre una rejilla de caracteristicas. El export ONNX utiliza opset 12 y produce una salida unica `output0` de forma `[1, 84, 8400]` para una entrada de `[1, 3, 640, 640]`, lo que implica 8400 propuestas candidatas y 84 valores por propuesta (4 coordenadas de caja mas 80 clases COCO). La aplicacion consumidora debe aplicar NMS para filtrar las detecciones finales.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset mas alla del conjunto COCO de 80 clases, ni si se aplicaron tecnicas de ajuste fino o destilacion. El archivo es una copia sin cambios del export ONNX de unileon-robotics sobre el modelo Ultralytics YOLO11, con hash SHA-256 `b1a053916c9d667d05a53bfb43764a0aabb11dee20795af75b8ce408760685d3`.

## Capacidades

- Deteccion de objetos en imagenes para las 80 clases del conjunto COCO (vocabulario fijo).
- Inferencia en navegador mediante ONNX Runtime Web, segun el ejemplo de demo movil del autor.
- Procesamiento de imagenes redimensionadas a 640 x 640 con relleno negro para preservar la relacion de aspecto.
- Salida en formato de propuestas con coordenadas de caja y puntuaciones por clase, pensada para aplicar NMS en la aplicacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de segmentacion, pose, clasificacion ni vision-lenguaje en esta variante.

## Casos de uso

- Deteccion de objetos en aplicaciones web sin backend: el modelo ONNX puede cargarse con ONNX Runtime Web en el navegador y ejecutar inferencia local sobre imagenes del usuario, evitando enviar datos a un servidor y reduciendo latencia.
- Demo movil de vision por computador: tal como indica el autor, el archivo `yolo11n.onnx` se usa en la demo movil de Thya con entrada `[1, 3, 640, 640]` y salida `[1, 84, 8400]`, adecuada para prototipos en dispositivos con recursos limitados.
- Filtrado y moderacion de imagenes en pipelines ligeros: detectar personas, vehiculos o animales en imagenes subidas por usuarios como paso previo a revisiones automaticas, aplicando NMS para obtener las cajas finales.
- Analisis de inventario o conteo de objetos en escenas controladas: con las 80 clases COCO se pueden contar personas, coches, sillas, botellas u otros objetos en imagenes fijas, siempre que el tamano y la oclusion sean representativos.
- Prototipado rapido de sistemas de vigilancia o monitorizacion: integrar el ONNX en un servicio que procese fotogramas periodicamente y filtre detecciones por clase y confianza, usando NMS en la capa de aplicacion.
- Educacion y experimentacion en vision por computador: al ser un export ONNX ligero y bien documentado, sirve para ensenar el flujo completo de preprocesado (redimensionado con relleno, normalizacion RGB), inferencia y postprocesado con NMS.
- Integracion en aplicaciones de escritorio o edge con ONNX Runtime: el formato ONNX permite ejecutar el modelo en CPU o aceleradores compatibles sin depender de PyTorch, util en entornos con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un modelo nano en FP32 y con entrada de 640 x 640, el consumo es reducido, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en navegador con ONNX Runtime Web y en entornos edge, sin GPU dedicada obligatoria.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de la variante nano, pero no se documenta una lista concreta de GPU verificadas.
- Opciones de despliegue: ONNX Runtime Web (demo del autor), ONNX Runtime en general; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/yolo11-coco (este) | no disponible (variante nano) | Entrada 640 x 640, salida `[1, 84, 8400]` | Deteccion de objetos COCO (80 clases) | AGPL-3.0 | ONNX en Hugging Face |
| Ultralytics YOLO11 | no disponible en la informacion | no disponible | Deteccion de objetos | AGPL-3.0 | Repositorio Ultralytics |
| unileon-robotics/YOLO11-ONNX | no disponible en la informacion | Export ONNX dinamico | Deteccion de objetos | AGPL-3.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento ni de parametros exactos para establecer una comparativa cuantitativa con alternativas como YOLOv8, YOLOv10 u otros detectores ONNX; la informacion disponible solo identifica el linaje del modelo (export de Ultralytics YOLO11 via unileon-robotics).

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial y la distribucion de servicios basados en el modelo estan sujetos a obligaciones de copyleft; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- El modelo es una copia sin modificaciones de un export de terceros; el mantenimiento y la trazabilidad dependen de los repositorios originales.
- Vocabulario fijo de 80 clases COCO: no detecta clases fuera de ese conjunto.
- Los objetos pequenos o parcialmente ocultos pueden no detectarse, segun advierte el propio autor; se recomienda probar con imagenes representativas del caso de uso.
- Requiere aplicar NMS en la aplicacion consumidora; omitirla produce detecciones duplicadas.
- La entrada debe prepararse con redimensionado que preserve la relacion de aspecto y relleno negro hasta 640 x 640, con valores RGB normalizados entre 0 y 1; un preprocesado incorrecto degrada la deteccion.
- No se documentan sesgos especificos ni evaluaciones de robustez; al entrenarse sobre COCO, hereda los sesgos de ese conjunto.
- No se proporcionan datos de benchmarks, latencia ni consumo de recursos, lo que limita la evaluacion previa a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolo11-coco
- Export ONNX de origen (unileon-robotics): https://huggingface.co/unileon-robotics/YOLO11-ONNX/blob/0e2a3f195ae62a25bc038ee9665b8e4ac5b98793/dynamic/yolo11n.onnx
- Ultralytics YOLO11 en Hugging Face: https://huggingface.co/Ultralytics/YOLO11
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Instrucciones de export de Ultralytics: https://docs.ultralytics.com/modes/export/
- Demo movil de Thya: https://demo.thya-technology.com/mobile/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
