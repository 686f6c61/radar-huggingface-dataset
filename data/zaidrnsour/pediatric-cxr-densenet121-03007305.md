# ZaidRNsour/pediatric-cxr-densenet121-03007305

## Resumen

`pediatric-cxr-densenet121-03007305` es un clasificador binario de imagenes de radiografia de torax pediatrica, desarrollado por ZaidRNsour y publicado en Hugging Face. Se construye sobre `timm/densenet121.ra_in1k` de Ross Wightman (DenseNet-121 preentrenada en ImageNet bajo licencia Apache 2.0) sustituyendo la cabeza clasificadora original de 1.000 clases por una cabeza de dos logits que distingue entre NORMAL y PNEUMONIA.

El modelo se distribuye exclusivamente en formato ONNX (version FP32 y version INT8 con cuantizacion estatica QDQ) y esta pensado para uso educativo y de investigacion en imagen medica, no para uso clinico. La relevancia practica reside en su ligereza: 28,22 MB en FP32 y 8,07 MB en INT8, lo que permite desplegarlo en entornos con recursos muy limitados mediante `onnxruntime`.

El entrenamiento se realizo con 4.063 imagenes redimensionadas del dataset de Kermany et al. (chest X-ray pneumonia) y se evaluo con 843 imagenes internas y 500 casos externos de RSNA-STR. El rendimiento interno es alto (AUC 0,9934 en FP32), pero la precision sobre el conjunto externo cae al 44,8%, lo que evidencia una degradacion severa bajo cambio de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN con conexiones densas, `timm/densenet121.ra_in1k`) |
| Parametros totales | no disponible (el fichero FP32 ONNX ocupa 28,22 MB; el INT8, 8,07 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 1x3x224x224) |
| Tipos de cuantizacion | FP32 y INT8 con cuantizacion estatica QDQ (primera convolucion en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`fp32.onnx`, `int8.onnx`) |
| Modelo base | `timm/densenet121.ra_in1k` |
| Pipeline | image-classification |
| Clases de salida | 2 logits en orden NORMAL, PNEUMONIA |

## Arquitectura y entrenamiento

La arquitectura es una DenseNet-121 preentrenada en ImageNet (`timm/densenet121.ra_in1k`, recipe RandAugment), adaptada a clasificacion binaria de radiografias de torax. Se reemplazo el clasificador original por una cabeza de dos logits; solo se entrenaron el ultimo bloque, la normalizacion final y la nueva cabeza, usando entropia cruzada ponderada por clase durante cuatro epocas, con seleccion del checkpoint segun AUC de validacion.

Los datos de entrenamiento son 4.063 imagenes redimensionadas del dataset de Kermany et al. (Chest X-ray pneumonia, CC BY 4.0), agrupadas por nombre de fichero. El conjunto de test contiene 843 imagenes internas y 500 casos externos de RSNA-STR obtenidos del NIH Clinical Center. El preprocesado especificado es: conversion a escala de grises, redimensionado bilineal a 224x224, division por 255, replicacion a RGB y normalizacion con `preprocess.json`; la entrada se pasa como float32 NCHW [1,3,224,224] y se aplica softmax a los logits, con umbral 0,5 sobre la segunda probabilidad.

## Capacidades

- Clasificacion binaria de radiografias de torax: NORMAL frente a PNEUMONIA.
- Inferencia sobre imagenes individuales con entrada fija 224x224 en NCHW.
- Exportacion ONNX para ejecucion con `onnxruntime.InferenceSession`.
- Dos variantes de precision: FP32 para maxima fidelidad e INT8 para despliegue con huella de memoria reducida (8,07 MB).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidad multilingue ni de modulo de vision generativa; es un clasificador puro.

## Casos de uso

- Prototipado educativo de pipelines de clasificacion medica: permite a estudiantes y docentes construir un clasificador binario end-to-end con `onnxruntime` y las instrucciones de preprocesado incluidas, sin necesidad de GPU.
- Screening experimental de bajo coste en Raspberry Pi o dispositivos edge: la version INT8 de 8 MB cabe en memoria sin problemas y puede integrarse en demostraciones de triaje offline en entornos academicos.
- Investigacion sobre cambio de dominio y cuantizacion: la discrepancia entre el AUC interno (0,9934) y la precision externa (44,8%) lo convierte en un caso de estudio realista sobre generalizacion y calibracion en imagen medica.
- Comparativa de modelos ligeros para radiografia de torax: sirve como baseline DenseNet-121 para contrastar con ViT, EfficientNet o modelos multimodales en estudios academicos.
- Componente de un sistema de anotacion asistida en investigacion: puede integrarse como primera etapa de filtrado en pipelines de revision de datasets bajo supervision humana.
- Validacion de infraestructura de despliegue ONNX: permite probar servidores de inferencia con `onnxruntime-server`, Triton o FastAPI sin depender de GPUs GPU ni cuantizaciones adicionales.

## Benchmarks y rendimiento

| ONNX | MB | Precision interna | AUC | Sensibilidad | Especificidad | Precision externa |
|---|---:|---:|---:|---:|---:|---:|
| fp32.onnx | 28,22 | 95,49% | 0,9934 | 95,00% | 96,71% | 44,8% |
| int8.onnx | 8,07 | 95,97% | 0,9939 | 95,67% | 96,71% | 44,6% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo es lo suficientemente pequeno para ejecutarse en CPU. La version FP32 de 28,22 MB cabe en cualquier entorno con menos de 100 MB de memoria disponible; la version INT8 de 8,07 MB es aun mas ligera.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU, GPU consumer (RTX 4090, RTX 3060, etc.) o incluso en dispositivos embebidos (Raspberry Pi, Jetson Nano) mediante `onnxruntime`.
- Cabe holgadamente en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `onnxruntime.InferenceSession` (metodo oficial documentado en la model card), servidores ONNX Runtime, Triton Inference Server, o envoltorios FastAPI/Flask.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (28,22 MB / 8,07 MB), se espera inferencia en decenas de milisegundos en CPU moderna, pero no se publica una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZaidRNsour/pediatric-cxr-densenet121-03007305 | no disponible (28,22 MB FP32 / 8,07 MB INT8) | no aplica | AUC interno 0,9934; precision externa 44,8% | Apache 2.0 | Hugging Face |
| timm/densenet121.ra_in1k | ~8M (arquitectura DenseNet-121) | no aplica | ImageNet top-1; no disponible el valor exacto en la informacion | Apache 2.0 | Hugging Face |
| ChestX-ray8 (Wang et al.) | no disponible | no aplica | no disponible | no disponible | Paper/dataset |

No se dispone de otros clasificadores comparables de radiografia pediatrica publicados en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado por el autor como "Educational use only. Not for clinical use". No debe emplearse en diagnostico real.
- El autor advierte explicitamente contra la subida de imagenes privadas.
- La precision cae drasticamente en datos externos: 44,8% en FP32 y 44,6% en INT8 sobre 500 casos RSNA-STR, frente al 95%+ interno.
- La version INT8 marca como positivos 274 de 376 negativos externos, lo que indica un sesgo marcado hacia la clase PNEUMONIA bajo cambio de distribucion.
- Las puntuaciones no estan calibradas y son poco fiables bajo cambio de distribucion.
- El agrupamiento por nombre de fichero puede mezclar estudios relacionados entre train y test, elevando artificialmente las metricas internas.
- El endpoint externo utilizado es opacidad, un proxy imperfecto de neumonia.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias del autor restringen el uso clinico.
- No hay informacion sobre sesgos demograficos, etnicos ni de edad, a pesar de tratarse de un modelo pediatrico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZaidRNsour/pediatric-cxr-densenet121-03007305
- Modelo base (`timm/densenet121.ra_in1k`): https://huggingface.co/timm/densenet121.ra_in1k
- Dataset Kermany et al. (Chest X-ray pneumonia): https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia
- RSNA Pneumonia Detection Challenge: https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pneumonia-detection-challenge-2018
- Wang et al., ChestX-ray8, CVPR 2017 (referencia citada por el autor): no disponible enlace directo en la informacion proporcionada
- Shih et al., Radiology AI 2019: https://doi.org/10.1148/ryai.2019180041
