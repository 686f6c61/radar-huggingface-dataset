# Xylolabs/MobileNetV2-DX-M1

## Resumen

MobileNetV2-DX-M1 es un binario DXNN v9 en INT8 del clasico MobileNetV2 de TorchVision (entrenado sobre ImageNet-1K con entradas de 224x224), empaquetado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo de lenguaje ni un modelo generativo: es un artefacto de despliegue de vision por computador orientado a inferencia de muy baja latencia en hardware de borde.

El modelo resuelve un problema muy concreto: llevar una red de clasificacion de imagenes de referencia a una NPU dedicada de bajo consumo con un unico grafo ejecutable, normalizacion RGB fusionada y salida directa de 1.000 logits de clase. Su relevancia radica en que permite validar pipelines de vision en edge con un binario de apenas 3,92 MB y velocidades superiores a 1.200 FPS en un modulo M.2, lo que lo hace util como referencia de rendimiento y paridad numerica frente a la version FP32.

La ficha se basa exclusivamente en la informacion publicada en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (TorchVision), grafo unico DXNN v9 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas ImageNet-1K en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | DXNN v9 (binario propietario del runtime DEEPX) |
| Pipeline | image-classification |
| Libreria | dxrt |
| Tamano del binario | 3,92 MB (1 grafo) |
| Hardware objetivo | DEEPX DX-M1 (NPU) |
| Entrada | 224x224 RGB, normalizacion RGB fusionada |
| Salida | 1.000 logits de clase (ImageNet-1K) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2, una red convolucional con bloques residuales invertidos y convoluciones separables en profundidad, disenada originalmente para inferencia eficiente en dispositivos moviles. Los pesos provienen de la implementacion de TorchVision entrenada sobre ImageNet-1K con resolucion de entrada 224x224. No se especifica en la informacion disponible el numero exacto de parametros, el esquema de entrenamiento ni si hubo ajuste posterior; se asume el checkpoint estandar de TorchVision.

El artefacto publicado no es un checkpoint entrenable, sino un binario DXNN v9 cuantizado a INT8 y compilado para la NPU DX-M1. El grafo es unico, ejecuta la normalizacion RGB fusionada dentro de la propia red y expone los 1.000 logits como salida. La cuantizacion introduce una pequena perdida de fidelidad numerica frente a FP32: la similitud coseno media frente a FP32 es de 0,991487 sobre 40 imagenes, y la coincidencia de etiqueta top-1 en esas 40 imagenes es de 27/40. No se detalla el metodo de calibracion de la cuantizacion ni el conjunto de calibracion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K.
- Inferencia en un unico grafo sobre NPU DX-M1, sin necesidad de dividir la red en subgrafos.
- Normalizacion RGB fusionada en el propio grafo, lo que simplifica el preprocesado en el host.
- Ejecucion en INT8 con bajo consumo de memoria (3,92 MB de binario).
- Salida directa de logits que el host puede postprocesar (softmax, top-k) con el ejemplo `vision.py` del runtime.
- No soporta generacion de texto, tool calling, agentes, vision-lenguaje, audio ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Clasificacion de imagenes en tiempo real en camaras industriales: el modelo procesa fotogramas 224x224 en la NPU con 0,810 ms por fotograma en un solo flujo, lo que permite inspeccion visual de linea de produccion a mas de 1.200 FPS sin cargar la CPU del host.
- Filtrado previo en pipelines de videovigilancia: se usa como primera etapa para descartar fotogramas sin objetos de interes antes de pasar a modelos mas pesados, aprovechando su baja latencia y su binario de menos de 4 MB.
- Clasificacion de productos en cintas transportadoras: con la salida de 1.000 logits y una capa de mapeo a categorias propias, se puede reutilizar el modelo como extractor de caracteristicas de bajo coste en dispositivos de borde.
- Prototipado de soluciones de vision en hardware DEEPX: sirve como referencia para medir throughput, latencia y paridad numerica de la NPU DX-M1 frente a FP32 antes de portar modelos propios.
- Clasificacion en dispositivos empotrados con restricciones termicas: al ejecutarse en NPU dedicada con cuantizacion INT8, reduce el consumo frente a inferencia en CPU o GPU y encaja en equipos sin ventilacion activa.
- Validacion de pipelines de despliegue: el flujo documentado (descarga con `hf download`, preparacion de entradas con `vision.py prepare`, ejecucion con `dx_open_rt` y postprocesado con `vision.py classify`) permite integrar el modelo en pruebas de CI que verifiquen que el runtime y el firmware funcionan correctamente.
- Clasificacion offline en grabaciones: al no requerir GPU ni framework de deep learning en el dispositivo, se puede desplegar en equipos con solo el driver y el runtime de DEEPX para procesar lotes de imagenes almacenadas.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con `dx_open_rt` sobre `dxm1-open 3.0.0`, un solo flujo, 10 calentamientos y 100 ejecuciones del fotograma cero (excluye decodificacion de imagen y postprocesado):

| Metrica | Valor |
|---|---:|
| Tamano del binario | 3,92 MB (1 grafo) |
| Throughput (un flujo) | 1.234,32 FPS (0,810 ms por fotograma) |
| Tiempo de firmware en NPU | 0,656 ms por fotograma |
| Similitud coseno de salida vs FP32 (40 imagenes) | 0,991487 |
| Coincidencia de etiqueta ImageNet top-1 (40 imagenes) | 27/40 |

No se han publicado resultados de benchmarks estandar (por ejemplo, accuracy top-1/top-5 sobre el conjunto de validacion completo de ImageNet) en la informacion disponible. El autor remite a `BENCHMARKS.md` del repositorio para tiempos completos, lineas base y paridad.

## Requisitos de hardware

- NPU DEEPX DX-M1 obligatoria: el binario DXNN v9 no es portable a GPU, CPU ni a otras NPUs sin recompilacion.
- Tarjeta de referencia: DX-M1 M.2 con enlace PCIe Gen3 x4 y firmware 2.7.6.
- Memoria: el binario ocupa 3,92 MB; no se especifica el consumo de memoria en tiempo de ejecucion ni el espacio de trabajo necesario en la NPU.
- No cabe en GPU de consumo (RTX 4090, etc.) en su formato actual: requiere el runtime `dx-open-runtime` y el driver `dx-open-driver`.
- Opciones de despliegue: `dx_open_rt` sobre `dxm1-open 3.0.0`, con el ejemplo `vision.py` del repositorio `dx-open-runtime` para preparar entradas y clasificar salidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 0,810 ms por fotograma en un flujo (1.234,32 FPS) y 0,656 ms de tiempo de firmware en NPU por fotograma, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MobileNetV2-DX-M1 (este) | MobileNetV2, grafo DXNN v9 | 224x224 RGB | INT8 | NPU DEEPX DX-M1 | BSD-3-Clause | Hugging Face, runtime dx-open-runtime |
| MobileNetV2 TorchVision (FP32) | MobileNetV2 | 224x224 RGB | FP32 | CPU/GPU | BSD-3-Clause | torchvision, pesos preentrenados |
| MobileNetV2 ONNX / TFLite (INT8) | MobileNetV2 | 224x224 RGB | INT8 | CPU/NPU generica | BSD-3-Clause | ONNX Model Zoo, TensorFlow Hub |
| MobileNetV3 (TorchVision) | MobileNetV3 | 224x224 RGB | FP32 / INT8 segun exportacion | CPU/GPU/NPU | BSD-3-Clause | torchvision |

La comparativa se limita a variantes del mismo modelo o de la misma familia, ya que no se dispone de datos de rendimiento de terceros en la informacion proporcionada. La ventaja especifica de este artefacto es la integracion con DX-M1 y su throughput medido; su desventaja es la dependencia total del hardware y del runtime de DEEPX.

## Limitaciones y advertencias

- Dependencia de hardware: solo se ejecuta en NPU DEEPX DX-M1 con el driver y el runtime correspondientes; no hay version para CPU, GPU ni otras NPUs en el repositorio.
- Perdida de precision por cuantizacion: la coincidencia top-1 frente a FP32 es de 27/40 imagenes en la muestra medida, por lo que conviene validar la precision en el dominio concreto antes de produccion.
- Sin datos de accuracy completa: no se publica la precision top-1/top-5 sobre el conjunto de validacion de ImageNet, solo la comparacion con FP32 en 40 imagenes.
- Sesgos del dataset: al estar entrenado sobre ImageNet-1K hereda los sesgos de clases y de representacion de ese conjunto; no se documenta ningun analisis de sesgo.
- Clases fijas: la salida son 1.000 logits de ImageNet-1K; para categorias propias hay que reentrenar, hacer fine-tuning o usar el modelo como extractor de caracteristicas.
- Licencia: BSD-3-Clause del codigo de TorchVision, pero los pesos preentrenados pueden estar sujetos a terminos adicionales del dataset, segun el aviso del propio autor (ver `NOTICE`).
- Proyecto comunitario: el autor declara que no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Sin soporte de texto ni de idiomas: no es un modelo de lenguaje y no debe evaluarse como tal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MobileNetV2-DX-M1
- MobileNetV2 de TorchVision: https://docs.pytorch.org/vision/main/models/generated/torchvision.models.mobilenet_v2.html
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia de modelos preentrenados de TorchVision: https://github.com/pytorch/vision/blob/v0.29.2/README.md#pre-trained-model-license
- Benchmarks completos: `BENCHMARKS.md` en el repositorio del modelo (enlace relativo dentro del repo de Hugging Face)
- Aviso legal: `NOTICE` en el repositorio del modelo (enlace relativo dentro del repo de Hugging Face)
