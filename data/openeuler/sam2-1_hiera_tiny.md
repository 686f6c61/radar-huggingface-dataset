# openEuler/sam2.1_hiera_tiny

## Resumen

SAM2.1 Hiera Tiny empaquetado por openEuler para el framework IB-Robot es una distribucion del modelo Segment Anything Model 2.1 de Meta, concretamente la variante con backbone Hiera-Tiny. No se trata de un modelo de lenguaje, sino de un modelo de segmentacion de imagenes y video con prompts: recibe una imagen junto con indicaciones de punto o caja delimitadora y devuelve mascaras de instancia. El paquete anade artefactos compilados para aceleradores Ascend (310B1 y 310P1) y un manifiesto de despliegue que enruta la inferencia hacia distintos backends.

La relevancia de esta ficha no esta en el modelo base, ampliamente conocido, sino en el trabajo de integracion: openEuler proporciona pesos en formato PyTorch (`.pt`), modelos OM precompilados para Ascend con pipelines de dos etapas (encoder y decoder) y soporte para CPU y GPU NVIDIA mediante PyTorch. Esto lo hace util en entornos de robotica y edge computing donde el hardware objetivo no es una GPU convencional.

El repositorio es pequeno (0,3 GB), lo que refleja el tamano reducido del backbone Tiny, y esta publicado bajo licencia Apache-2.0. La model card no documenta capacidades de generacion de texto ni de razonamiento: es exclusivamente un componente de percepcion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera-Tiny (encoder jerarquico + decoder de mascaras con prompts) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1024x1024) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch en float32 y artefactos OM compilados para Ascend |
| Idiomas soportados | no disponible (modelo sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) y `.om` (artefactos compilados para Ascend 310B/310P) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SAM 2.1: un encoder de imagenes basado en Hiera, un mecanismo de memoria para propagacion temporal en video y un decoder ligero que transforma prompts (puntos, cajas, mascaras) en mascaras de instancia junto con predicciones de IoU. La variante Tiny reduce la profundidad y anchura del backbone respecto a las variantes Base, Large y Huge, lo que disminuye el coste computacional a cambio de cierta perdida de calidad en los bordes y en objetos pequenos.

Los detalles de entrenamiento corresponden al checkpoint original de Meta (`facebook/sam2.1-hiera-tiny`), no a esta redistribucion. La model card no especifica numero de tokens de imagen, composicion del dataset ni si hubo etapas de refinamiento posteriores; esa informacion debe consultarse en el paper de SAM 2 (arXiv:2408.00714). La innovacion aportada por openEuler es de despliegue: conversion de los pesos a formato OM para Ascend, separacion del pipeline en encoder y decoder, y definicion de interfaces de tensor explicitas (entrada `host.sam2.image` float32 [N,3,1024,1024] en NCHW; salidas `host.sam2.mask_logits`, `host.sam2.iou_predictions` y `host.sam2.low_res_masks`).

## Capacidades

- Segmentacion de instancias con prompts: genera mascaras a partir de puntos o cajas sobre una imagen.
- Generacion de mascaras de alta resolucion: la salida incluye logits de mascara a 256x256 y predicciones de IoU por mascara.
- Segmentacion en video: la arquitectura SAM 2 soporta propagacion de mascaras a lo largo de fotogramas mediante memoria, aunque la model card de este paquete se centra en la interfaz de imagen.
- Prediccion de calidad de mascara: la salida `iou_predictions` permite filtrar mascaras de baja confianza.
- Despliegue en aceleradores Ascend: artefactos OM para 310B1 (batch 1) y 310P1 (batch 4).
- Ejecucion en CPU y GPU NVIDIA mediante el backend PyTorch.
- No soporta tool calling, function calling, agentes ni generacion de texto.
- No dispone de capacidades multilingues ni de modo de razonamiento.

## Casos de uso

- Percepcion en robotica industrial: integrado en IB-Robot para segmentar objetos de interes sobre la imagen de camara y alimentar modulos de agarre o navegacion; el backbone Tiny mantiene latencia baja en Ascend 310B.
- Segmentacion interactiva en herramientas de anotacion: un operador marca un punto y el modelo devuelve la mascara del objeto, acelerando el etiquetado de datasets de vision.
- Control de calidad en linea de produccion: con el artefacto de batch 4 para Ascend 310P1 se pueden procesar varias imagenes por ciclo y detectar defectos o piezas mal posicionadas mediante mascaras.
- Segmentacion en dispositivos edge: el bajo peso del repositorio (0,3 GB) y la compilacion OM permiten desplegar en equipos con acelerador Ascend de baja potencia sin GPU dedicada.
- Preprocesado para pipelines de vision: generar mascaras que aíslen regiones antes de pasarlas a un clasificador o a un modelo de OCR.
- Investigacion en segmentacion promptable: usar el checkpoint PyTorch como linea base ligera para comparar tecnicas de prompting o de postprocesado de mascaras.
- Prototipado en estacion de trabajo: el backend `torch_cuda` permite validar el comportamiento del modelo en GPU NVIDIA antes de pasar al despliegue en Ascend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de IoU, mAP ni comparaciones cuantitativas con otras variantes de SAM 2.1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el backbone Tiny y la entrada fija de 1024x1024 sugieren un consumo moderado, pero no se documenta una cifra.
- GPU recomendadas: cualquier GPU NVIDIA compatible con PyTorch para el backend `torch_cuda`; no se especifican modelos concretos.
- Aceleradores soportados de forma nativa: Ascend 310B1 (batch 1) y Ascend 310P1 (batch 4), con runtime ACL y artefactos OM.
- CPU: soportada mediante el backend `torch_cpu`, sin cifras de latencia publicadas.
- Opciones de despliegue: manifiesto `inference_manifest.json` (schema v3) para enrutado entre backends; PyTorch para CPU/GPU; ACL para Ascend. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openEuler/sam2.1_hiera_tiny (esta ficha) | no disponible (backbone Tiny) | imagen 1024x1024 | Segmentacion promptable | Apache-2.0 | Hugging Face, artefactos Ascend incluidos |
| facebook/sam2.1-hiera-tiny | no disponible (backbone Tiny) | imagen 1024x1024 | Segmentacion promptable | Apache-2.0 | Hugging Face, pesos PyTorch |
| facebook/sam2.1-hiera-large | no disponible (backbone Large) | imagen 1024x1024 | Segmentacion promptable | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otros modelos de segmentacion promptable | no disponible | no disponible | Segmentacion | no disponible | no disponible |

La diferencia practica frente al checkpoint original de Meta es el empaquetado: openEuler anade compilacion para Ascend, manifiesto de despliegue e integracion con IB-Robot. Frente a la variante Large, la Tiny prioriza velocidad y huella reducida sobre precision en objetos complejos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La calidad de segmentacion del backbone Tiny es inferior a las variantes Base, Large y Huge, especialmente en objetos pequenos o con bordes poco definidos.
- La model card no documenta sesgos del dataset de entrenamiento; como modelo de vision, puede heredar sesgos de representacion de las imagenes usadas por Meta.
- Riesgo de mascaras incorrectas en escenas con oclusiones severas, objetos ambiguos o prompts mal situados; la salida `iou_predictions` debe usarse para filtrar.
- La interfaz documentada asume entrada fija de 1024x1024 en NCHW float32; otras resoluciones requieren redimensionado previo.
- Los artefactos Ascend tienen batch fijo (1 en 310B1, 4 en 310P1), lo que limita el ajuste dinamico de carga.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Meta y de las dependencias del framework IB-Robot.
- El numero de descargas (7) y de likes (0) indica una adopcion muy baja; no hay evidencia comunitaria de robustez en produccion.
- No se han publicado benchmarks propios de esta redistribucion, por lo que el rendimiento debe validarse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openEuler/sam2.1_hiera_tiny
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Checkpoint original: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_tiny.pt
- Framework IB-Robot: https://gitcode.com/openeuler/IB_Robot
- Paper SAM 2: https://arxiv.org/abs/2408.00714
