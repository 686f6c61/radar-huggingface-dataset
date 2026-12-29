# yui-mhcp/east

## Resumen

EAST es un detector de texto en escenas (scene text detection) implementado en Keras 3 con backbone VGG16, publicado por el usuario yui-mhcp como parte de su proyecto `ocr`. Su nombre proviene del articulo "EAST: An Efficient and Accurate Scene Text Detector" (arxiv:1704.03155), del que deriva la arquitectura; los pesos originales en PyTorch proceden del repositorio SakuraRiven/EAST, tambien bajo licencia MIT.

El modelo no genera texto: su tarea consiste en localizar regiones de texto en imagenes mediante deteccion de objetos (pipeline `object-detection`), devolviendo cuadrilateros o cajas delimitadoras que posteriormente se procesan con un reconocedor OCR. Resuelve el primer paso del pipeline de OCR sobre imagenes naturales, donde los metodos clasicos basados en umbralizado fallan por fondos complejos y orientaciones variadas.

Es relevante para desarrolladores que necesiten montar un pipeline OCR completo en Python sin dependencias pesadas de frameworks propietarios: el modelo se distribuye en formato nativo Keras 3, con un repositorio muy ligero (0,1 GB), y se integra directamente con la funcion `detect` del proyecto `ocr` del mismo autor. Actualmente no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de texto en escena estilo EAST con backbone VGG16 (convolucional, sin componentes recurrentes ni de atencion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos Keras en precision nativa) |
| Idiomas soportados | no disponible (detector independiente del idioma del texto) |
| Licencia | MIT |
| Formato de pesos | Keras 3 (`.keras`/nativo Keras, libreria `keras`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EAST descrita en el articulo de Zhou et al. (2017): una red completamente convolucional con un backbone VGG16 que extrae mapas de caracteristicas y un modulo de fusion de caracteristicas multiescala, seguido de cabezas de prediccion que estiman un mapa de puntuacion (score map), geometria de rotacion y cajas delimitadoras. La deteccion resultante cubre texto horizontal, rotado o en orientaciones arbitrarias.

Esta version es una conversion de los pesos originales en PyTorch de SakuraRiven/EAST al formato de Keras 3, realizada por yui-mhcp para su proyecto `ocr`. La model card no documenta el dataset de entrenamiento, el numero de imagenes, el esquema de data augmentation ni el proceso de optimizacion empleado; toda la informacion de entrenamiento queda heredada del repositorio original, sin detallarse en la ficha disponible.

## Capacidades

- Deteccion de regiones de texto en imagenes en escena (scene text detection), con soporte de texto horizontal y rotado segun la formulacion EAST.
- Prediccion de geometria de cajas (cuadrilateros) y mapa de confianza, utiles como entrada para modulos de reconocimiento OCR.
- Integracion directa con el proyecto `ocr` de yui-mhcp mediante la funcion `detect('image.jpg', model='east')`.
- Ejecucion sobre Keras 3 (backend configurable segun Keras, aunque no se detalla en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje natural: es exclusivamente un modelo de vision.
- Capacidad multilingue no aplicable: la deteccion de regiones de texto es independiente del alfabeto, aunque el reconocimiento posterior dependera del reconocedor.

## Casos de uso

- Pipeline OCR sobre documentos fotografiados: el modelo localiza las lineas de texto y pasa los recortes al reconocedor; adecuado porque EAST maneja perspectivas y rotaciones donde fallan metodos de umbralizado.
- Digitalizacion de carteles y letreros en escenas naturales: deteccion de texto en imagenes de calle para proyectos de traduccion o accesibilidad.
- Extraccion de texto en fotografias de producto (etiquetas, precios): EAST estaba disenado precisamente para texto en escena a multiples escalas.
- Preprocesado para sistemas de lectura de matricula o senalizacion: localiza las regiones de interes antes de aplicar un modelo especifico.
- Indexado de archivo fotografico: pasada por lotes con `detect` para detectar si una imagen contiene texto visible y localizarlo.
- Prototipado rapido en entornos Keras/TensorFlow: al ser un modelo Keras 3 puro, se integra sin puentes de conversion en stacks que ya usan Keras.
- Investigacion sobre OCR: base de referencia para comparar detectores clásicos frente a aproximaciones neuronales modernas en un pipeline reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo original de EAST reporta resultados sobre ICDAR (por ejemplo IC13/IC15), pero la model card de esta conversion en Keras no incluye metricas propias ni reproduce cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamano total del repositorio es de 0,1 GB, por lo que el modelo es ligero y se espera que quepa en GPUs de gama media, aunque no se confirma.
- GPU recomendadas: no disponible. Cualquier GPU compatible con el backend de Keras elegido (CUDA para GPU NVIDIA; tambien funciona en CPU).
- Cabe en GPU de consumo: si, el peso del repositorio (0,1 GB) sugiere que puede ejecutarse en GPUs de consumo como RTX 3060 o superiores, e incluso en CPU para inferencia por lotes pequenos, aunque no hay mediciones publicadas.
- Opciones de despliegue: Keras 3 (con backend TensorFlow, JAX o PyTorch), y a traves del proyecto `ocr` del autor. No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| yui-mhcp/east | VGG16 | Deteccion de texto en escena | MIT | Keras 3 | Hugging Face / proyecto ocr |
| SakuraRiven/EAST | VGG16 | Deteccion de texto en escena | MIT | PyTorch | GitHub |
| EAST original (Zhou et al.) | VGG16 | Deteccion de texto en escena | Codigo de investigacion (uso academico) | Caffe | Repositorio del paper |
| PaddleOCR det models | ResNet/MobileNet | Deteccion de texto (DB) | Apache 2.0 | Paddle | PaddleOCR / Hugging Face |

Rendimiento comparativo medible: no disponible para esta conversion Keras 3; no se han publicado resultados cuantitativos propios.

## Limitaciones y advertencias

- Es una conversion de pesos originales: el rendimiento numerico depende de la fidelidad de la conversion PyTorch a Keras y no se ha validado con benchmarks publicados.
- Sesgos conocidos: al derivar de un modelo entrenado sobre datasets de texto en escena (tipicamente ICDAR y sinteticos), puede degradarse con alfabetos no latinos, texto muy pequeno o fondos de bajo contraste; la model card no detalla la composicion del entrenamiento.
- Riesgo de alucinacion no aplicable a nivel de texto (no genera caracteres), pero si puede producir falsos positivos en el mapa de deteccion (cajas en texturas que no son texto).
- Contexto/idioma: no hay informacion sobre idiomas; la deteccion es agnostica al alfabeto en teoria, pero su sensibilidad real depende del entrenamiento no documentado.
- Licencia MIT: permite uso comercial y modificacion con atribucion y aviso de licencia; conviene conservar el credito a SakuraRiven/EAST y al paper original.
- Caveats de produccion: el modelo es la primera etapa de un pipeline OCR; el reconocimiento de caracteres debe aportarlo otro componente. No hay garantias de mantenimiento (0 descargas, 0 likes, actualizacion reciente) ni documentacion de precision/recall en la ficha.
- No especifica el backend ni los requisitos de version de Keras; la API depende del proyecto `ocr` para el uso documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yui-mhcp/east
- Proyecto OCR del autor: https://github.com/yui-mhcp/ocr
- Pesos originales PyTorch: https://github.com/SakuraRiven/EAST
- Paper: https://arxiv.org/abs/1704.03155
