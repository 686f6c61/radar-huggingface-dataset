# risheendra/segfarmer_offroad

## Resumen

`segfarmer_offroad` es un repositorio de codigo y registros de entrenamiento publicado por Risheendra MN como entrada de un hackathon celebrado en marzo de 2026, centrado en segmentacion semantica de terreno offroad con 10 clases. El repositorio no contiene pesos del modelo: unicamente aloja los scripts de entrenamiento y evaluacion, un `requirements.txt` y muestras cualitativas por epoca. Debe tratarse, por tanto, como un repositorio de codigo y bitacora de experimentos, no como un modelo listo para cargar.

La arquitectura subyacente es SegFormer-B2 (`nvidia/mit-b2`) adaptada con `SegformerForSemanticSegmentation` y una cabeza de 10 clases, cargada con `ignore_mismatched_sizes=True`. Hubo una linea base previa con backbone DINOv2 congelado y una cabeza estilo ConvNeXt. La resolucion de entrada usada en los scripts es 960x540, con recortes de 532x952 en la clase de dataset.

Su relevancia es documental y educativa: muestra el proceso de iteracion de un pipeline de segmentacion bajo presion de tiempo (diseno de funciones de perdida, muestreo para clases raras, aumentacion agresiva) y expone resultados por clase, incluida la brecha entre entrenamiento y test en clases minoritarias como Rocks. No es un artefacto apto para produccion ni para navegacion de vehiculos o robots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 (`nvidia/mit-b2`), transformer jerarquico con decoder ligero |
| Parametros totales | no disponible (no se publican pesos ni recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 960x540, recorte 532x952) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (segmentacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | ninguno incluido; los scripts guardan checkpoints locales como `epoch_N.pth` |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder SegFormer-B2 de NVIDIA, un transformer jerarquico con atencion eficiente sin positional encoding y un decoder MLP ligero, adaptado a segmentacion semantica con 10 clases. La linea base inicial empleaba un backbone DINOv2 congelado con una cabeza de segmentacion estilo ConvNeXt. Las mascaras crudas se mapean a identificadores de clase mediante los valores 0, 100, 200, 300, 500, 550, 700, 800, 7100 y 10000.

La configuracion v3 (`train_segformer_v3.py`) usa AdamW con LR base 1e-3, schedule coseno con warmup, batch size 1 con acumulacion de gradiente de 4 pasos y 15 epocas configuradas. La funcion de perdida combina Lovasz-Softmax y Tversky con pesos de clase actualizados a partir del IoU de validacion. Se aplica `WeightedRandomSampler` para sobrerrepresentar imagenes con clases raras (rocks, logs), grayscale aleatorio, color jitter, rotacion de hasta 40 grados y test-time augmentation con flip horizontal en validacion. El numero de epocas realmente completadas no esta registrado en la model card; las carpetas de muestras indican 8 epocas para la ejecucion `segformer_adv`, 11 para `v2` y 2 para `segformer`. El dataset de entrenamiento es un conjunto de hackathon cuya procedencia, licencia, tamano y split exacto son desconocidos, con aproximadamente 6.000 imagenes de entrenamiento por epoca antes de oversampling.

## Capacidades

- Segmentacion semantica densa de imagenes de terreno offroad en 10 clases: Background, Trees, Lush Bushes, Dry Grass, Dry Bushes, Ground Clutter, Logs, Rocks, Landscape y Sky.
- Prediccion por pixel con resolucion de entrada de 960x540 en los scripts.
- Evaluacion con test-time augmentation (flip horizontal) implementada en los helpers de validacion.
- Entrenamiento reproducible a partir de los scripts proporcionados, previa adaptacion de rutas locales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No incluye modo thinking, vision generativa ni audio.

## Casos de uso

- Investigacion educativa sobre pipelines de segmentacion: el repositorio permite estudiar como se disenan funciones de perdida (Lovasz-Softmax + Tversky) y estrategias de muestreo para clases raras en un plazo de hackathon.
- Reproduccion de experimentos academicos: un investigador puede reentrenar SegFormer-B2 con los scripts v2/v3 sobre su propio dataset offroad y comparar curvas de IoU por clase.
- Prototipado de segmentacion de terreno para robotica de interior: sirve como punto de partida para etiquetar escenas con clases como Trees, Rocks o Sky antes de sustituir el modelo por uno robusto.
- Analisis de desbalance de clases: el caso de Rocks (1,2 % de pixeles en entrenamiento frente a 18 % en test) es un ejemplo practico para estudiar distribution shift y disenar estrategias de muestreo.
- Benchmark interno de arquitecturas de segmentacion: permite contrastar la linea base DINOv2 + cabeza ConvNeXt frente a SegFormer-B2 bajo el mismo pipeline de datos.
- Docencia en vision por computador: los scripts y las muestras por epoca sirven para ilustrar el efecto de la aumentacion (rotacion, jitter, grayscale) en la calidad de las predicciones.

## Benchmarks y rendimiento

Resultados reportados en el README de GitHub del autor, no reejecutados de forma independiente. IoU por clase de la ejecucion v3 (entrenamiento / validacion):

| Clase | IoU train | IoU validacion |
|---|---|---|
| Trees | 0,735 | 0,708 |
| Dry Grass | 0,619 | 0,635 |
| Rocks | 0,262 | 0,317 |
| Logs | 0,211 | 0,220 |
| Sky | 0,979 | 0,985 |
| Media (mIoU) | 0,552 | 0,535 |

En el conjunto de test del hackathon el README reporta un mIoU de 0,4432 sobre seis clases listadas, con Rocks en 0,0402. El autor atribuye esta caida a un cambio de distribucion: las rocas representan aproximadamente el 1,2 % de los pixeles de entrenamiento pero cerca del 18 % de los del test. Las etiquetas del test y el protocolo de evaluacion no forman parte del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no publicarse pesos; para un SegFormer-B2 a 960x540 se situa tipicamente en el rango de 2-4 GB en FP16, pero es una estimacion orientativa, no un dato del repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para entrenamiento con batch size 1 y acumulacion de gradiente; A100 o H100 no son necesarias para este tamano de modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se disponga de un checkpoint propio entrenado con los scripts.
- Opciones de despliegue: al no incluir pesos, no hay integracion directa con vLLM, llama.cpp, Ollama o TGI; el unico camino es cargar un `epoch_N.pth` propio con `SegformerForSemanticSegmentation` de la libreria `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| segfarmer_offroad | no disponible | 960x540 | mIoU 0,535 validacion (reportado) | MIT | Solo codigo, sin pesos |
| nvidia/mit-b2 (SegFormer-B2) | ~24,7 M (cifra publica de NVIDIA, no del repo) | Entrada configurable | Base preentrenada en ADE20K | NVIDIA Source Code License | Pesos disponibles en Hugging Face |
| DINOv2 + cabeza ConvNeXt (linea base del autor) | no disponible | 960x540 | No reportado en la model card | no disponible | Solo scripts en el repo |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa de rendimiento homogenea con otros modelos de segmentacion offroad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no se puede cargar ningun modelo directamente desde el.
- Rendimiento debil en clases raras (Logs, Rocks) y una gran brecha train-test en Rocks (IoU 0,317 en validacion frente a 0,0402 en test).
- Entrenado y evaluado sobre un unico dataset de hackathon; la generalizacion a otros terrenos, iluminaciones o camaras no esta probada.
- Los scripts contienen rutas locales hardcodeadas y `local_files_only=True` para el modelo base, por lo que requieren ajustes antes de ejecutarse en otro entorno.
- Higiene del repositorio deficiente: incluye un instalador ajeno (`Miniconda3-latest-Linux-x86_64.sh`) y scripts de borrador (`temp.py`).
- No apto para uso critico de seguridad como navegacion de vehiculos o robots, segun el propio autor.
- Licencia MIT permite uso comercial del codigo, pero la procedencia y licencia del dataset de entrenamiento son desconocidas, lo que impide garantizar la reutilizacion comercial de cualquier checkpoint derivado.
- Riesgo de alucinacion no aplica (modelo discriminativo de vision), pero si riesgo de predicciones erroneas en clases minoritarias y en condiciones de distribution shift.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risheendra/segfarmer_offroad
- Repositorio GitHub con el write-up y resultados por clase: https://github.com/rishindra2005/segmentation-offroad
- Modelo base SegFormer-B2 de NVIDIA: https://huggingface.co/nvidia/mit-b2
