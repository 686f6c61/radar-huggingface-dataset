# square-zero-labs/metrika-face-detector-small

## Resumen

metrika-face-detector-small es un detector de rostros en formato ONNX publicado por square-zero-labs. Segun la model card, se trata de una copia sin modificaciones del modelo FaceDetector-small de Metrika Labs, identificado en el repositorio original por el commit 08308a2cf5c1d3e69ce206cebcfe2f99ff7a30f7. No es un modelo generativo ni un modelo de lenguaje: es un componente de vision por computador orientado a la deteccion de caras en imagenes.

El modelo se distribuye bajo licencia Apache 2.0 y en formato ONNX, lo que facilita su integracion en pipelines de inferencia con ONNX Runtime, tanto en CPU como en GPU, y su despliegue en entornos de produccion sin depender de frameworks de deep learning completos. El repositorio tiene un tamano de 0.0 GB declarado, sin descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: la model card apenas contiene una linea descriptiva y una referencia al repositorio original, sin especificaciones de arquitectura, entrenamiento, resolucion de entrada ni metricas. Cualquier evaluacion tecnica profunda requiere consultar la fuente original en Metrika Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de rostros; arquitectura no declarada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizacion INT8 posible via herramientas ONNX, no confirmada por el autor) |
| Idiomas soportados | no disponible (no aplica; tarea de vision independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card disponible. Al tratarse de un detector de rostros exportado a ONNX, es previsible que corresponda a una red convolucional o a un detector basado en anchor boxes o keypoints, pero el autor no especifica la familia arquitectonica, el numero de capas ni el tamano de la entrada.

Tampoco se documentan los datos de entrenamiento: no hay referencia al dataset utilizado, al numero de imagenes, a la resolucion de entrenamiento ni a si se aplicaron tecnicas de aumento de datos o destilacion. La model card indica explicitamente que el modelo es una copia sin modificaciones del original de Metrika Labs, por lo que cualquier detalle adicional debe buscarse en el repositorio de origen.

## Capacidades

- Deteccion de rostros en imagenes, segun la denominacion del modelo (face detector).
- Ejecucion mediante ONNX Runtime, lo que permite inferencia en CPU, GPU y aceleradores compatibles con el estandar ONNX.
- Integracion en pipelines de vision por computador sin dependencia de PyTorch o TensorFlow en tiempo de inferencia.
- No se documentan capacidades de reconocimiento facial, estimacion de pose, deteccion de landmarks ni analisis de atributos.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente.
- No es un modelo multilingue ni procesa texto.

## Casos de uso

- Preprocesado en pipelines de analitica de video: el modelo puede ejecutarse en cada fotograma para localizar rostros antes de etapas posteriores como seguimiento o desenfoque, gracias a su formato ONNX ligero.
- Anonimizacion de imagenes: deteccion de caras para aplicar desenfoque o pixelado automatico en fotografias antes de su publicacion, un flujo habitual en medios y organismos publicos.
- Control de aforo y presencia: conteo de personas en imagenes o streams mediante la deteccion de rostros, integrable en sistemas de videovigilancia con ONNX Runtime.
- Automatizacion de recorte y encuadre: deteccion del rostro para generar thumbnails o recortes centrados en la cara en aplicaciones de galeria y redes sociales.
- Etiquetado asistido de datasets: uso del detector para preanotar bounding boxes de caras en conjuntos de imagenes que luego se revisan manualmente.
- Filtrado previo en sistemas de autenticacion o verificacion: primera etapa que comprueba la presencia de un rostro antes de invocar un modelo mas costoso de reconocimiento o prueba de vida.
- Procesamiento en el borde: al ser un modelo ONNX pequeno (segun la denominacion "small"), es candidato para despliegue en dispositivos con recursos limitados, aunque no se confirman requisitos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0.0 GB y la model card no detalla el tamano real de los pesos.
- GPU recomendadas: no disponible; al ser un modelo ONNX de deteccion, es probable que funcione en GPU consumer, pero el autor no lo confirma.
- Compatibilidad con GPU consumer: no confirmada por el autor.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), y cualquier runtime compatible con ONNX como OpenVINO o TensorRT previa conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con otros detectores de rostros.

## Limitaciones y advertencias

- La model card es minima: no documenta arquitectura, datos de entrenamiento, resolucion de entrada ni metricas, lo que dificulta evaluar su idoneidad en produccion.
- Al ser una copia sin modificaciones de un modelo de terceros (Metrika Labs), la responsabilidad sobre el comportamiento del modelo recae en la fuente original; conviene revisar el LICENSE y NOTICE del repositorio de origen.
- No se documentan sesgos demograficos ni de otro tipo; los detectores de rostros suelen presentar diferencias de rendimiento segun iluminacion, pose, oclusion y caracteristicas demograficas, pero no hay datos publicados para este modelo concreto.
- Riesgo de falsos positivos y falsos negativos no cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- No apto para reconocimiento de identidad: la model card solo indica deteccion de rostros, no identificacion.
- El uso en videovigilancia o biometria puede estar sujeto a normativa especifica (RGPD, AI Act) que el integrador debe evaluar de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/square-zero-labs/metrika-face-detector-small
- Modelo original de Metrika Labs: https://huggingface.co/metrika-labs/FaceDetector-small/tree/08308a2cf5c1d3e69ce206cebcfe2f99ff7a30f7
