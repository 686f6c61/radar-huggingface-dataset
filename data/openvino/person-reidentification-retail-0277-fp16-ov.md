# OpenVINO/person-reidentification-retail-0277-fp16-ov

## Resumen

`person-reidentification-retail-0277-fp16-ov` es la conversion a formato OpenVINO IR (Intermediate Representation) con pesos en FP16 del modelo de reidentificacion de personas `person-reidentification-retail-0277` de Intel, publicado originalmente en el Open Model Zoo. No es un modelo de lenguaje ni un generador: es un extractor de caracteristicas de imagen cuyo proposito es producir un embedding de 256 dimensiones a partir de un recorte de una persona, de modo que dos recortes de la misma persona puedan emparejarse mediante similitud coseno.

El modelo resuelve el problema de *person re-identification* (ReID): dada una imagen de una persona captada por una camara, determinar si corresponde a la misma identidad que otra imagen captada en otro instante, angulo o camara distinta. Es la pieza central de pipelines de videovigilancia, analitica de afluencia y seguimiento multi-camara, donde se combina con un detector de personas y un motor de comparacion de embeddings.

Su relevancia practica reside en el empaquetado: al estar ya convertido a OpenVINO IR y comprimido a FP16, se despliega directamente con OpenVINO Runtime en CPU, GPU integrada o NPU de Intel, sin necesidad de exportar ni optimizar el modelo. La entrada es un tensor fijo `1x3x256x128` en BGR (rango 0-255) y la salida un vector de 256 dimensiones que debe normalizarse con L2 antes de comparar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para extraccion de caracteristicas de imagen (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de imagen `1x3x256x128`) |
| Tipos de cuantizacion | FP16 (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`person-reidentification-retail-0277.xml` + `person-reidentification-retail-0277.bin`) |

## Arquitectura y entrenamiento

Se trata de un modelo de vision por computador orientado a extraccion de caracteristicas, no de un transformer generativo. La informacion disponible no detalla la arquitectura interna concreta (capas, backbone, numero de parametros) ni el procedimiento de entrenamiento (dataset, numero de imagenes, identidades, funciones de perdida como triplet loss o cross-entropy con etiquetas de identidad). La model card remite expresamente a la documentacion del modelo original en el Open Model Zoo para esos detalles.

La innovacion relevante de esta publicacion es el empaquetado: la IR se genero a partir de la IR oficial en FP32 del Open Model Zoo 2023.0 y con los pesos comprimidos a FP16, lo que reduce el tamano del artefacto y acelera la inferencia en hardware Intel. La interfaz es fija y determinista: recorte de persona en BGR a 0-255, redimensionado bilineal a 128x256 (ancho x alto), tensor NCHW en float32, y salida de un embedding de 256 dimensiones. La comparacion entre identidades se realiza normalizando los embeddings con L2 y calculando el producto escalar (similitud coseno).

## Capacidades

- Extraccion de un embedding de 256 dimensiones por recorte de persona.
- Comparacion de identidades mediante similitud coseno entre embeddings normalizados.
- Reidentificacion entre vistas distintas: la model card demuestra el emparejamiento usando recortes originales y recortes espejados (volteados horizontalmente) como proxy de otra vista.
- Entrada de imagen fija: `1x3x256x128`, BGR, rango 0-255, float32, formato NCHW.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO Runtime.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un extractor de caracteristicas visuales.
- No es un detector de personas: requiere que un detector externo proporcione las cajas `(x, y, width, height)` antes de recortar.

## Casos de uso

- Seguimiento multi-camara en videovigilancia: un detector de personas obtiene cajas en cada fotograma, se recorta cada persona, se genera su embedding de 256 dimensiones y se asocia con las identidades ya registradas comparando similitud coseno. El modelo es adecuado porque su salida compacta permite mantener una galeria de cientos o miles de identidades en memoria y consultarla con un simple producto matricial.
- Analitica de afluencia y conteo de visitantes unicos: en lugar de contar detecciones por fotograma, se agrupan los embeddings para deduplicar personas que entran y salen del campo de vision, evitando dobles conteos.
- Recuperacion de personas en archivos de video: indexar los embeddings de todos los recortes de una grabacion y permitir busquedas por similitud a partir de un recorte de consulta, con el modelo como extractor de la huella visual.
- Control de acceso en entornos industriales o de retail: verificar que la persona que aparece en una camara de entrada es la misma que aparece en otra zona, usando el umbral de similitud coseno como criterio de coincidencia.
- Reidentificacion en robots moviles o sistemas embebidos Intel: al ejecutarse en NPU o GPU integrada con OpenVINO, el modelo cabe en plataformas de bajo consumo para seguimiento de personas en interiores.
- Pipelines de analitica de video en el borde (edge): combinado con un detector y un tracker, el modelo aporta la asociacion de identidad necesaria para mantener trayectorias estables cuando la persona sale y vuelve a entrar en escena.
- Evaluacion y prototipado de sistemas de ReID: sirve como linea base ligera para comparar con modelos de reidentificacion mas grandes antes de invertir en infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de reidentificacion (mAP, Rank-1, Rank-5) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo de vision pequeno en FP16 y con entrada fija de 128x256, el consumo de memoria es reducido y puede ejecutarse en memoria compartida de CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para dispositivos Intel (CPU, GPU integrada y NPU) mediante OpenVINO Runtime.
- Cabe en GPU de consumo: si, en principio cualquier GPU Intel con soporte OpenVINO; no se proporcionan datos para GPUs NVIDIA o AMD en este formato.
- Opciones de despliegue: OpenVINO Runtime (version 2026.5.0 o superior), con dispositivos `CPU`, `GPU` o `NPU`. El ejemplo oficial usa `openvino`, `huggingface_hub`, `numpy`, `opencv-python-headless` y `pillow`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Cualitativamente, la diferencia frente a otras variantes del mismo modelo del Open Model Zoo es el formato y la precision: esta version es IR con pesos FP16, mientras que la publicacion oficial de referencia es IR FP32. Frente a modelos de reidentificacion de mayor tamano (por ejemplo, backbones tipo ResNet u OSNet), no hay datos disponibles para comparar precision ni coste computacional.

## Limitaciones y advertencias

- La model card no documenta limitaciones propias y remite a la documentacion del modelo original en el Open Model Zoo, que no se incluye en la informacion disponible.
- Requiere un detector de personas externo: no localiza personas por si mismo, solo genera embeddings de recortes ya delimitados.
- Entrada rigida: el recorte debe redimensionarse exactamente a 128x256 (ancho x alto) en BGR y rango 0-255; no admite otras resoluciones ni formatos de color sin preprocesado.
- Riesgo de falsos positivos y negativos en la comparacion: el umbral de similitud coseno debe calibrarse por escenario; no se proporcionan valores de referencia.
- Sensibilidad esperada a oclusiones, cambios de iluminacion, pose y baja resolucion del recorte, aunque no se cuantifica en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia. Intel anade un descargo en el que declara que sus productos y software deben usarse solo en aplicaciones que no causen o contribuyan a impactos adversos sobre los derechos humanos.
- Uso de reidentificacion de personas: implica tratamiento de datos biometricos y esta sujeto a normativa de proteccion de datos; la ficha no cubre requisitos legales de cumplimiento.
- Compatibilidad: la IR proporcionada requiere OpenVINO 2026.5.0 o superior.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el campo de idiomas no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/person-reidentification-retail-0277-fp16-ov
- Modelo original en Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/person-reidentification-retail-0277/README.md
- Definicion del modelo original (model.yml): https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/person-reidentification-retail-0277/model.yml
- Pesos FP32 oficiales: https://storage.openvinotoolkit.org/repositories/open_model_zoo/2023.0/models_bin/1/person-reidentification-retail-0277/
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Documentacion general de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Guia de instalacion de OpenVINO: https://docs.openvino.ai/install
- Licencia del Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/LICENSE
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
