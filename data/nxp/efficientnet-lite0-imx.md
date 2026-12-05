# nxp/efficientnet-lite0-imx

## Resumen

EfficientNet-lite0-imx es una version cuantizada a int8 y compilada del clasificador de imagenes EfficientNet-lite0 de Google, publicada por NXP para sus procesadores de borde i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El modelo original forma parte de la familia EfficientNet, que escala profundidad, anchura y resolucion de forma compuesta mediante un unico coeficiente, y la variante lite sustituye las activaciones swish por RELU6 y elimina los bloques squeeze-and-excite para facilitar el despliegue en hardware embebido y la cuantizacion post-entrenamiento.

El repositorio no contiene pesos nuevos ni reentrenamiento: NXP descarga el checkpoint int8 ya cuantizado publicado por los autores de TensorFlow y lo compila para las NPU de sus SoCs (Ethos-U65 en i.MX 93 y eIQ Neutron en i.MX 95/952) con las versiones de BSP y SDK indicadas en el manifiesto. El resultado son ficheros TFLite listos para ejecutarse con el runtime eIQ LiteRT y el delegado NPU correspondiente.

Es relevante para quien disene sistemas de vision embebida: con unos 4,7 millones de parametros, 814 MOPS y un fichero int8 de 5,3 MB, ofrece clasificacion ImageNet de 1000 clases en un formato ya optimizado para aceleradores de bajo consumo, evitando al integrador el trabajo de conversion y compilacion por plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-lite (CNN con escalado compuesto, sin squeeze-and-excite, activaciones RELU6) |
| Parametros totales | 4,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 224x224) |
| Tipos de cuantizacion | int8 (entrada uint8, salida uint8) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (int8), compilado para NPU por plataforma |
| Entrada | imagen RGB (1, 224, 224, 3), uint8 |
| Salida | vector (1, 1001), uint8 cuantizado (1000 clases ImageNet + clase de fondo en indice 0) |
| Coste computacional | 814 MOPS |
| Tamano del fichero int8 | 5,3 MB |
| Framework de origen | TensorFlow |
| Runtime | eIQ LiteRT (TensorFlow Lite) con delegado NPU (VX, Ethos-U, Neutron) |

## Arquitectura y entrenamiento

EfficientNet-lite0 es una red neuronal convolucional de la familia EfficientNet, que aplica escalado compuesto para balancear profundidad, anchura y resolucion con un unico coeficiente. La variante lite, pensada para movil y borde, fija el stem y la cabeza entre escalas, elimina los bloques squeeze-and-excite y reemplaza todas las activaciones swish por RELU6, lo que mejora el soporte hardware y simplifica la cuantizacion post-entrenamiento.

El entrenamiento corresponde al modelo original de Google (autores Mingxing Tan y Quoc V. Le) sobre ImageNet; NXP no realiza reentrenamiento ni re-cuantizacion local. La aportacion de NXP es la compilacion para las NPU de destino: Vela con las etiquetas lf-6.18.20_2.0.0 y lf-6.18.37_2.1.0 para Ethos-U65 en i.MX 93, y el SDK eIQ Neutron en versiones 3.1.3, 3.2.1 y 3.2.3 para i.MX 95 e i.MX 952. El repositorio incluye el script `recipe.sh` de descarga y compilacion y un ejemplo de inferencia `example.py`.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet mas una clase de fondo (1001 logits).
- Inferencia cuantizada int8 con entrada y salida uint8, apta para aceleracion NPU.
- Ejecucion en i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65) e i.MX 95 / i.MX 952 (eIQ Neutron).
- Extraccion de probabilidades por clase tras des-cuantizar con escala y punto cero del tensor.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de modalidad distinta de la vision.
- No incluye modo thinking, audio ni vision-lenguaje.

## Casos de uso

- Clasificacion en linea de inspeccion industrial: el modelo etiqueta cada fotograma de una camara en una linea de produccion y la NPU del i.MX 95 procesa la imagen de 224x224 en el propio dispositivo, sin enviar datos a la nube.
- Deteccion de presencia y categorizacion en camaras IP: integrado con el delegado VX del i.MX 8M Plus, permite filtrar eventos por clase (persona, vehiculo, animal) antes de transmitir metadatos.
- Preetiquetado de datasets de vision: ejecutado por lotes sobre imagenes recogidas en campo, genera etiquetas iniciales de las 1000 clases ImageNet que un humano revisa despues, reduciendo el coste de anotacion.
- Control de calidad en agricultura de precision: clasificacion de cultivos o estados de planta en dispositivos alimentados por bateria con i.MX 93, donde los 814 MOPS y el fichero de 5,3 MB encajan en el presupuesto energetico.
- Clasificacion de residuos en puntos de recogida inteligentes: el modelo distingue categorias visuales basicas y activa el compartimento correspondiente mediante la logica del sistema anfitrion.
- Prototipado rapido en placas de evaluacion NXP: usando `example.py` y los assets precompilados, un equipo puede validar el pipeline de captura, preprocesado e inferencia NPU antes de disenar el producto final.
- Filtrado previo en sistemas de vision multi-etapa: como primera etapa barata que descarta fotogramas sin objeto de interes antes de invocar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica el coste computacional (814 MOPS) y el tamano (4,7 M de parametros, 5,3 MB int8), sin cifras de precision top-1/top-5 ni latencias medidas por plataforma.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para NPU integradas en SoC, no para GPU de escritorio.
- Plataformas objetivo: i.MX 8M Plus (delegado VX), i.MX 93 (Ethos-U65), i.MX 95 e i.MX 952 (eIQ Neutron).
- Memoria: el fichero int8 ocupa 5,3 MB, por lo que cabe holgadamente en la memoria interna de los SoC objetivo.
- GPU de consumo: no es el destino previsto; puede ejecutarse en CPU mediante el runtime LiteRT estandar, pero sin la aceleracion NPU.
- Despliegue: runtime eIQ LiteRT con el delegado correspondiente; los assets precompilados dependen de la version de BSP y SDK indicada en `release_manifest.json`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-lite0-imx (este) | 4,7 M | 224x224 RGB | int8, compilado para NPU NXP | Apache-2.0 | Hugging Face (nxp) |
| EfficientNet-lite0 original (TensorFlow) | 4,7 M | 224x224 RGB | float32 e int8 TFLite | Apache-2.0 | GitHub tensorflow/tpu |
| MobileNetV3-Small | no disponible en la informacion | 224x224 RGB | int8 disponible en TFLite | Apache-2.0 | TensorFlow Model Garden |
| EfficientNet-lite1 | no disponible en la informacion | 240x240 RGB | int8 disponible en TFLite | Apache-2.0 | GitHub tensorflow/tpu |

La comparativa se limita a caracteristicas documentadas; no se dispone de cifras de precision comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica las 1000 clases de ImageNet; cualquier categoria fuera de ese vocabulario se mapea a la clase mas cercana o al fondo, con riesgo de etiquetas erroneas.
- La salida es uint8 cuantizada: es obligatorio des-cuantizar con la escala y el punto cero del tensor antes de interpretar probabilidades.
- Los ficheros precompilados dependen de versiones concretas de BSP y SDK; usar una version distinta puede impedir la ejecucion en la NPU o degradar el rendimiento.
- No se han publicado metricas de precision ni de latencia para estas compilaciones, por lo que la validacion en el hardware final es responsabilidad del integrador.
- Posibles sesgos heredados del dataset ImageNet (desequilibrio de clases, sesgos culturales y geograficos en las imagenes de entrenamiento).
- No apto para tareas generativas, de texto, de razonamiento ni multimodales mas alla de la clasificacion visual.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribucion del modelo original de Google y de las modificaciones de NXP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/efficientnet-lite0-imx
- EfficientNet-lite en TensorFlow: https://github.com/tensorflow/tpu/blob/master/models/official/efficientnet/lite/README.md
- EfficientNet (familia completa): https://github.com/tensorflow/tpu/tree/master/models/official/efficientnet
- Paper EfficientNet (arXiv:1905.11946): https://arxiv.org/abs/1905.11946
- Vela (compilador Ethos-U de NXP): https://github.com/nxp-imx/ethos-u-vela
- Licencia Apache-2.0: https://github.com/tensorflow/tpu/blob/master/LICENSE
