# Umar250/yolov11-license-plate-detection

## Resumen

YOLOv11-license-plate-detection es un modelo de deteccion de objetos basado en la familia YOLOv11 de Ultralytics, afinado especificamente para la localizacion de matricula de vehiculos en imagenes. Lo desarrolla el usuario Umar250 y se publica bajo licencia AGPL-3.0 en Hugging Face. El modelo parte de los pesos preentrenados de YOLOv11 en sus cinco variantes de tamano (n, s, m, l, x) y se reentrena durante 300 epocas sobre el dataset publico License Plate Recognition de Roboflow Universe, con 10.125 imagenes y formato compatible con YOLOv5 (imagenes y etiquetas en txt).

La relevancia del modelo es practica: cubre una tarea muy demandada en vision por computador industrial (reconocimiento automatico de matriculas, ALPR) y ofrece pesos ya entrenados en dos formatos, PyTorch (.pt) y ONNX (.onnx), lo que facilita su despliegue tanto en Python con la API de Ultralytics como en entornos multiplataforma con ONNX Runtime. El repositorio ocupa aproximadamente 0,7 GB, coherente con el conjunto de variantes empaquetadas.

Ahora bien, el propio autor advierte de un problema grave de contaminacion del dataset original: las mismas imagenes fuente aparecen en los splits de entrenamiento y test con solo pequenas aumentaciones, por lo que las metricas reportadas estan infladas y no deben interpretarse como una medida fiable de generalizacion. El modelo es un punto de partida util, pero exige validacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11 (familia Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | no disponible (depende de la variante n, s, m, l o x) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija de 640x640) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch .pt y ONNX .onnx; la cuantizacion queda a cargo del usuario) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la tarea es de vision, no linguistica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa de la familia YOLOv11. Se afino a partir de los pesos preentrenados de YOLOv11 en sus cinco escalas (n, s, m, l, x), con 300 epocas de entrenamiento, tamano de entrada de 640x640, optimizador SGD (el valor por defecto de Ultralytics) y entrenamiento sobre una NVIDIA A100. Los datos siguen el formato compatible con YOLOv5: imagenes acompanadas de ficheros de etiquetas en texto.

El conjunto de entrenamiento es el dataset publico License Plate Recognition de Roboflow Universe, con 10.125 imagenes. No se documentan en la model card el numero de tokens (no aplica), la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un detector). La innovacion tecnica destacable es la propia arquitectura YOLOv11, que integra modulos de atencion y un diseno de cuello y cabeza optimizado para deteccion en tiempo real; el autor no detalla cambios arquitectonicos propios mas alla del afinado.

## Capacidades

- Deteccion de matriculas de vehiculos en imagenes: localiza la region de la matricula mediante cajas delimitadoras.
- Salida de clase unica orientada a la tarea de deteccion de matricula (no se documentan otras clases).
- Inferencia en tiempo real gracias a la arquitectura YOLOv11, adecuada para video y streaming.
- Exportacion a ONNX para inferencia multiplataforma fuera de Python.
- Disponibilidad en cinco variantes de tamano (n, s, m, l, x) que permiten equilibrar precision y coste computacional.
- Integracion con el ecosistema Ultralytics (CLI y API Python) y con herramientas de preprocesado por teselas como SAHI.
- No se documenta soporte de tool calling, razonamiento multi-paso, agentes, vision multimodal ni audio; es un detector puro.

## Casos de uso

- Aparcamiento inteligente: el modelo detecta la posicion de la matricula en la imagen de la camara de acceso, y un modulo OCR posterior extrae el texto para registrar entradas y salidas; la variante ligera (n o s) permite procesar varios flujos de video en una sola GPU.
- Control de acceso en peajes: deteccion de la matricula en el fotograma del vehiculo que se aproxima a la barrera, con la variante media o grande para mayor precision en condiciones de iluminacion variable.
- Vigilancia de trafico: procesamiento de secuencias de camaras de carretera para localizar matriculas y alimentar un pipeline ALPR; conviene usar inferencia por teselas (SAHI) o un `imgsz` mayor para matriculas lejanas.
- Integracion ALPR completa: el detector actua como primera etapa que recorta la region de la matricula y la pasa a un OCR especializado, reduciendo el ruido y mejorando la lectura.
- Analitica de flotas y accesos: conteo y registro automatico de vehiculos en parkings privados o instalaciones industriales a partir de grabaciones existentes.
- Prototipado rapido en investigacion: punto de partida afinado para experimentar con deteccion de matriculas antes de entrenar un modelo propio con datos limpios, gracias a la disponibilidad de pesos .pt y .onnx.

## Benchmarks y rendimiento

Metricas reportadas por el autor para la variante YOLOv11x. El propio autor advierte que estan calculadas sobre un split de test contaminado y que probablemente estan sobreestimadas.

| Metrica | Valor |
|---|---|
| Precision | 0,9893 |
| Recall | 0,9508 |
| mAP@50 | 0,9813 |
| mAP@50-95 | 0,7260 |

No se han publicado resultados de benchmarks independientes ni metricas de las variantes n, s, m y l en la informacion disponible (el autor remite al README del repositorio para la tabla completa).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; en la practica depende de la variante elegida y del tamano de entrada. Las variantes n y s son muy ligeras y caben en GPUs de consumo; la variante x requiere mas memoria.
- GPU recomendadas: el autor entreno en NVIDIA A100; para inferencia son adecuadas A100, H100, RTX 4090 y RTX 3090, segun la variante y el lote.
- Cabe en GPU de consumo: si, especialmente las variantes n, s y m; las variantes l y x pueden requerir reducir el lote o el tamano de entrada.
- Opciones de despliegue: Ultralytics CLI y API Python (formato .pt), ONNX Runtime (formato .onnx), y herramientas de inferencia por teselas como SAHI para imagenes de alta resolucion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Umar250/yolov11-license-plate-detection | Deteccion de matriculas | no disponible (segun variante) | 640x640 | AGPL-3.0 | Hugging Face (.pt, .onnx) |
| morsetechlab/yolov11-license-plate-detection | Deteccion de matriculas | no disponible (segun variante) | 640x640 | no disponible | Hugging Face |
| YOLOv11 base (Ultralytics) | Deteccion de objetos general | no disponible (segun variante) | configurable | AGPL-3.0 | Ultralytics / Hugging Face |

La comparativa se limita a alternativas de la misma familia porque no se dispone de datos de otros detectores especializados en la informacion proporcionada. El modelo de morsetechlab aparece referenciado en las discusiones del propio repositorio como origen de las advertencias sobre contaminacion del dataset.

## Limitaciones y advertencias

- Contaminacion del dataset original: las mismas imagenes fuente aparecen en entrenamiento y test con aumentaciones menores, por lo que las metricas reportadas estan infladas y la generalizacion real sera inferior.
- Inferencia a 640x640 fija: las imagenes de alta resolucion se redimensionan y las matriculas pequenas o lejanas pueden no detectarse; se recomienda `imgsz` mayor (1280 o 1600), inferencia rectangular o teselado con SAHI.
- Entrenado principalmente con matriculas de automoviles: el rendimiento en motocicletas, alfabetos no latinos o formatos poco habituales no esta garantizado.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede condicionar el uso comercial; conviene revisar los terminos antes de integrarlo en un producto.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminacion, oclusion o angulos extremos, no cuantificado en la model card.
- No se documentan sesgos especificos mas alla de la limitacion de dominio (tipo de vehiculo y formato de matricula).
- El autor anuncia una version v2 con deduplicacion por hash perceptual, re-split consciente de grupos y metricas honestas, pero no esta disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Umar250/yolov11-license-plate-detection
- Dataset de Roboflow Universe: https://universe.roboflow.com/roboflow-universe-projects/license-plate-recognition-rxg4e/dataset/11
- Discusion sobre contaminacion del dataset: https://huggingface.co/morsetechlab/yolov11-license-plate-detection/discussions/2
- Discusion sobre inferencia en alta resolucion: https://huggingface.co/morsetechlab/yolov11-license-plate-detection/discussions/1
- Repositorio SAHI (inferencia por teselas): https://github.com/obss/sahi
