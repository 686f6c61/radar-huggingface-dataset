# sqlreport/yolo26n

## Resumen

yolo26n es un modelo de deteccion de objetos de la familia YOLO26 en su variante "nano", publicado por el usuario sqlreport en Hugging Face. Se distribuye como exportacion ONNX y pesos PyTorch, y esta pensado para inferencia de deteccion de objetos en tiempo real con un coste computacional reducido. La model card es minima y no aporta informacion sobre el entrenamiento, el dataset ni los resultados de benchmarks.

El repositorio se apoya en la libreria Ultralytics y en la licencia AGPL-3.0 por defecto de dicha libreria. No se especifican idiomas soportados, numero de parametros ni longitud de contexto, ya que se trata de un modelo de vision por computador y no de un modelo de lenguaje. La relevancia actual radica en su formato ONNX, que facilita el despliegue en entornos de produccion independientes del framework de entrenamiento.

La informacion disponible es muy escasa: la model card solo describe los ficheros incluidos y un ejemplo de uso basico con la API de Ultralytics. Cualquier dato tecnico adicional debe considerarse no disponible a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia YOLO26, variante nano; deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX y pesos PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica a la tarea de deteccion) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`yolo26n.onnx`) y PyTorch (`yolo26n.pt`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la informacion proporcionada. Por la nomenclatura y la libreria declarada (`ultralytics`), se trata de un detector de objetos de la familia YOLO en su variante nano, orientado a inferencia de baja latencia. No se documentan el numero de capas, el backbone, la cabeza de deteccion ni innovaciones tecnicas concretas.

Tampoco se especifican los datos de entrenamiento: ni el numero de imagenes, ni la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino. No hay informacion sobre el proceso de exportacion a ONNX (opset, simplificacion, soporte de operadores) mas alla de la existencia del fichero.

## Capacidades

- Deteccion de objetos en imagenes, segun el pipeline declarado (`object-detection`).
- Inferencia a traves de la API de Ultralytics cargando el fichero ONNX o los pesos PyTorch.
- Ejecucion en entornos que admiten ONNX Runtime, lo que permite desacoplar la inferencia del framework de entrenamiento.
- No se documentan capacidades de segmentacion, pose, clasificacion, seguimiento multiobjeto ni deteccion en video.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, al no ser un modelo de lenguaje.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision-language, audio).

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de vision artificial: el modelo se carga con `YOLO("yolo26n.onnx")` y se ejecuta sobre imagenes o frames, aprovechando la variante nano para minimizar la latencia.
- Despliegue en produccion con ONNX Runtime: al distribuirse en ONNX, puede integrarse en servicios escritos en C++, C# o Java sin depender de PyTorch, lo que simplifica el empaquetado en contenedores.
- Prototipado rapido de pipelines de deteccion: la API de Ultralytics permite validar un detector en pocas lineas antes de invertir en un modelo mayor de la misma familia.
- Preprocesado en sistemas de videovigilancia o analitica de imagenes: un detector nano es adecuado para filtrar regiones de interes antes de aplicar modelos mas costosos.
- Integracion en dispositivos de borde o CPU: el formato ONNX y el tamano reducido de la variante nano facilitan la ejecucion en hardware sin GPU dedicada, aunque no se documentan cifras de latencia.
- Educacion y experimentacion: sirve como ejemplo minimo de exportacion ONNX de un detector YOLO y de su consumo desde la libreria Ultralytics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser una variante nano y distribuirse en ONNX, se espera un consumo bajo, pero no se documentan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; por la variante nano es plausible, pero no se aportan datos.
- Opciones de despliegue: Ultralytics (carga directa del `.pt` o `.onnx`), ONNX Runtime. No se documenta soporte explicito para TensorRT, OpenVINO, vLLM, llama.cpp ni TGI (estos dos ultimos no aplican a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de la familia YOLO26 ni de alternativas comparables (por ejemplo, otras variantes nano de detectores YOLO) con los que establecer una comparacion de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card es minima: no hay informacion sobre el dataset de entrenamiento, el rendimiento esperado ni las clases detectadas, lo que impide evaluar su idoneidad para un dominio concreto.
- No se documentan sesgos conocidos; al no conocerse la composicion del dataset, no puede descartarse un sesgo de dominio.
- Riesgo de falsos positivos y negativos inherente a cualquier detector de objetos; no se aportan metricas (mAP, precision, recall) para cuantificarlo.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente modificado. Es una restriccion relevante para uso comercial propietario.
- El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que los ficheros de pesos pueden no estar realmente alojados o que la informacion de tamano es incompleta; conviene verificar la integridad de los artefactos antes de usarlos en produccion.
- No se especifica la version de opset de ONNX ni la compatibilidad con versiones concretas de ONNX Runtime.
- El modelo pertenece a una supuesta generacion "YOLO26" de la que no se aporta documentacion oficial en la informacion disponible; la trazabilidad respecto a los pesos originales de Ultralytics no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sqlreport/yolo26n
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
