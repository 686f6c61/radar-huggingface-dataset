# Xylolabs/MobileNetV2-DEEPX

## Resumen

MobileNetV2-DEEPX es un binario INT8 en formato DXNN v9 del clasificador de imagenes TorchVision MobileNetV2 (entrenado originalmente sobre ImageNet-1K con entrada de 224x224), empaquetado por Xylolabs para su ejecucion en el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo de lenguaje ni un modelo generativo: es un artefacto de despliegue que contiene un unico grafo compilado para hardware especifico, con la normalizacion RGB fusionada dentro del grafo y una salida de 1.000 logits de clase.

Su relevancia es practica y de nicho: permite ejecutar inferencia de clasificacion de imagenes a 1.234,32 FPS en una tarjeta DX-M1 M.2 (PCIe Gen3 x4), con un tiempo de firmware NPU de 0,656 ms por fotograma y un unico binario de 3,92 MB. La fidelidad numerica frente al modelo FP32 de referencia es de coseno 0,991487 sobre 40 imagenes, con 27 de 40 etiquetas ImageNet coincidentes. El proyecto se declara comunidad independiente y no afiliado a DEEPX Co., Ltd.

La ficha cubre un modelo de vision de borde, por lo que las secciones de parametros activos, contexto, multilingue y tool calling no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 (TorchVision), compilada a DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | no disponible (el repo no publica cifra; MobileNetV2 estandar de TorchVision es de ~3,5 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (unico formato publicado) |
| Idiomas soportados | no disponible (clasificacion de imagenes con etiquetas ImageNet-1K en ingles) |
| Licencia | BSD-3-Clause (pesos preentrenados pueden estar sujetos a terminos adicionales del dataset) |
| Formato de pesos | binario DXNN v9 (`mobilenet_v2.dxnn`), 1 grafo, 3,92 MB |
| Entrada | imagen RGB 224x224 con normalizacion RGB fusionada en el grafo |
| Salida | 1.000 logits de clase (ImageNet-1K) |
| Libreria / runtime | `dxrt`, `dx-open-runtime` sobre `dxm1-open 3.0.0` |
| Hardware objetivo | DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2 de TorchVision, una red convolucional con bloques residuales invertidos y convoluciones separables en profundidad, disenada para inferencia de bajo coste computacional. El artefacto publicado no reentrena el modelo: toma los pesos preentrenados de TorchVision sobre ImageNet-1K y los compila a un grafo DXNN v9 cuantizado a INT8 para el NPU DX-M1. La normalizacion RGB queda fusionada dentro del grafo, de modo que la entrada al runtime son tensores de imagen ya preparados por el ejemplo `vision.py` de dx-open-runtime.

No se publican en la model card detalles sobre el proceso de cuantizacion (calibracion, dataset de calibracion, algoritmo de cuantizacion por capa o por tensor), ni sobre tecnicas de destilacion, poda o ajuste fino. Tampoco hay informacion sobre el numero de tokens o imagenes de entrenamiento, ni sobre el dataset de calibracion usado para INT8. La unica innovacion tecnica documentada es el propio empaquetado: un unico grafo ejecutado integramente en NPU con normalizacion fusionada y salida directa de logits.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K sobre entradas de 224x224.
- Inferencia INT8 acelerada por NPU en hardware DEEPX DX-M1, con un unico grafo por modelo.
- Normalizacion RGB integrada en el grafo, lo que reduce el preprocesado en host.
- Salida de logits crudos, apta para postprocesado propio (softmax, top-k, umbrales).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision-lenguaje; solo vision de clasificacion.
- No dispone de modo de pensamiento ni de otras capacidades especiales.

## Casos de uso

- Inspeccion visual en linea de fabricacion: el modelo clasifica fotogramas a 1.234,32 FPS en una DX-M1, lo que permite procesar varias camaras a 30 FPS por tarjeta y descartar piezas con clases de defecto predefinidas en ImageNet o reentrenadas.
- Clasificacion de producto en cinta transportadora: con 0,656 ms de tiempo de firmware NPU por fotograma, se puede clasificar cada articulo individual sin perdida de cadencia en lineas de alta velocidad.
- Filtrado previo en pipelines de vision: usar los logits como etapa de descarte rapido antes de invocar modelos mas costosos, reduciendo el consumo de GPU en servidores de analitica.
- Vigilancia y conteo por categoria: clasificar recortes de detecciones en aplicaciones de aforo o inventario en dispositivos de borde con presupuesto termico y electrico limitado.
- Prototipado de despliegue en NPU: servir como referencia funcional para validar la cadena dx-open-driver, dx-open-runtime y dx_open_rt antes de portar modelos propios.
- Clasificacion de imagenes en dispositivos sin GPU: al ejecutarse en una tarjeta M.2 PCIe Gen3 x4, encaja en cajas industriales o mini-PC con ranura M.2 y sin acelerador grafico dedicado.
- Benchmark de cuantizacion: usar el coseno de 0,991487 frente a FP32 como linea base para evaluar el impacto de INT8 en otras redes compiladas a DXNN.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con `dx_open_rt` sobre `dxm1-open 3.0.0`, flujo unico, 10 calentamientos y 100 ejecuciones del fotograma cero, excluyendo decodificacion de imagen y postprocesado:

| Metrica | Valor |
|---|---:|
| Tamano del binario | 3,92 MB (1 grafo) |
| Throughput (flujo unico) | 1.234,32 FPS (0,810 ms por fotograma) |
| Tiempo de firmware NPU | 0,656 ms por fotograma |
| Coseno de salida frente a FP32 (40 imagenes) | 0,991487 |
| Coincidencia de etiquetas ImageNet | 27/40 |

No se publican resultados de MMLU, HumanEval, GSM8K ni de exactitud top-1/top-5 sobre ImageNet en la informacion disponible. La model card remite a BENCHMARKS.md para tiempos completos, lineas base y paridad.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU DEEPX DX-M1, no en GPU. El binario ocupa 3,92 MB.
- GPU recomendadas: ninguna; el artefacto es especifico de DX-M1 y no se puede ejecutar en A100, H100 ni RTX 4090 sin recompilar a otro backend.
- Consumer GPU: no cabe ni es ejecutable en GPU de consumo, al estar compilado como DXNN v9 para NPU.
- Hardware minimo: tarjeta DEEPX DX-M1 en ranura M.2 PCIe Gen3 x4, con firmware 2.7.6 y driver dx-open-driver.
- Opciones de despliegue: dx-open-runtime con `dx_open_rt` sobre `dxm1-open 3.0.0`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: 0,810 ms por fotograma extremo a extremo en el runtime (1.234,32 FPS) y 0,656 ms de firmware NPU, en flujo unico y excluyendo decodificacion y postprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2-DEEPX | no disponible | no aplica | 1.234,32 FPS en DX-M1; coseno 0,991487 vs FP32 | BSD-3-Clause | Hugging Face (repo Xylolabs/MobileNetV2-DEEPX) |
| MobileNetV2 TorchVision (FP32) | ~3,5 M (no confirmado en la ficha) | no aplica | referencia FP32; sin cifra de throughput en la informacion | BSD-3-Clause | TorchVision |
| MobileNetV3 TorchVision | no disponible | no aplica | no disponible | BSD-3-Clause | TorchVision |
| EfficientNet-B0 TorchVision | no disponible | no aplica | no disponible | BSD-3-Clause | TorchVision |

La comparativa se limita a la familia TorchVision porque no hay datos de otros binarios DXNN en la informacion proporcionada. La ventaja diferencial de este artefacto no es la exactitud sino el rendimiento en NPU DX-M1 y el tamano reducido del binario.

## Limitaciones y advertencias

- Modelo de vision de clasificacion: no genera texto ni responde instrucciones; cualquier uso conversacional es invalido.
- Fidelidad INT8 limitada: coseno de 0,991487 y solo 27 de 40 etiquetas ImageNet coincidentes frente a FP32, lo que implica degradacion medible en la prediccion top-1.
- Dependencia fuerte de hardware: el binario DXNN v9 solo se ejecuta en DEEPX DX-M1 con firmware 2.7.6 y dx-open-runtime; no es portable a GPU ni CPU sin recompilacion.
- Sin datos de calibracion publicados: se desconoce el dataset usado para cuantizar, lo que dificulta evaluar el sesgo de cuantizacion en dominios distintos de ImageNet.
- Sesgos de ImageNet-1K: hereda los sesgos de clases y de representacion del dataset original, con 1.000 categorias fijas en ingles y sin clases fuera de ese vocabulario.
- Riesgo de alucinacion en clasificacion: el modelo siempre devuelve 1.000 logits, por lo que puede asignar una clase con confianza alta a imagenes fuera de distribucion; se recomienda umbral de confianza y deteccion de OOD.
- Licencia: BSD-3-Clause para el codigo de TorchVision, pero los pesos preentrenados pueden estar sujetos a terminos adicionales del dataset; revisar NOTICE antes de uso comercial.
- Proyecto de comunidad independiente: no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion futura respecto a la informacion disponible; verificar integridad y procedencia antes de produccion.
- Sin informacion sobre soporte multi-stream, concurrencia ni comportamiento termico sostenido en la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MobileNetV2-DEEPX
- TorchVision MobileNetV2: https://docs.pytorch.org/vision/main/models/generated/torchvision.models.mobilenet_v2.html
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de pesos preentrenados de TorchVision: https://github.com/pytorch/vision/blob/v0.29.2/README.md#pre-trained-model-license
- BENCHMARKS.md y NOTICE: referenciados en la model card, sin URL directa disponible en la informacion proporcionada.
