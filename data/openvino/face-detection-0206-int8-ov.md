# OpenVINO/face-detection-0206-int8-ov

## Resumen

face-detection-0206-int8-ov es un detector de rostros basado en la arquitectura ResNet-152 con cabecera ATSS, desarrollado originalmente por Intel dentro de su Open Model Zoo y redistribuido en Hugging Face por la organizacion OpenVINO. No es un modelo generativo: es un modelo discriminativo de vision por computador especializado en localizar y puntuar rostros humanos en imagenes, con un pipeline de object detection y una ventana de entrada fija de 640x640 pixeles.

Esta version concreta ha sido convertida al formato OpenVINO IR (Intermediate Representation) y cuantizada a INT8 mediante NNCF con cuantizacion post-entrenamiento en modo mixto, usando 300 imagenes del conjunto de entrenamiento de WIDER FACE como dataset de calibracion. El resultado es un paquete de aproximadamente 0,1 GB con pesos y activaciones en INT8, pensado para inferencia de baja latencia en CPU y GPU de Intel.

Su relevancia practica radica en que permite desplegar deteccion de rostros en hardware modesto (incluidos equipos de escritorio y dispositivos edge con CPU Intel) con el runtime OpenVINO 2026.5.0 o superior, sin necesidad de GPU dedicada y con una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-152 como backbone con cabecera de deteccion ATSS |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 1x3x640x640) |
| Tipos de cuantizacion | INT8 (pesos y activaciones), cuantizacion post-entrenamiento con NNCF 3.4.0, preset MIXED |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`face-detection-0206.xml` y `face-detection-0206.bin`) |
| Entrada | Imagen BGR, rango 0-255, tensor NCHW float32 de 1x3x640x640, redimensionada sin mantener relacion de aspecto |
| Salida | `boxes` de forma [750, 5] (x_min, y_min, x_max, y_max en pixeles de entrada y confianza) y `labels` de forma [750] |
| Compatibilidad | OpenVINO 2026.5.0 o superior |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa. El backbone es una ResNet-152 que extrae caracteristicas de la imagen de entrada a 640x640, y la cabecera es ATSS (Adaptive Training Sample Selection), un mecanismo de asignacion de etiquetas para deteccion anchor-based que adapta dinamicamente el umbral de seleccion de muestras positivas y negativas segun la distribucion estadistica de distancias entre anchors y objetos. La salida son hasta 750 cajas candidatas con su puntuacion de confianza.

El modelo original de Intel fue entrenado para deteccion de rostros y distribuido en FP32 dentro del Open Model Zoo. La version aqui descrita se obtiene mediante cuantizacion post-entrenamiento con NNCF 3.4.0, usando el preset MIXED (que combina cuantizacion de pesos y activaciones con control de precision para capas sensibles) y 300 imagenes del split de entrenamiento de WIDER FACE como dataset de calibracion. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset de entrenamiento original, ni si se aplicaron tecnicas de ajuste fino adicionales.

## Capacidades

- Deteccion de rostros en imagenes: devuelve cajas delimitadoras con coordenadas en pixeles de la entrada y una puntuacion de confianza por deteccion.
- Hasta 750 detecciones candidatas por imagen, lo que permite manejar escenas con muchas caras.
- Inferencia optimizada para CPU y GPU de Intel mediante OpenVINO Runtime; el paquete INT8 esta indicado para CPU y GPU (para NPU se recomienda el paquete FP16).
- Ejecucion sobre el runtime OpenVINO con API de Python (`ov.Core().compile_model`) y modelos compilados para dispositivos `CPU` o `GPU`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni multilingues: es exclusivamente un modelo de vision para deteccion de rostros.

## Casos de uso

- Control de acceso y presencia en edificios: el modelo procesa fotogramas de camara a 640x640 y devuelve las cajas de cada rostro con su confianza, lo que permite contar personas o verificar la presencia de una cara frente a una puerta con un umbral de confianza configurable (por ejemplo, 0,5) en una CPU Intel sin GPU dedicada.
- Anonimizacion de rostros en imagenes y video: integrado en un pipeline de preprocesado que detecta las caras y aplica desenfoque o pixelado sobre las cajas devueltas, util para cumplir requisitos de privacidad en publicacion de material audiovisual.
- Analisis de aforo y aglomeraciones: al devolver hasta 750 detecciones por imagen, es adecuado para contar rostros en escenas concurridas (eventos, transporte publico) y estimar densidad de personas en tiempo casi real sobre CPU.
- Automatizacion de galerias fotograficas: deteccion previa de rostros para recortar y clasificar imagenes por persona en herramientas de gestion documental o archivos fotograficos, usando la caja de mayor confianza como region de interes para un modelo de reconocimiento posterior.
- Sistemas de videovigilancia en edge: al estar cuantizado a INT8 y ser compatible con OpenVINO 2026.5.0, puede desplegarse en equipos compactos con CPU Intel o en dispositivos con GPU integrada, procesando flujos de camara con baja latencia.
- Preprocesado para modelos de reconocimiento facial o analisis de emociones: actua como etapa de deteccion que alimenta recortes de rostro a un modelo posterior de identificacion o de atributos faciales, reduciendo el coste computacional de procesar la imagen completa.
- Moderacion de contenido en plataformas: deteccion de rostros para marcar imagenes que contienen personas y aplicar politicas de revision o etiquetado automatico antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, recall, etc.) ni comparativas con el modelo FP32 original, y la busqueda web realizada solo devuelve documentacion general de OpenVINO, no resultados de evaluacion de este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en INT8, por lo que la huella de memoria del modelo es del orden de decenas de MB, muy inferior a la de un modelo generativo.
- GPU recomendadas: el paquete INT8 esta indicado para CPU y GPU de Intel con OpenVINO; no se especifican modelos de GPU concretos (A100, H100, RTX 4090) porque el modelo esta orientado a hardware Intel y a despliegue en CPU/GPU integrada.
- Cabe en consumer GPU y en CPU: si, es un modelo pequeno (0,1 GB) que cabe holgadamente en cualquier GPU consumer y en CPU convencional; la model card indica explicitamente usar CPU o GPU con este paquete INT8.
- Opciones de despliegue: OpenVINO Runtime 2026.5.0 o superior (API de Python, `ov.Core().compile_model`), con dispositivos `CPU` o `GPU`. Para NPU se recomienda el paquete FP16 en lugar de este INT8. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face-detection-0206-int8-ov | ResNet-152 + ATSS | 1x3x640x640 | INT8 (NNCF) | Apache 2.0 | Hugging Face (OpenVINO) |
| face-detection-0206 (FP32, Open Model Zoo) | ResNet-152 + ATSS | 1x3x640x640 | FP32 | Apache 2.0 | storage.openvinotoolkit.org |
| face-detection-0206 (FP16, Open Model Zoo) | ResNet-152 + ATSS | 1x3x640x640 | FP16 | Apache 2.0 | storage.openvinotoolkit.org |

La comparativa se limita a las variantes del mismo modelo original (FP32, FP16 e INT8) porque la informacion disponible no incluye otros detectores de rostros con los que contrastar parametros, contexto o rendimiento. No se dispone de datos de benchmarks que permitan comparar la precision de la version INT8 frente a la FP32.

## Limitaciones y advertencias

- La model card remite a la documentacion del modelo original (face-detection-0206 en Open Model Zoo) para las limitaciones detalladas; no se enumeran en esta ficha.
- Al ser un modelo cuantizado a INT8, es esperable una perdida de precision frente a la version FP32, aunque no se cuantifica en la informacion disponible.
- El paquete INT8 esta pensado para CPU y GPU; para inferencia en NPU se debe usar el paquete FP16, por lo que este artefacto no es adecuado para aceleradores NPU.
- La entrada debe ser una imagen BGR en rango 0-255 redimensionada a 640x640 sin mantener la relacion de aspecto, y las coordenadas de salida deben reescalarse a las dimensiones originales de la imagen.
- Requiere OpenVINO 2026.5.0 o superior; versiones anteriores del runtime no son compatibles con este IR.
- Es un modelo de deteccion de rostros: no realiza reconocimiento de identidad, no genera texto ni soporta tool calling, y su uso en aplicaciones de vigilancia o biometria debe evaluarse frente a la normativa aplicable de proteccion de datos.
- La licencia Apache 2.0 permite uso comercial, pero el uso debe respetar los principios de derechos humanos declarados por Intel en la model card.
- Riesgo de sesgo: no se dispone de informacion sobre la composicion demografica del dataset de entrenamiento ni sobre el rendimiento diferencial por genero, edad o tono de piel.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/face-detection-0206-int8-ov
- Modelo original en Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/face-detection-0206/README.md
- Licencia del Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion y cuantizacion de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/quantizing-models-post-training.html
- OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio de OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
- Pesos FP32 originales: https://storage.openvinotoolkit.org/repositories/open_model_zoo/2023.0/models_bin/1/face-detection-0206/
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Instalacion de OpenVINO 2026.5.1: https://docs.openvino.ai/install
- OpenVINO en Wikipedia: https://en.wikipedia.org/wiki/OpenVINO
