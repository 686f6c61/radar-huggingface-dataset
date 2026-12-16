# Xylolabs/ResNet-50-DEEPX

## Resumen

ResNet-50-DEEPX es un binario DXNN v9 en INT8 del clasico ResNet-50 de TorchVision, preparado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El modelo realiza clasificacion de imagenes sobre ImageNet-1K con entradas de 224x224 y devuelve 1.000 logits de clase, con normalizacion RGB fusionada dentro del propio grafo.

Se trata de un artefacto de despliegue en edge, no de un modelo entrenado desde cero: parte de los pesos preentrenados de TorchVision y los compila a un unico grafo DXNN cuantizado a INT8 para aceleracion por hardware en la NPU DX-M1. Su interes radica en que permite ejecutar un backbone de vision ampliamente conocido a 464 FPS en una tarjeta M.2 de bajo consumo, con una huella de 25,91 MB.

El proyecto es una iniciativa comunitaria independiente, no afiliada a DEEPX Co., Ltd., y se distribuye bajo licencia BSD-3-Clause heredada de TorchVision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual, TorchVision) |
| Parametros totales | no disponible en la informacion proporcionada (ResNet-50 estandar: ~25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (binario DXNN v9) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | DXNN v9 (binario compilado para NPU DX-M1); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-50, una red convolucional residual de 50 capas con bloques bottleneck, ampliamente utilizada como backbone de clasificacion y extraccion de caracteristicas. El artefacto publicado no reentrena el modelo: toma los pesos preentrenados de TorchVision sobre ImageNet-1K y los convierte a un unico grafo DXNN v9 cuantizado a INT8, con la normalizacion RGB fusionada en el grafo para eliminar preprocesado externo.

No se dispone de informacion sobre el proceso de cuantizacion (calibracion, dataset utilizado, posible QAT) ni sobre el numero de tokens o composicion del dataset de entrenamiento original, mas alla de la referencia a ImageNet-1K en la model card. La innovacion tecnica destacable es la compilacion a un grafo unico ejecutable integramente en la NPU DX-M1 mediante dx-open-runtime, con tiempos medidos de 1,998 ms por frame en firmware 2.7.6.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K.
- Entrada de imagen RGB de 224x224 con normalizacion fusionada en el grafo.
- Salida de 1.000 logits de clase (sin softmax aplicado, segun el flujo de uso descrito).
- Ejecucion integra en NPU DX-M1 mediante dx-open-runtime y dx-open-driver.
- Inferencia en un unico grafo DXNN v9, sin dependencias de framework de deep learning en tiempo de ejecucion.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision para clasificacion.

## Casos de uso

- Clasificacion de imagenes en tiempo real en edge: el modelo procesa 464 FPS en una DX-M1 M.2 con PCIe Gen3 x4, lo que permite clasificar flujos de video en directo en dispositivos de bajo consumo sin GPU dedicada.
- Inspeccion visual en linea de produccion: con 2,155 ms por frame se puede integrar en cadenas de fabricacion para detectar categorias de producto o defectos basicos sobre imagenes capturadas por camaras industriales.
- Sistemas de vigilancia y analitica de video: al ejecutarse en NPU de bajo consumo, es adecuado para clasificar fotogramas en camaras IP o grabadores embebidos sin enviar video a la nube.
- Prefiltrado en pipelines de vision: usar los 1.000 logits como etapa rapida de descarte o enrutado antes de modelos mas pesados (deteccion, segmentacion o VLM), reduciendo coste computacional.
- Clasificacion en dispositivos IoT y robots: la huella de 25,91 MB y la ejecucion en NPU permiten desplegar el modelo en equipos con memoria y potencia limitadas, como drones o robots moviles.
- Benchmarking y validacion de hardware DEEPX: el propio repositorio incluye mediciones de throughput, tiempo de firmware y paridad frente a FP32, por lo que sirve como referencia para evaluar el rendimiento de la NPU DX-M1 en cargas de vision.
- Prototipado de aplicaciones de imagen con runtime abierto: al usar dx-open-runtime y dx-open-driver, es util para desarrolladores que quieran validar el flujo completo de compilacion, carga y ejecucion de un modelo DXNN en DX-M1.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con dx_open_rt en dxm1-open 3.0.0, un solo stream, 10 warmups y 100 ejecuciones del frame cero (excluye decodificacion de imagen y postprocesado):

| Metrica | Valor |
|---|---:|
| Tamano del binario | 25,91 MB (1 grafo) |
| Throughput (single stream) | 464,04 FPS (2,155 ms por frame) |
| Tiempo de firmware NPU | 1,998 ms por frame |
| Coseno de salida frente a FP32 (40 imagenes) | 0,982725 (34/40 etiquetas ImageNet correctas) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, precision top-1/top-5 sobre ImageNet completo) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6 probado).
- VRAM estimada para inferencia: no disponible; el modelo esta compilado para la NPU DX-M1, no para GPU.
- GPU recomendadas: no aplica; el binario DXNN v9 no es ejecutable en GPU NVIDIA/AMD sin reconversion.
- Cabe en consumer GPU: no aplica en su formato actual; para GPU habria que usar los pesos originales de TorchVision ResNet-50 en FP32/FP16.
- Opciones de despliegue: dx-open-runtime con dx-open-driver sobre DX-M1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput estimados: 2,155 ms por frame y 464,04 FPS en single stream segun las mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ResNet-50-DEEPX (Xylolabs) | ~25,6 M (ResNet-50) | 224x224 RGB | DXNN v9 INT8 | NPU DX-M1 | BSD-3-Clause | Hugging Face (repo Xylolabs/ResNet-50-DEEPX) |
| TorchVision ResNet-50 | ~25,6 M | 224x224 RGB | PyTorch (safetensors/checkpoint) | GPU/CPU | BSD-3-Clause | TorchVision / PyTorch Hub |
| ResNet-50 ONNX / TensorRT | ~25,6 M | 224x224 RGB | ONNX / TensorRT engine | GPU NVIDIA | BSD-3-Clause (segun origen) | ONNX Model Zoo, conversiones propias |
| ResNet-50 TFLite INT8 | ~25,6 M | 224x224 RGB | TFLite | CPU/Edge TPU/movil | BSD-3-Clause (segun origen) | TensorFlow Model Zoo |

La comparativa se limita al mismo backbone (ResNet-50) en distintos formatos de despliegue, ya que el modelo es una compilacion especifica para hardware DEEPX y no un modelo nuevo. No se dispone de datos comparativos de rendimiento frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El binario DXNN v9 solo se ejecuta en NPU DEEPX DX-M1 con dx-open-runtime; no es portable a GPU, CPU ni otros aceleradores sin reconversion desde los pesos originales.
- La cuantizacion INT8 introduce perdida de precision: la paridad medida frente a FP32 es de coseno 0,982725 y 34/40 etiquetas ImageNet correctas en la muestra de 40 imagenes, lo que implica degradacion respecto al modelo en FP32.
- No se han publicado metricas de precision top-1/top-5 sobre el conjunto completo de ImageNet-1K en la informacion disponible.
- Al ser un clasificador de 1.000 clases de ImageNet-1K, su utilidad fuera de ese vocabulario es limitada; no detecta objetos fuera de las clases entrenadas ni localiza bounding boxes.
- Licencia BSD-3-Clause heredada de TorchVision; la model card advierte de que los pesos preentrenados pueden conllevar terminos adicionales del dataset (ver NOTICE y la licencia de modelos preentrenados de TorchVision).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo reportado es 0.0 GB, lo que puede indicar que los archivos no estan reflejados en los metadatos de la API o que el artefacto es muy reciente.
- No se dispone de informacion sobre sesgos del modelo mas alla de los inherentes a ImageNet-1K, ni sobre el proceso de calibracion de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ResNet-50-DEEPX
- TorchVision ResNet-50: https://docs.pytorch.org/vision/main/models/generated/torchvision.models.resnet50.html
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Licencia de modelos preentrenados de TorchVision: https://github.com/pytorch/vision/blob/v0.29.2/README.md#pre-trained-model-license
- BENCHMARKS.md y NOTICE: referenciados en la model card dentro del propio repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
