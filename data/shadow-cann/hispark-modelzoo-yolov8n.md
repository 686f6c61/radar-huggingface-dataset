# shadow-cann/hispark-modelzoo-yolov8n

## Resumen
`shadow-cann/hispark-modelzoo-yolov8n` es un espejo en Hugging Face del modelo de deteccion de objetos YOLOv8n que HiSilicon distribuye dentro de su HiSpark ModelZoo para plataformas con NPU y OpenHarmony. Se trata de la variante "n" (nano) de la familia YOLOv8 de Ultralytics, entrenada originalmente para detectar las 80 clases del conjunto COCO y aquí empaquetada como modelo compilado para el acelerador Hi3516CV610.

El repositorio no contiene pesos en formato estandar (safetensors o GGUF), sino un unico fichero `.om` compilado en precision A8W8 para el motor SVP/NNN de HiSilicon. Segun los parametros declarados en la model card, el modelo tiene 3,194 M de parametros, una entrada de 640x640 y un coste de 9,783 GFLOPs por inferencia.

Su relevancia es acotada pero practica: permite llevar deteccion de objetos en tiempo real a placas HiSilicon con NPU integrada bajo OpenHarmony o Linux sin depender de un runtime de PyTorch en produccion. El autor indica explicitamente que el modelo es solo para aprendizaje y evaluacion, y que cualquier integracion comercial requiere licencia de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos YOLOv8n (Ultralytics), compilada para NPU HiSilicon |
| Parametros totales | 3,194 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | A8W8 (activaciones 8 bits, pesos 8 bits) en el fichero `.om` compilado |
| Idiomas soportados | zh (etiqueta declarada en el repo; el modelo no procesa lenguaje) |
| Licencia | No disponible en la model card; se referencia la licencia de Ultralytics (AGPL-3.0 en el enlace upstream) |
| Formato de pesos | `.om` (modelo compilado HiSilicon SVP/NNN); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento
YOLOv8n es una red neuronal convolucional de deteccion de objetos de una sola etapa, con backbone CSPDarknet modificado, cuello PAN-FPN y cabeza desacoplada (anchor-free) que predice cajas, clases y confianza. La variante "n" es la mas pequena de la familia, con 3,194 M de parametros y 9,783 GFLOPs para una entrada de 640x640, lo que la situa en el rango de modelos desplegables en NPU de baja potencia.

No hay informacion en el repositorio sobre el procedimiento de entrenamiento concreto, el numero de tokens o imagenes, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino posteriores. La model card solo indica que reconoce las 80 clases del dataset COCO. El artefacto distribuido es una compilacion A8W8 generada para el chip Hi3516CV610 mediante el flujo SVP/NNN de HiSilicon, no los pesos originales de PyTorch.

## Capacidades
- Deteccion de objetos en imagenes con las 80 clases de COCO, devolviendo caja delimitadora, clase y puntuacion de confianza.
- Inferencia sobre entrada de imagen fija de 640x640 pixeles.
- Ejecucion en NPU HiSilicon (Hi3516CV610) bajo Linux y OpenHarmony.
- Compatibilidad declarada con el flujo de compilacion PyTorch del ModelZoo de HiSpark.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades de segmentacion, pose, seguimiento ni vision-lenguaje.

## Casos de uso
- Vigilancia perimetral en camaras IP: el modelo detecta personas y vehiculos en flujos de video a 640x640 sobre un SoC Hi3516CV610, lo que permite procesar en el propio dispositivo sin enviar video a la nube.
- Domotica y control de presencia: integrado en una placa con OpenHarmony, puede activar luces, alarmas o notificaciones al detectar personas en una habitacion, con bajo consumo energetico al ejecutarse en NPU.
- Conteo de aforo en espacios cerrados: al procesar fotogramas periodicamente, se cuentan las detecciones de la clase "person" para estimar ocupacion y activar avisos cuando se supera un umbral.
- Deteccion de obstaculos en pequenos robots o drones: el modelo cabe en un SoC de bajo coste y ofrece deteccion de clases relevantes (persona, vehiculo, bicicleta, silla) para navegacion reactiva basica.
- Automatizacion industrial sencilla: en lineas de montaje se puede usar para detectar presencia de piezas o identificar objetos perdidos en la cinta, siempre que las clases de interes esten entre las 80 de COCO.
- Prototipado academico de vision embebida: dado que el autor lo marca como uso de aprendizaje y evaluacion, sirve para comparar rendimiento de inferencia en NPU HiSilicon frente a alternativas en CPU o GPU dentro de proyectos de investigacion.
- Clasificacion previa en pipelines de analitica de video: como primera etapa para filtrar fotogramas con objetos relevantes antes de un modelo mas pesado en servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, precision, recall), latencia ni throughput para el chip Hi3516CV610.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo esta compilado para NPU HiSilicon y no se distribuyen pesos para GPU.
- GPU recomendadas: no disponibles para este artefacto. El destino declarado es el SoC Hi3516CV610 con NPU integrada.
- Compatibilidad con GPU de consumo: no aplica al `.om` compilado; para ejecutar YOLOv8n en GPU seria necesario obtener los pesos originales de Ultralytics y convertirlos.
- Opciones de despliegue: runtime SVP/NNN de HiSilicon sobre Linux y OpenHarmony. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n (este espejo, `.om`) | 3,194 M | 640x640 | Deteccion COCO 80 clases | No disponible en la card; referencia a Ultralytics | Hugging Face (espejo) y HiSpark ModelZoo |
| YOLOv8n original (Ultralytics, PyTorch) | 3,194 M | 640x640 | Deteccion COCO 80 clases | AGPL-3.0 / licencia comercial Enterprise | Repositorio de Ultralytics |
| Otras variantes YOLOv8 (s, m, l, x) | No disponible en la informacion | 640x640 | Deteccion COCO 80 clases | AGPL-3.0 / comercial | Repositorio de Ultralytics |
| Otros modelos del HiSpark ModelZoo | No disponible en la informacion | No disponible | Vision embebida en NPU HiSilicon | No disponible | HiSpark ModelZoo |

## Limitaciones y advertencias
- El autor restringe explicitamente el uso a aprendizaje y evaluacion; la integracion en producto requiere contacto con el autor original y licencia comercial.
- La licencia no aparece en la model card de Hugging Face; la referencia upstream apunta a la licencia AGPL-3.0 de Ultralytics, con implicaciones copyleft si se distribuye el modelo o derivados.
- El fichero distribuido es un `.om` compilado y cuantizado A8W8 para Hi3516CV610; no es portable a otras plataformas ni sirve para reentrenamiento o ajuste fino.
- La cuantizacion A8W8 puede reducir la precision respecto a los pesos originales en FP32/FP16; no hay datos publicados de la perdida de mAP.
- El modelo solo detecta las 80 clases de COCO; cualquier objeto fuera de ese conjunto no sera reconocido.
- El repositorio declara tamano 0,0 GB, lo que sugiere que los ficheros pueden no estar realmente subidos o que el espejo esta incompleto; conviene verificar la disponibilidad de descarga antes de usarlo.
- No hay informacion sobre sesgos, dominios de entrenamiento ni rendimiento en condiciones de iluminacion adversa, oclusion o resolucion distinta de 640x640.
- Etiqueta de idioma "zh" sin relacion real con capacidades linguisticas: el modelo no procesa texto.

## Enlaces
- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov8n
- Model card en el portal HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=loa4er90v000
- Repositorio upstream en GitCode (HiSpark ModelZoo, yolov8n): https://gitcode.com/HiSpark/modelzoo/blob/master/samples/samples_GPL/built-in/yolov8n/README.md
- Licencia de referencia de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
