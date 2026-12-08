# vector-institute/mars-gend

## Resumen

GenD es un detector de deepfakes en vídeo desarrollado por Vector Institute como parte del proyecto MARS. Se trata de una reimplementación del método GenD original (Yermakov et al., WACV 2026) entrenada bajo el protocolo unificado de MARS, lo que permite comparaciones justas con otros detectores de la misma suite. El modelo clasifica vídeos como auténticos o manipulados asignando una puntuación de probabilidad a cada clip de 64 fotogramas.

Arquitectura basada en un Vision Transformer: utiliza Perception Encoder PE-Core-L (ViT-L/14, 336x336) congelado, del que solo se entrenan las capas de normalización, seguido de una capa lineal de clasificación sobre la característica L2-normalizada. La puntuación del vídeo es la media de las puntuaciones de sus clips. El checkpoint publicado incluye únicamente las capas de normalización entrenadas y la cabeza de clasificación (0,4 MB), además de un grafo ONNX completo (1,32 GB en float32, 0,66 GB en float16) que permite inferencia sin PyTorch.

Es relevante para investigadores y desarrolladores que necesitan un detector de manipulación facial en vídeo con licencia permisiva (Apache 2.0), pesos ligeros y despliegue sencillo vía ONNX Runtime. Su rendimiento reportado (88,46 AUROC medio con 10 épocas) lo sitúa como referencia dentro del benchmark MARS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (PE-Core-L ViT-L/14, 336x336) con normalización entrenable y cabeza lineal |
| Parámetros totales | 106.498 (checkpoint safetensors: solo capas de normalización y cabeza; el encoder PE-Core-L se descarga aparte desde timm) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de vídeo; procesa clips de 64 fotogramas) |
| Tipos de cuantización | float32 (ONNX), float16 (ONNX) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (float32 y float16) |

## Arquitectura y entrenamiento

El modelo sigue el diseño GenD: cada fotograma se codifica con Perception Encoder PE-Core-L (ViT-L/14 con resolución de entrada 336x336), en el que únicamente se entrenan las capas de normalización (el resto del encoder permanece congelado). La característica agrupada se normaliza con L2 y se clasifica mediante una única capa lineal; la puntuación del clip es la media de las puntuaciones por fotograma, y la del vídeo es la media de las puntuaciones de sus clips.

El entrenamiento se realizó bajo el protocolo MARS durante 10 épocas, con 4 GPU NVIDIA A40 durante 84,94 horas GPU (24,96 kWh, 1,616 kg CO2eq según CodeCarbon, región Ontario, Canadá). El preprocesado decodifica el vídeo en RGB tomando un fotograma de cada dos, agrupa en clips consecutivos de 64 fotogramas con relleno por repetición del último fotograma, redimensiona a 336x336 (cuadrado, sin recorte, bicúbico con antialiasing) y escala a [-1, 1]. No se especifica composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Detección de deepfakes y manipulación facial en vídeo: clasifica clips como auténticos o manipulados con una probabilidad P(manipulated).
- Clasificación a nivel de vídeo: agrega puntuaciones por clip mediante media para producir un score global.
- Inferencia sin PyTorch mediante ONNX Runtime (CPU o GPU), con grafos float32 y float16.
- Procesamiento por lotes de clips (batch 1 y 2 documentados en `serving.json`).
- Manejo de vídeos de duración arbitraria mediante padding de clips cortos con `n_valid`.
- No soporta tool calling, agentes, generación de texto, visión general, audio ni razonamiento multi-paso: es un clasificador binario de vídeo.

## Casos de uso

- Moderación de contenido en plataformas: puntuar automáticamente vídeos subidos por usuarios para detectar caras manipuladas antes de publicación, usando el score medio por clip y un umbral ajustado al dominio.
- Verificación de identidad en vídeo (KYC): como señal adicional en pipelines de onboarding que ya capturan vídeo selfie, detectando deepfakes de sustitución facial.
- Monitorización de medios y fact-checking: priorizar vídeos virales sospechosos para revisión humana, ordenando por P(manipulated) calculada sobre clips de 64 fotogramas.
- Análisis forense pericial: generar una puntuación por clip que permita localizar segmentos manipulados dentro de un vídeo largo, útil como indicio para el perito.
- Investigación en detección de deepfakes: servir como baseline GenD bajo el protocolo MARS para comparar nuevos métodos con métricas homogéneas (AUROC).
- Despliegue en entornos sin PyTorch: integrar `model.fp16.onnx` con ONNX Runtime en servicios ligeros o contenedores sin dependencias de torch, reduciendo memoria GPU.
- Filtrado previo en datasets de entrenamiento: descartar vídeos manipulados de corpus audiovisuales antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

| Configuración | AUROC medio |
|---|---|
| GenD bajo receta MARS de 3 épocas (tabla principal del paper) | 65,78 |
| Este checkpoint (10 épocas) | 88,46 |

No se han publicado en la información disponible resultados desglosados por dataset (p. ej. FaceForensics++, Celeb-DF) ni comparativas numéricas con otros detectores. El archivo `usual_ranges.json` incluye percentiles del score sobre vídeos auténticos y manipulados del conjunto de test, pero no se proporcionan los valores.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX float16 ocupa 0,66 GB y el float32 1,32 GB; con activaciones y batch pequeño, la inferencia cabe holgadamente en GPUs de 8 GB o menos. Los valores medidos están en `serving.json` (no reproducidos aquí).
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime GPU; el entrenamiento usó 4x NVIDIA A40, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, prácticamente cualquier GPU consumer reciente (RTX 3060 en adelante) e incluso CPU con `onnxruntime`.
- Opciones de despliegue: ONNX Runtime (GPU o CPU) con `model.onnx` o `model.fp16.onnx`; PyTorch con el repositorio `VectorInstitute/mars` y safetensors (descarga PE-Core-L desde timm en el primer uso). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vídeo).
- Latencia y throughput: no disponibles en la información proporcionada; `serving.json` contiene tiempos medidos por clip para batch 1 y 2.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| GenD (MARS, este checkpoint) | ViT-L/14 PE-Core-L + cabeza lineal | Clips de 64 fotogramas a 336x336 | Apache 2.0 | Hugging Face, ONNX y safetensors |
| GenD original (Yermakov et al., WACV 2026) | ViT-L/14 PE-Core-L + cabeza lineal | Similar, protocolo propio | no disponible en la información | Código en github.com/yermandy/GenD |
| Otros detectores del benchmark MARS | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones no están calibradas: para tomar decisiones hay que fijar un umbral sobre datos de validación del propio dominio.
- No es el modelo original de GenD ni sus pesos: los datos, la optimización y la selección de checkpoint siguen el protocolo MARS, por lo que los números difieren del paper original.
- El checkpoint safetensors solo contiene capas de normalización y cabeza (0,4 MB); requiere descargar PE-Core-L desde timm y usar el repositorio `mars`.
- Entrenado con 10 épocas frente a las 3 de la receta compartida; la comparación directa con otros métodos MARS debe hacerse con la configuración de 3 épocas.
- Riesgo de generalización limitado a los dominios de entrenamiento (no detallados): puede degradarse ante manipulaciones, códecs, resoluciones o condiciones de iluminación distintas.
- Sin información sobre sesgos demográficos, robustez ante compresión agresiva o rendimiento en vídeos sin caras.
- El preprocesado es fijo (un fotograma de cada dos, clips de 64, 336x336): alterarlo invalida los percentiles de `usual_ranges.json`.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías del autor sobre exactitud en producción.
- No apto para generación de texto, agentes ni tareas multimodales generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vector-institute/mars-gend
- Paper MARS (arXiv 2611.12508): https://arxiv.org/abs/2611.12508
- Repositorio MARS: https://github.com/VectorInstitute/mars
- Suite MARS en Hugging Face: https://huggingface.co/vector-institute/mars
- Código original de GenD: https://github.com/yermandy/GenD
