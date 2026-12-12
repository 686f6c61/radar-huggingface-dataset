# xmaxmex/Yolov9-7-segment-digit-number-display

## Resumen

Yolov9-7-segment-digit-number-display es un modelo de deteccion de objetos basado en la arquitectura YOLOv9, publicado por el usuario xmaxmex en Hugging Face. Su proposito es localizar y reconocer digitos de siete segmentos (los tipicos displays numericos de electrodomesticos, instrumentacion industrial, contadores de energia y paneles de control). El modelo se entrena como un detector de clases de digito sobre imagenes que contienen displays de siete segmentos, de modo que cada segmento visible se asocia a su valor numerico correspondiente.

El modelo parte de los pesos preentrenados LibreYOLO9t (una variante de YOLOv9 de tamano "tiny", aproximadamente 8,2 MB de pesos) y se afina sobre un dataset propio de 2.349 imagenes anotadas en formato YOLO. El entrenamiento se ejecuto durante 80 epocas en 1,47 horas sobre GPU CUDA, alcanzando un mAP50 de 0,9033 y un mAP50-95 de 0,6501 en validacion, con el mejor resultado en la epoca 50.

Se trata de un modelo muy especializado y de proposito concreto: la lectura automatica de displays numericos de siete segmentos en imagenes, una tarea relevante para digitalizacion de contadores, mantenimiento industrial, lectura de instrumentacion y automatizacion de inspecciones visuales. No es un modelo de lenguaje ni un modelo multimodal generativo; es un detector de objetos puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (variante tiny, LibreYOLO9t) |
| Parametros totales | no disponible (pesos de 8,2 MB, compatibles con un modelo tiny de YOLOv9) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch .pt) |
| Idiomas soportados | no aplica (deteccion de digitos, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv9 en su variante tiny, concretamente los pesos LibreYOLO9t. Se cargaron 1.332 tensores de transferencia desde el checkpoint preentrenado y se omitieron 6 tensores incompatibles. El autor indica que los pesos cargados no incluian tensores auxiliares PGI (Programmable Gradient Information), por lo que se entreno unicamente la cabeza principal; para entrenar una rama auxiliar nueva habria que pasar `aux_weight=0.25`.

El ajuste fino se realizo sobre un dataset de 2.349 imagenes con anotaciones en formato YOLO, durante 80 epocas sobre GPU CUDA, con una duracion total de 1,47 horas. No se especifica la composicion exacta del dataset, el numero de clases de digito ni si se aplicaron tecnicas de aumento de datos mas alla de las habituales en el pipeline de YOLO. Tampoco se documenta el uso de RLHF ni de tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos: localiza instancias de digitos de siete segmentos en imagenes mediante cajas delimitadoras.
- Reconocimiento de digitos: clasifica cada deteccion en la clase de digito correspondiente (0-9) segun las anotaciones del dataset de entrenamiento.
- Procesamiento de imagenes de displays: orientado a fotografias de paneles, contadores e instrumentacion con displays de siete segmentos.
- Inferencia en tiempo real: al derivar de un modelo YOLOv9 tiny, es adecuado para ejecucion en GPU de consumo y en dispositivos con recursos limitados.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Lectura automatica de contadores: el modelo detecta y clasifica los digitos de contadores de energia, agua o gas en fotografias, permitiendo digitalizar lecturas sin intervencion manual. Su tamano tiny lo hace viable en dispositivos de campo.
- Mantenimiento industrial: inspeccion de paneles de instrumentacion en plantas para verificar lecturas de displays de siete segmentos mediante camaras fijas o drones, reduciendo la revision manual.
- Automatizacion de inspecciones visuales: integracion en pipelines de vision artificial que capturan imagenes de equipos y extraen valores numericos de displays para monitorizacion continua.
- Digitalizacion de documentacion tecnica: procesamiento de fotografias de equipos historicos o paneles antiguos para extraer lecturas numericas y registrarlas en bases de datos.
- Robotica movil: lectura de displays en entornos donde un robot debe interpretar paneles de control o indicadores numericos para tomar decisiones.
- Verificacion de calidad en fabricacion: comprobacion automatica de que los displays de siete segmentos de un producto muestran el valor esperado durante el test de linea de produccion.
- Investigacion en vision por computador: modelo de referencia para experimentos de deteccion de digitos y comparacion de tecnicas de ajuste fino sobre YOLOv9.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50 (validacion final) | 0,9033 |
| mAP50-95 (validacion final) | 0,6501 |
| Mejor mAP50 (epoca 50) | 0,8904 |
| Mejor mAP50-95 (epoca 50) | 0,6527 |
| Epocas de entrenamiento | 80 |
| Tiempo de entrenamiento | 1,47 horas |
| Imagenes de entrenamiento | 2.349 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision FP32 para un modelo tiny de YOLOv9 con pesos de 8,2 MB; en FP16 puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con CUDA, incluidas NVIDIA RTX 4090, RTX 3090, A100 o H100; el modelo es lo bastante pequeno para ejecutarse tambien en GPUs de gama media y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el checkpoint es un archivo .pt de PyTorch compatible con el pipeline de entrenamiento de YOLO/LibreYOLO; puede exportarse a ONNX o TensorRT para despliegue en produccion. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yolov9-7-segment-digit-number-display | no disponible (tiny, ~8,2 MB de pesos) | no aplica | mAP50 0,9033 / mAP50-95 0,6501 | MIT | Hugging Face |
| YOLOv9 tiny original (LibreYOLO9t) | no disponible | no aplica | no disponible | no disponible | Hugging Face (LibreYOLO) |
| Otros detectores de displays de siete segmentos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy especializado: solo detecta digitos de siete segmentos; no reconoce otros tipos de displays ni texto general.
- Dataset de entrenamiento pequeno (2.349 imagenes) y no documentado en detalle; el rendimiento puede degradarse ante condiciones de iluminacion, angulo o calidad de imagen distintas a las del conjunto de entrenamiento.
- Riesgo de falsos positivos y negativos en displays parcialmente ocluidos, con reflejos o con segmentos fundidos.
- No se documentan sesgos especificos, pero al derivar de un dataset propio y limitado, la generalizacion a otros dominios no esta garantizada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- No incluye informacion sobre el numero de clases ni la taxonomia exacta de digitos; conviene verificar el data.yaml asociado antes de integrarlo en produccion.
- El modelo se entreno sin la rama auxiliar PGI; si se necesita esa capacidad, habria que reentrenar con `aux_weight=0.25`.
- No apto para tareas de generacion de texto, razonamiento o vision generativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xmaxmex/Yolov9-7-segment-digit-number-display
- Pesos base LibreYOLO9t: https://huggingface.co/LibreYOLO/LibreYOLO9t
- Repositorio de pesos LibreYOLO9t: https://huggingface.co/LibreYOLO/LibreYOLO9t/resolve/main/LibreYOLO9t.pt
