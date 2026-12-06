# yasirali110/geodetect-ai-resnet18

## Resumen

geodetect-ai-resnet18 es un modelo de clasificación de imágenes por satélite publicado en Hugging Face por el usuario yasirali110. Se distribuye como un checkpoint de PyTorch con pipeline `image-classification` y está entrenado sobre el dataset EuroSAT, un conjunto de imágenes Sentinel-2 que cubre diez clases de uso del suelo (bosque, río, carretera, cultivos, etc.). El modelo se apoya en la arquitectura ResNet-18, una CNN residual de 18 capas ampliamente utilizada como baseline en visión por computador.

El interés del modelo radica en su carácter práctico: al emplear una red ligera y un dataset estandarizado, sirve como punto de partida para tareas de teledetección con requisitos de cómputo modestos. No obstante, el repositorio presenta señales de ser un experimento personal: cero descargas, cero likes, tamaño de repo reportado como 0.0 GB y acceso restringido (gated) que exige aceptar condiciones en Hugging Face antes de descargar los pesos.

La información pública disponible es muy limitada: no se detallan parámetros, contexto (no aplica, es una CNN), datos de entrenamiento concretos, métricas ni hiperparámetros. Esta ficha se completa con los datos verificables del repositorio y con las características conocidas de la arquitectura ResNet-18 y del dataset EuroSAT, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, 18 capas) |
| Parametros totales | no disponible en el repo (ResNet-18 estándar: ~11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada típica 224x224 px en 3 canales RGB) |
| Tipos de cuantizacion | no disponible (pesos PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas del dataset EuroSAT en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint `.pth`/`.pt`; no se especifica en la información disponible) |

## Arquitectura y entrenamiento

La arquitectura es ResNet-18, una red neuronal convolucional residual introducida por He et al. (2015). Consta de una convolución inicial 7x7 con stride 2, seguida de cuatro etapas de bloques residuales básicos (dos convoluciones 3x3 por bloque) con 64, 128, 256 y 512 canales respectivamente, y una capa fully connected final adaptada al número de clases. Su diseño con conexiones residuales mitiga el problema de desvanecimiento del gradiente y permite entrenar redes profundas con un coste computacional bajo (~1,8 GFLOPs por imagen a 224x224).

El entrenamiento se realizó sobre EuroSAT, un dataset de 27.000 imágenes Sentinel-2 de 64x64 píxeles (habitualmente reescaladas a 224x224) distribuidas en diez clases: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake. No se dispone de información sobre el número de épocas, el optimizador, la composición exacta del split, el uso de aumentación de datos ni si se aplicó fine-tuning desde pesos preentrenados en ImageNet. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.), lo cual es esperable en una CNN clásica de clasificación.

## Capacidades

- Clasificación de imágenes por satélite en diez categorías de uso del suelo (EuroSAT).
- Inferencia sobre imágenes RGB de 64x64 o 224x224 píxeles, según el preprocesado aplicado.
- Integración con PyTorch y con la API `transformers`/`timm` para pipelines de clasificación.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta razonamiento multi-paso ni comportamiento agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Salida limitada a logits/probabilidades sobre las diez clases de EuroSAT.

## Casos de uso

- Monitorización de cambios en la cobertura terrestre: clasificar tiles Sentinel-2 de una región y comparar la distribución de clases entre fechas para detectar deforestación o expansión urbana; la red es lo bastante ligera para procesar lotes grandes en CPU o GPU modesta.
- Etiquetado automático de datasets geoespaciales: usar el modelo como preetiquetador para acelerar la anotación manual de imágenes satelitales en proyectos de teledetección.
- Prototipado rápido de pipelines de clasificación: servir como baseline en cuadernos de experimentación con EuroSAT antes de escalar a arquitecturas mayores (ResNet-50, ViT, ConvNeXt).
- Educación y docencia: ejemplo didáctico de fine-tuning de una CNN en un dataset estándar, con licencia MIT que facilita su uso en cursos y talleres.
- Sistemas de alerta temprana de incendios o inundaciones: clasificar zonas de agua (clase SeaLake/River) y vegetación (Forest) para generar capas de riesgo a bajo coste.
- Clasificación de uso agrícola: distinguir AnnualCrop, PermanentCrop y Pasture para estimaciones preliminares de superficie cultivada en regiones cubiertas por Sentinel-2.
- Despliegue en dispositivos edge: al ser una ResNet-18, puede exportarse a ONNX/TorchScript y ejecutarse en GPUs integradas o incluso CPU para aplicaciones de campo con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión, matriz de confusión ni comparación con otros modelos sobre EuroSAT.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (ResNet-18 ocupa ~45 MB de pesos); en FP16, ~25 MB. A 224x224 con batch pequeño, el consumo total ronda 0,5-1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; RTX 3060/4060, T4, L4, A10, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 2050, e incluso en CPU (inferencia de decenas de imágenes por segundo en un núcleo moderno).
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime, TensorRT, o servidores de inferencia como TorchServe y BentoML. No hay versiones GGUF ni integración con llama.cpp/Ollama (no aplica).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una RTX 4090 se esperaría un throughput de miles de imágenes por segundo con batch grande, pero es una estimación, no un dato del repo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geodetect-ai-resnet18 | ResNet-18 | ~11,7 M (estándar) | 224x224 px | MIT | Hugging Face, acceso gated |
| ResNet-50 (ImageNet) | ResNet-50 | ~25,6 M | 224x224 px | BSD-3 (torchvision) | Amplia, sin restricciones |
| ViT-Base/16 | Vision Transformer | ~86 M | 224x224 px | Apache 2.0 (varios) | Amplia |
| EfficientNet-B0 | CNN con compound scaling | ~5,3 M | 224x224 px | Apache 2.0 (timm) | Amplia |

La comparación con alternativas específicas para EuroSAT no está disponible en la información proporcionada. Frente a ResNet-50, este modelo ofrece menor coste computacional a cambio de menor capacidad; frente a ViT-Base, es mucho más ligero pero con menor precisión potencial en datasets grandes.

## Limitaciones y advertencias

- El repositorio está en acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que añade fricción a la reproducibilidad.
- No se documentan métricas de rendimiento, split de validación ni hiperparámetros; la calidad real del checkpoint es desconocida.
- El modelo está especializado en las diez clases de EuroSAT y en imágenes Sentinel-2 de 64x64 px reescaladas; generalizar a otras resoluciones, sensores o regiones geográficas puede degradar la precisión.
- Riesgo de sesgo geográfico: EuroSAT cubre principalmente Europa, por lo que el modelo puede fallar en paisajes de otras regiones (África, Asia, América).
- Riesgo de alucinación no aplica (no es generativo), pero sí de clasificaciones erróneas confiadas en clases visualmente similares (Pasture vs HerbaceousVegetation, River vs SeaLake).
- Licencia MIT permite uso comercial, pero conviene verificar la procedencia de los datos y los pesos antes de desplegarlo en producción.
- Sin mantenimiento aparente: cero descargas y cero likes sugieren un proyecto personal sin comunidad ni soporte.
- No hay versiones cuantizadas, ONNX ni TF publicadas, lo que obliga a convertir manualmente para despliegues optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/yasirali110/geodetect-ai-resnet18
- Dataset EuroSAT (referencia): https://github.com/phelber/EuroSAT
- Paper EuroSAT: https://arxiv.org/abs/1709.00029
- Paper ResNet: https://arxiv.org/abs/1512.03385
- Documentación PyTorch: https://pytorch.org/docs/stable/index.html
