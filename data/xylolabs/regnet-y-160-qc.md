# Xylolabs/regnet-y-160-QC

## Resumen

`regnet-y-160-QC` es una versión cuantizada del modelo de clasificación de imágenes `facebook/regnet-y-160` (arquitectura RegNetY-160, entrenada sobre ImageNet-1K), empaquetada por Xylolabs como binarios de contexto QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo procesa entradas de imagen de tamaño fijo `1x3x224x224` y está pensado para inferencia en el borde (edge), no para servidores GPU.

La distribución incluye dos variantes de cuantización, `W8A8` y `W8A16`, en formato ONNX de contexto QNN, lo que permite desplegar clasificación de imágenes con aceleración por hardware en plataformas Qualcomm compatibles con `onnxruntime-qnn`. Con 94,10 MB (W8A8) y 94,29 MB (W8A16) de peso, es un modelo compacto orientado a dispositivos con recursos limitados.

Su relevancia radica en que ofrece una ruta reproducible para llevar un backbone de visión clásico a la NPU Hexagon con métricas medidas sobre hardware real (QCS6490 DragonWing), algo poco habitual en modelos publicados en Hugging Face. La licencia es Apache-2.0, heredada del modelo original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY-160 (red convolucional de la familia RegNet, diseño Y) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX de contexto QNN (binarios `*_ctx.onnx`), libreria `onnxruntime` / `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo base es `facebook/regnet-y-160`, una red neuronal convolucional de la familia RegNet con bloque de tipo Y. RegNet se caracteriza por parametrizar la anchura y profundidad de las etapas de forma que el diseño sea sistematico y transferible; el sufijo "160" corresponde a la variante de mayor capacidad de la familia RegNetY publicada por Meta. El modelo original fue entrenado para clasificacion de imagenes sobre ImageNet-1K.

Xylolabs no reentrena el modelo: toma los pesos de `facebook/regnet-y-160` (referencia de commit `b0f06bf39fc4`) y los convierte a binarios de contexto QNN cuantizados en dos configuraciones (W8A8 y W8A16) para la NPU Hexagon (HTP v68). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste posterior; al tratarse de un modelo de vision, no aplican datos de RLHF/DPO.

## Capacidades

- Clasificacion de imagenes sobre las 1.000 clases de ImageNet-1K.
- Inferencia acelerada en la NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.
- Dos modos de precision intercambiables: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica, coseno 0.999379 frente a FP32).
- Entrada de imagen de tamano fijo `1x3x224x224`; no admite resoluciones arbitrarias sin preprocesado adicional.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion en camara de dispositivo movil o IoT: el modelo procesa fotogramas de `224x224` a 126 FPS en W8A8 sobre QCS6490, lo que permite etiquetar en tiempo real en un dispositivo con NPU Hexagon sin depender de la nube.
- Control de calidad en linea de produccion: integrado en una camara industrial conectada a un SoC Qualcomm, clasifica piezas o defectos a baja latencia (7,9 ms medianos en W8A8) para descartar productos en la propia linea.
- Clasificacion de imagenes en wearables y dispositivos de bajo consumo: el peso de 94 MB y la ejecucion en NPU permiten mantener el modelo residente en memoria y reducir el consumo frente a inferencia en CPU.
- Filtrado previo en pipelines de vision: usar RegNetY-160 como primer clasificador para descartar imagenes irrelevantes antes de enviarlas a un modelo mayor o a un servicio remoto.
- Prototipado de aplicaciones de vision en edge con `onnxruntime-qnn`: el repositorio incluye un script de evaluacion (`run_edge_vision_qc.py`) y un archivo `eval.npz` para validar la precision del binario cuantizado antes de desplegarlo.
- Clasificacion de imagenes en entornos sin conectividad: al ejecutarse localmente en la NPU, es adecuado para escenarios con requisitos de privacidad o redes intermitentes donde no se puede enviar la imagen a un servidor.
- Benchmarking de cuantizacion en hardware Qualcomm: sirve como referencia reproducible para comparar el impacto de W8A8 frente a W8A16 en fidelidad (coseno 0.991075 vs 0.999379) y throughput (126,22 vs 60,43 FPS).

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 94,10 MB | 126,22 FPS | 7,923 ms | 0,991075 |
| QCS6490 DragonWing | W8A16 | 94,29 MB | 60,43 FPS | 16,548 ms | 0,999379 |

No se han publicado resultados de benchmarks de precision top-1/top-5 sobre ImageNet en la informacion disponible; solo se reporta la similitud coseno frente a FP32.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa aproximadamente 94 MB en disco; la memoria en tiempo de ejecucion no se detalla en la informacion disponible, pero es coherente con un modelo de ese tamano.
- GPU recomendadas: no aplica; el modelo esta compilado para la NPU Hexagon (HTP v68) de Qualcomm, no para GPU NVIDIA/AMD.
- Compatibilidad consumer: no esta pensado para GPU de consumo; requiere un SoC Qualcomm con Hexagon compatible con QNN y `onnxruntime-qnn`. El hardware de referencia es QCS6490 DragonWing.
- Opciones de despliegue: `onnxruntime` con el proveedor de ejecucion `onnxruntime-qnn`; el repositorio incluye el script `run_edge_vision_qc.py` para ejecucion y evaluacion.
- Latencia y throughput: 7,923 ms y 126,22 FPS en W8A8; 16,548 ms y 60,43 FPS en W8A16, medidos en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/regnet-y-160-QC` (W8A8) | no disponible | `1x3x224x224` | 126,22 FPS en QCS6490, coseno 0,991075 vs FP32 | Apache-2.0 | Hugging Face, ONNX QNN |
| `Xylolabs/regnet-y-160-QC` (W8A16) | no disponible | `1x3x224x224` | 60,43 FPS en QCS6490, coseno 0,999379 vs FP32 | Apache-2.0 | Hugging Face, ONNX QNN |
| `facebook/regnet-y-160` (FP32) | no disponible | `1x3x224x224` | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, PyTorch |

No se dispone en la informacion proporcionada de datos comparativos con otras alternativas cuantizadas para Hexagon (por ejemplo, MobileNet o EfficientNet en QNN), por lo que la comparativa se limita a las variantes del propio modelo y a su version FP32 original.

## Limitaciones y advertencias

- Modelo de vision puro: no genera texto ni mantiene conversaciones; cualquier uso fuera de clasificacion de imagenes requiere envolverlo en un pipeline adicional.
- Entrada fija `1x3x224x224`: no admite resoluciones variables ni otras modalidades sin preprocesado externo.
- La cuantizacion W8A8 introduce una deriva numerica medible (coseno 0,991075 frente a FP32); para aplicaciones sensibles a pequenas diferencias de probabilidad conviene evaluar W8A16 (coseno 0,999379) a costa de aproximadamente la mitad de throughput.
- Dependencia fuerte de hardware Qualcomm: los binarios de contexto QNN no son portables a GPU o CPU genericas sin reconversion.
- No se documentan sesgos especificos del modelo base en la informacion disponible; al estar entrenado sobre ImageNet-1K, hereda las limitaciones de clases y sesgos de ese dataset.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero se debe respetar el archivo `NOTICE` y las marcas registradas de Qualcomm (el proyecto es independiente y no esta afiliado a Qualcomm).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/regnet-y-160-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-160/tree/b0f06bf39fc4
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks citada en la model card: `BENCHMARKS.md` (dentro del repositorio de Hugging Face)
- Script de evaluacion citado: `run_edge_vision_qc.py` (dentro del repositorio de Hugging Face)
