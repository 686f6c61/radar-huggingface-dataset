# nxp/mobilenet-v2-imx

## Resumen

MobileNetV2 es una red neuronal convolucional ligera disenada originalmente por Google (Sandler, Howard, Zhu, Zhmoginov y Chen) para ejecutarse de forma eficiente en dispositivos moviles y sistemas embebidos. Esta ficha concreta, publicada por NXP, contiene una version del modelo cuantizada a int8 y compilada especificamente para los procesadores de aplicacion i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952, de modo que pueda aprovechar la NPU integrada en cada uno de ellos.

El modelo resuelve clasificacion de imagenes en 1000 clases de ImageNet a partir de una entrada RGB de 224x224 pixeles. Su interes actual radica en que no es un modelo de lenguaje ni un transformer generativo, sino un artefacto de despliegue en el borde (edge AI): un clasificador convolucional de tan solo 3,5 millones de parametros y unos 608 MOPS que cabe en 3,8 MB y se ejecuta sobre aceleradores hardware dedicados.

La relevancia de esta publicacion esta en la integracion vertical: NXP no solo distribuye los pesos, sino tambien los binarios precompilados para cada BSP y SDK (Vela para Ethos-U65 en i.MX 93, eIQ Neutron para i.MX 95 e i.MX 952, y el delegado VX para i.MX 8M Plus), ademas de los scripts de reproduccion y evaluacion. Esto elimina buena parte del trabajo de conversion y calibracion que normalmente requiere llevar un modelo de vision a produccion embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional MobileNetV2 (inverted residual blocks con linear bottlenecks) |
| Parametros totales | 3,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x224x224x3) |
| Tipos de cuantizacion | int8 (entrada int8, salida int8), cuantizacion entera completa post-entrenamiento |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas ImageNet en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (.tflite), incluidos binarios precompilados para NPU por plataforma |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional que introduce bloques residuales invertidos con cuellos de botella lineales: expande la representacion con convoluciones 1x1, aplica una convolucion depthwise 3x3 y proyecta de nuevo con 1x1 sin activacion no lineal en la proyeccion, lo que preserva informacion y reduce coste computacional. A 224x224 consume unos 608 MOPS y genera un vector de 1000 probabilidades correspondientes a las clases de ImageNet.

Los pesos originales proceden de `tf.keras.applications.MobileNetV2` con pesos de ImageNet, entrenados por el equipo de TensorFlow. NXP realizo una cuantizacion entera completa post-entrenamiento con el conversor de TFLite, usando un conjunto de calibracion de aproximadamente 100 imagenes de un subconjunto comercialmente usable de ImageNetV2, redimensionadas a 224x224 y normalizadas al rango [0, 1] segun el preprocesado original. Posteriormente compilo el grafo para cada NPU destino: Vela para Ethos-U65 (i.MX 93, tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`) y eIQ Neutron SDK versiones 3.1.3, 3.2.1 y 3.2.3 para i.MX 95 e i.MX 952. No se realizo reentrenamiento ni ajuste fino adicional.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet a partir de una imagen RGB de 224x224.
- Inferencia cuantizada int8 de extremo a extremo, con entrada y salida en int8.
- Ejecucion acelerada por NPU en i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65) e i.MX 95 / i.MX 952 (Neutron).
- Extraccion implicita de caracteristicas visuales de bajo nivel mediante las capas convolucionales, reutilizable como backbone si se truncan las capas finales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje natural.
- No incluye modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en tiempo real en camaras IP o de vigilancia industrial: el modelo procesa fotogramas de 224x224 en la NPU del i.MX 8M Plus o i.MX 93, liberando la CPU para tareas de captura y transmision, con un consumo energetico muy contenido.
- Control de calidad visual en linea de produccion: integrado en un PLC o gateway industrial basado en i.MX 95, permite descartar piezas defectuosas comparando la clase predicha contra un conjunto de clases validas, con latencia de milisegundos.
- Prefiltrado en sistemas de vision por computadora en el borde: el modelo actua como primera etapa para descartar imagenes sin interes antes de enviarlas a un modelo mayor en la nube, reduciendo ancho de banda y coste.
- Clasificacion de productos en terminales de punto de venta o inventario automatizado: con 3,8 MB de peso y ejecucion en NPU, cabe en dispositivos de bajo coste con i.MX 93 y permite reconocer categorias de producto a partir de la camara integrada.
- Deteccion de presencia o categorizacion de escenas en domotica: el modelo puede distinguir entre clases de ImageNet relacionadas con interiores, vehiculos o animales para activar automatizaciones, ejecutandose de forma continua en un SoC de bajo consumo.
- Prototipado y validacion de pipelines de IA en el borde: los scripts `recipe.sh`, `example.py` y `evaluate.py` permiten reproducir la cuantizacion y medir precision en la placa, sirviendo como plantilla para desplegar otros modelos de vision en la misma familia de procesadores.
- Docencia e investigacion en sistemas embebidos: al ser un modelo pequeno, con licencia permisiva y con binarios precompilados para varias plataformas, es adecuado para practicas de despliegue de redes neuronales en hardware heterogeneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precision top-1/top-5 tras la cuantizacion ni medidas de latencia o throughput por plataforma; solo se documentan el tamano (3,8 MB), los parametros (3,5 M) y los MOPS (608).

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU integrada, no en GPU. El binario ocupa 3,8 MB (3.991.688 bytes), por lo que la memoria necesaria es minima.
- GPU recomendadas: no aplica. El destino son los SoC NXP i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952 con sus aceleradores NPU correspondientes (VX, Ethos-U65 y Neutron).
- Cabe en hardware consumer: no es su objetivo; esta pensado para sistemas embebidos y placas de desarrollo NXP. No se distribuyen pesos en formato GGUF ni safetensors para su uso en GPU de consumo.
- Opciones de despliegue: runtime eIQ LiteRT (TensorFlow Lite) con el delegado NPU adecuado por plataforma; los binarios precompilados requieren el BSP y la version de SDK indicados en `release_manifest.json`. Para CPU generica puede usarse el TFLite de i.MX 8M Plus sin delegado, aunque no es el escenario optimizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| nxp/mobilenet-v2-imx (este) | 3,5 M | 224x224x3 | int8, precompilado para NPU NXP | Apache 2.0 | Despliegue en i.MX 8M Plus, i.MX 93, i.MX 95, i.MX 952 |
| MobileNetV2 original (TensorFlow) | 3,5 M | 224x224x3 | float32 / int8 generico | Apache 2.0 | Entrenamiento y conversion generica |
| MobileNetV1 | 4,2 M | 224x224x3 | float32 / int8 | Apache 2.0 | CNN ligera previa, sin bloques residuales invertidos |
| EfficientNet-B0 | 5,3 M | 224x224x3 | float32 / int8 | Apache 2.0 | Mayor precision con mas coste computacional |

La comparativa se limita a modelos de la misma familia o categoria (clasificadores CNN ligeros para ImageNet). No se dispone de datos de precision comparada en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica las 1000 clases de ImageNet; cualquier imagen fuera de ese vocabulario se asignara a la clase mas proxima, con riesgo alto de predicciones erroneas.
- La cuantizacion int8 post-entrenamiento puede degradar la precision respecto al modelo original en float32; no se documenta la magnitud de esa perdida.
- El conjunto de calibracion es muy reducido (unas 100 imagenes), lo que puede introducir sesgos en los rangos de cuantizacion para dominios alejados de ImageNetV2.
- Los binarios precompilados estan ligados a versiones concretas de BSP y SDK; usar una version distinta puede provocar incompatibilidades o fallos en la carga del delegado NPU.
- No es un modelo generativo ni de lenguaje: no admite prompts, tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del subconjunto de ImageNetV2 empleado en la calibracion y de las etiquetas de ImageNet.
- No se han publicado metricas de precision ni de latencia en la informacion disponible, por lo que la evaluacion en produccion debe realizarse con `evaluate.py` sobre el conjunto de datos propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/mobilenet-v2-imx
- MobileNetV2 original (TensorFlow models): https://github.com/tensorflow/models/tree/master/research/slim/nets/mobilenet
- Paper de MobileNetV2: https://arxiv.org/abs/1801.04381
- Vela (compilador Ethos-U de NXP): https://github.com/nxp-imx/ethos-u-vela
- Licencia Apache 2.0: https://github.com/tensorflow/models/blob/master/LICENSE
