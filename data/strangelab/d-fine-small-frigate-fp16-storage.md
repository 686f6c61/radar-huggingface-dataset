# strangelab/d-fine-small-frigate-fp16-storage

## Resumen

D-FINE Small for Frigate es una conversión de almacenamiento del detector de objetos D-FINE Small en formato ONNX, publicada por el usuario strangelab. No se trata de un modelo entrenado desde cero, sino de una derivación del grafo `dfine_s_obj2coco.onnx` de bukuroo/D-FINE-ONNX, que a su vez implementa la arquitectura D-FINE de Peterande y colaboradores. La modificación consiste en almacenar los pesos finitos de gran tamaño en float16 y convertirlos a float32 antes de sus operadores originales, reduciendo el fichero de 41,75 MB a 21,30 MB.

El propósito es práctico: sustituir el grafo de D-FINE Small en una instalación de Frigate, el sistema de videovigilancia con detección de objetos por IA, manteniendo las entradas estándar de 640 × 640 y el posprocesamiento nativo de Frigate. La relevancia es acotada: el beneficio medido es exclusivamente el tamaño del fichero, no se ha evaluado el rendimiento, la memoria pico ni el throughput, y el autor recomienda usar el grafo original float32 si se requiere el comportamiento exacto del detector.

El modelo no incluye información sobre idiomas, parámetros totales ni longitud de contexto, ya que es un detector de objetos y no un modelo generativo de lenguaje. La licencia es Apache-2.0, tanto para los pesos originales como para esta derivación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE Small (detector de objetos, familia DETR con refinamiento iterativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no generativo) |
| Tipos de cuantizacion | almacenamiento float16 con cast a float32 en los operadores; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fichero `dfine-s-frigate-fp16-storage.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es D-FINE Small, un detector de objetos de la familia DETR que emplea refinamiento iterativo de las predicciones. El modelo original fue entrenado sobre el dataset COCO (80 clases) y exportado a ONNX por bukuroo. Esta derivación no reentrena ni modifica los pesos: aplica una transformación de almacenamiento que guarda los pesos finitos grandes en float16 e inserta operadores de cast a float32 antes de los operadores originales que los consumen.

La innovación técnica de esta ficha es únicamente esa conversión de almacenamiento. No hay datos sobre número de tokens de entrenamiento, composición del dataset más allá de COCO, ni procesos de RLHF o DPO, porque se trata de un detector y no de un modelo de lenguaje. El autor documenta que el grafo mantiene las entradas estándar de 640 × 640, el formato NCHW, RGB y el posprocesamiento estándar de Frigate, con un labelmap COCO de 80 clases.

## Capacidades

- Detección de objetos en imágenes con 80 clases del dataset COCO.
- Entrada de imagen de 640 × 640 píxeles en formato NCHW, RGB, dtype float.
- Integración directa con el detector ONNX de Frigate mediante configuración YAML.
- Compatibilidad con el posprocesamiento nativo de Frigate para el tipo de modelo `dfine`.
- Ejecución en CPU (el autor documenta el detector ONNX en CPU).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo generativo.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Videovigilancia con Frigate en hardware limitado: el fichero de 21,30 MB reduce el espacio en disco y la huella de almacenamiento del directorio `/config/model_cache` frente al grafo original de 41,75 MB, manteniendo el mismo pipeline de detección.
- Despliegue en dispositivos de borde con almacenamiento restringido: al almacenar los pesos en float16 y convertirlos a float32 en tiempo de ejecución, el modelo ocupa aproximadamente la mitad en disco, lo que facilita su distribución en equipos con poca capacidad de almacenamiento.
- Sustitución directa en instalaciones existentes de Frigate: basta con descargar el fichero y apuntar `model.path` a él, sin cambiar el resto de la configuración del detector ONNX ni el labelmap.
- Pruebas de integración en contenedores Linux: el autor verificó la carga del grafo en el contenedor estándar de Frigate 0.18.3, por lo que sirve para validar pipelines de detección en ese entorno.
- Detección de objetos en vídeo de cámara fija: el autor probó el modelo sobre fotogramas de un clip de OpenCV con cámara fija, un escenario típico de vigilancia con fondo estable.
- Prototipado y evaluación de detectores D-FINE en CPU: al ser un grafo ONNX autocontenido, permite experimentar con D-FINE Small sin necesidad de GPU ni de infraestructura de entrenamiento.
- Distribución de modelos en entornos con ancho de banda limitado: el menor tamaño del fichero reduce el coste de descarga en despliegues remotos o flotas de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (mAP, latencia, throughput) en la información disponible. El autor sí documenta una verificación de equivalencia funcional frente al grafo original:

| Prueba | Resultado |
|---|---|
| Imágenes de validación COCO (20 imágenes) | 134 detecciones en ambos grafos; clases y recuentos coincidentes en todas las imágenes |
| IoU de cajas correspondientes (COCO) | mínimo 0,98 |
| Diferencia máxima de score (COCO) | 0,00182 |
| Carga en contenedor Frigate 0.18.3 Linux | ambos grafos cargan y devuelven las mismas 20 clases de detección en un ejemplo real |
| Replay CPU con 20 fotogramas de clip OpenCV (3 s de separación) | 18 fotogramas dentro de tolerancia; 1 fotograma con detección extra a score 0,4011 (umbral 0,40); 1 fotograma con caja pequeña por debajo de IoU 0,98 y cambio de score de 0,0149 |
| Recuento total en el replay | original 222 detecciones; grafo compacto 223 detecciones |

El autor indica explícitamente que el beneficio medido es el tamaño del fichero y que el seguimiento completo de cámara, la precisión etiquetada, la memoria pico y el throughput quedan sin medir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor solo documenta ejecución en CPU mediante el detector ONNX de Frigate.
- GPU recomendadas: no disponible; no se han publicado pruebas en GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: detector ONNX de Frigate (versión 0.18.3 verificada en contenedor Linux), con configuración YAML que apunta a `/config/model_cache/dfine-s-frigate-fp16-storage.onnx`.
- Latencia y throughput: no medidos según el autor.
- Memoria pico: no medida según el autor.
- Almacenamiento: 21,30 MB para el fichero ONNX compacto frente a 41,75 MB del grafo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/d-fine-small-frigate-fp16-storage | no disponible | no aplica | ONNX (21,30 MB) | apache-2.0 | Hugging Face |
| bukuroo/D-FINE-ONNX (grafo original) | no disponible | no aplica | ONNX (41,75 MB) | apache-2.0 | Hugging Face |
| D-FINE de Peterande (repositorio original) | no disponible | no aplica | PyTorch / varios | Apache-2.0 según el autor | GitHub |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El beneficio medido es únicamente el tamaño del fichero; no se ha evaluado el rendimiento, la memoria pico ni el throughput.
- En el replay con clip de cámara fija, un fotograma produjo una detección extra con score 0,4011, justo por encima del umbral de 0,40, y otro fotograma tuvo una caja pequeña con IoU por debajo de 0,98 y un cambio de score de 0,0149.
- El autor recomienda usar el grafo original float32 si se requiere el comportamiento exacto del detector en producción.
- Las pruebas cubren solo el detector ONNX en CPU; no hay validación en GPU ni con seguimiento completo de cámara.
- No se documentan sesgos específicos del modelo, pero al entrenarse sobre COCO hereda las limitaciones de clases y distribución de ese dataset.
- Riesgo de alucinación no aplica al no ser un modelo generativo; el riesgo equivalente es la detección falsa o la omisión, documentado parcialmente en las pruebas del autor.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.
- No se dispone de información sobre idiomas ni sobre parámetros totales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/d-fine-small-frigate-fp16-storage
- Modelo base en Hugging Face: https://huggingface.co/bukuroo/D-FINE-ONNX
- Revisión concreta del modelo base: https://huggingface.co/bukuroo/D-FINE-ONNX/tree/d102939df7f0d72e2796e25c40a530f79a4e4fcc
- Repositorio D-FINE original: https://github.com/Peterande/D-FINE
- Clip de ejemplo OpenCV usado en la verificación: https://github.com/opencv/opencv/blob/5728f796f6860246134066b4338c31c612adde77/samples/data/vtest.avi
