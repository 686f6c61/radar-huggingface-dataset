# nxp/centernet-mobilenetv2-imx

## Resumen

CenterNet MobileNetV2 FPN es un detector de objetos de una etapa y sin anclas (anchor-free) que representa cada objeto mediante el punto central de su caja delimitadora. Este repositorio, publicado por NXP, distribuye la variante 512x512 del modelo original del TensorFlow Model Garden, cuantizada a int8 y compilada específicamente para las plataformas de borde de NXP: i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El modelo detecta las 80 clases de COCO y está pensado para inferencia en MPUs embebidas con aceleradores NPU integrados.

La relevancia de esta ficha no reside en el modelo en sí, sino en el trabajo de despliegue: NXP ha realizado cirugía de grafo para eliminar el post-procesamiento del grafo exportado, ha aplicado cuantización post-entrenamiento int8 completa con calibración sobre 100 imágenes de COCO 2017 val, y ha compilado los artefactos con Vela (Ethos-U65) y el SDK eIQ Neutron (i.MX 95/952). El resultado es un conjunto de ficheros `.tflite` listos para ejecutar en hardware concreto, algo poco habitual en los repositorios de modelos de visión.

Con 2,36 M de parámetros, 4,72 GFLOPs y un fichero int8 de 2,8 MB, es un modelo extremadamente ligero orientado a visión embebida, no a servidores. No es un modelo de lenguaje ni un modelo generativo: es un detector de objetos puro. Cualquier evaluación debe hacerse en ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet (one-stage, anchor-free) con backbone MobileNetV2 + FPN |
| Parametros totales | 2,36 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 512x512) |
| Tipos de cuantizacion | int8 completa (pesos y activaciones), entrada int8, salida float32 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT (modelo derivado); modelo original Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), incluidos artefactos precompilados con Vela y Neutron |
| Entrada | Imagen RGB (1, 512, 512, 3), int8 |
| Salida | Cinco tensores float32 (heatmap, box-size, offset y tensores intermedios residuales) |
| FLOPs | 4,72 G |
| Tamano del fichero int8 | 2,8 MB |
| Framework de origen | TensorFlow Model Garden (TF2 Detection Zoo) |
| Clases detectadas | 80 clases COCO |

## Arquitectura y entrenamiento

CenterNet es un detector de una etapa que formula la detección como estimación de keypoints: predice un mapa de calor (heatmap) con los centros de las cajas, junto con tensores de tamaño de caja y de offset del centro. El backbone MobileNetV2 con FPN mantiene el coste computacional bajo, lo que lo hace adecuado para MPUs embebidas. El modelo original permite sustituir el backbone (por ejemplo, por ResNet) eligiendo otro checkpoint del TF2 Detection Zoo.

El entrenamiento original corresponde al TensorFlow Model Garden y no se detalla en la información disponible (número de tokens no aplica; composición del dataset de entrenamiento no especificada, aunque la evaluación y calibración usan COCO 2017). Las modificaciones de NXP son tres: cirugía de grafo mediante el parche `centernet.patch`, que elimina el post-procesamiento interno del grafo exportado para que devuelva tensores crudos; cuantización post-entrenamiento int8 completa calibrada con 100 imágenes aleatorias de COCO 2017 val redimensionadas a 512x512; y compilación para Ethos-U65 (i.MX 93, Vela con `--accelerator-config ethos-u65-256 --optimise Performance`) y conversión para la NPU Neutron (i.MX 95/952, SDK eIQ Neutron 3.1.3, 3.2.1 y 3.2.3). El post-procesamiento (decodificación top-K del heatmap y NMS) se realiza fuera del grafo, en `example.py` y `evaluate.py`.

## Capacidades

- Detección de objetos en imágenes RGB de 512x512 para las 80 clases de COCO.
- Detección de una etapa sin anclas, con representación por punto central de la caja.
- Inferencia cuantizada int8 con entrada int8 y salida float32.
- Ejecución en NPU: Ethos-U65 en i.MX 93 y Neutron NPU en i.MX 95 e i.MX 952; LiteRT en i.MX 8M Plus.
- Post-procesamiento externo (top-K y NMS) implementado en Python de referencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Detección de objetos en cámaras de vigilancia embebidas: el modelo cabe en 2,8 MB y se ejecuta en la NPU del i.MX 8M Plus o i.MX 93, permitiendo procesar flujos de vídeo en el propio dispositivo sin enviar imágenes a la nube.
- Automoción y ADAS de bajo coste: detección de peatones, vehículos y señales en tiempo real sobre i.MX 95, donde la NPU Neutron acelera la inferencia int8 y el consumo energético se mantiene bajo.
- Robótica de almacén: localización de objetos y palés mediante las 80 clases COCO para tareas de manipulación, con latencia determinista al ejecutarse en NPU dedicada.
- Control de calidad industrial: detección de defectos o piezas en cintas transportadoras usando las clases COCO como proxy o reentrenando el modelo con un dataset propio (el backbone es sustituible).
- Domótica y wearables: detección de presencia o personas en dispositivos alimentados por batería gracias al reducido coste computacional (4,72 GFLOPs) y al tamaño del fichero.
- Prototipado rápido en el ecosistema NXP: los artefactos precompilados por BSP permiten validar un pipeline de detección en i.MX 93/95/952 sin pasar por el proceso de compilación con Vela o Neutron SDK.
- Puerta de entrada a modelos mayores: sirve como baseline ligero para comparar latencia y precisión antes de migrar a detectores más pesados en la misma plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (mAP) ni de latencia para este modelo cuantizado; únicamente especifica FLOPs (4,72 G), parámetros (2,36 M) y tamaño del fichero int8 (2,8 MB).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU; el modelo está diseñado para MPUs con NPU. El fichero int8 ocupa 2,8 MB y la memoria de trabajo depende del runtime LiteRT y de los tensores intermedios.
- GPU recomendadas: no aplica; el destino son NPU integradas (Ethos-U65, Neutron) y CPU ARM en i.MX 8M Plus.
- ¿Cabe en GPU de consumo? Sí, cualquier GPU moderna puede ejecutar el `.tflite` vía LiteRT/TensorFlow, pero no es el caso de uso previsto ni se han publicado cifras de rendimiento en GPU.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite) en i.MX 8M Plus; LiteRT con artefactos Vela en i.MX 93; LiteRT con artefactos Neutron en i.MX 95 e i.MX 952. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Destino |
|---|---|---|---|---|---|
| CenterNet MobileNetV2 FPN (este) | 2,36 M | 512x512 | 80 COCO | MIT (derivado), Apache-2.0 (original) | i.MX 8M Plus, i.MX 93/95/952 |
| CenterNet ResNet (TF2 Zoo) | no disponible | variable | 80 COCO | Apache-2.0 | Servidor/GPU |
| SSD MobileNetV2 (TF2 Zoo) | no disponible | variable | 80 COCO | Apache-2.0 | Servidor/GPU/edge |
| YOLO variantes ligeras | no disponible | variable | 80 COCO | variable | edge/GPU |

No se dispone de datos de rendimiento comparativo (mAP, latencia) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El post-procesamiento (top-K y NMS) no está incluido en el grafo; es obligatorio implementarlo externamente siguiendo `example.py`, lo que añade complejidad de integración.
- La salida incluye cinco tensores, algunos residuales del grafo original tras la cirugía; es necesario consultar los índices exactos en `example.py`.
- La cuantización int8 se calibró con solo 100 imágenes de COCO 2017 val; la precisión puede degradarse en dominios alejados de COCO.
- Solo detecta las 80 clases de COCO; no es un modelo generalista ni admite prompts en lenguaje natural.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni agentes.
- Los artefactos precompilados están atados a versiones concretas de BSP y SDK (Vela `lf-6.18.20_2.0.0` / `lf-6.18.37_2.1.0`, Neutron SDK 3.1.3/3.2.1/3.2.3); usar versiones distintas requiere recompilar.
- Licencia MIT para el derivado, pero el modelo original es Apache-2.0; conviene revisar ambas condiciones para uso comercial.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y detecciones espurias en escenas con oclusiones o dominios no vistos.
- No se han publicado métricas de precisión ni latencia; la idoneidad para producción debe validarse empíricamente en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/centernet-mobilenetv2-imx
- Paper CenterNet: https://arxiv.org/abs/1904.07850
- TensorFlow Model Garden - TF2 Detection Zoo: https://github.com/tensorflow/models/blob/master/research/object_detection/g3doc/tf2_detection_zoo.md
- Repositorio TensorFlow Models: https://github.com/tensorflow/models
- Artefacto i.MX 8M Plus: https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx8mplus/centernet.tflite
- Artefacto i.MX 93 (BSP lf-6.18.20_2.0.0): https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx93/lf-6.18.20_2.0.0/centernet_vela.tflite
- Artefacto i.MX 93 (BSP lf-6.18.37_2.1.0): https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx93/lf-6.18.37_2.1.0/centernet_vela.tflite
- Artefacto i.MX 95 (Neutron SDK 3.1.3): https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx95/3.1.3/centernet_converted.tflite
- Artefacto i.MX 95 (Neutron SDK 3.2.1): https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx95/3.2.1/centernet_converted.tflite
- Artefacto i.MX 95 (Neutron SDK 3.2.3): https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx95/3.2.3/centernet_converted.tflite
- Artefacto i.MX 952 (Neutron SDK 3.1.3): https://huggingface.co/nxp/centernet-mobilenetv2-imx/blob/main/assets/imx952/3.1.3/centernet_converted.tflite
