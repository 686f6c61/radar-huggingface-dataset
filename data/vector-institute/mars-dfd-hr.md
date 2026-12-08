# vector-institute/mars-dfd-hr

## Resumen

DFD-HR (MARS) es un detector de deepfakes en vídeo desarrollado por Vector Institute. Se trata de una reimplementación del baseline DFD-HR original (Sun et al., CVPR 2026) entrenada bajo el protocolo MARS del propio Vector Institute, por lo que sus pesos y resultados numéricos no coinciden con los del paper original. El modelo clasifica cada fotograma de un vídeo como auténtico o manipulado y agrega las puntuaciones por clip para emitir un veredicto a nivel de vídeo.

Arquitectura basada en un encoder CLIP ViT-L/14 congelado al que se le acoplan adaptadores de mezcla de expertos (MoE) entrenables, junto con routers de token y de capa. El modelo completo cuenta con 103.671.938 parámetros, de los cuales solo los adaptadores, routers y la cabeza de clasificación son entrenables; el encoder CLIP se descarga aparte desde OpenAI. El repositorio ocupa 4,5 GB e incluye pesos en safetensors (415 MB, sin encoder) y en ONNX (1,64 GB en fp32 y 0,83 GB en fp16).

Es relevante ahora porque ofrece un pipeline listo para producción con ONNX Runtime, sin necesidad de PyTorch ni del repositorio de código, y publica rangos de percentiles calibrados sobre vídeos auténticos y manipulados. Su licencia Apache 2.0 facilita el uso comercial, algo poco habitual en detectores de deepfakes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 congelado con adaptadores MoE, routers de token y de capa, y cabeza de clasificación |
| Parametros totales | 103.671.938 |
| Parametros activos | no disponible (no es un MoE de decodificación; los adaptadores MoE son internos por capa) |
| Longitud de contexto | no aplica (modelo de visión por vídeo); entrada de 64 fotogramas por clip |
| Tipos de cuantizacion | float32 y float16 en ONNX; safetensors en precisión de entrenamiento |
| Idiomas soportados | no disponible (modelo de clasificación visual, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo parte de un encoder CLIP ViT-L/14 congelado. Cada fotograma se procesa dos veces: como vista global de 224 x 224 y como cuatro teselas de 224 x 224 extraídas de un fotograma redimensionado a 448 x 448. En los últimos bloques, un router de tokens selecciona únicamente los tokens con mayor puntuación y un router de capa permite que una vista termine antes de tiempo, reduciendo el coste computacional. La puntuación de clip es la media de las puntuaciones de los fotogramas, y la puntuación de vídeo es la media de probabilidades de manipulación sobre todos sus clips.

El entrenamiento se realizó mediante fine-tuning sobre 4 GPU NVIDIA A40 durante 86,11 horas GPU, con un consumo medido de 24,80 kWh y 1,6054 kg de CO2 equivalente (CodeCarbon, región de Ontario, Canadá). Los datos, la optimización y la selección de checkpoint siguen el protocolo MARS, no el del paper original de DFD-HR. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Clasificación binaria de fotogramas de vídeo como auténticos o manipulados (deepfake detection).
- Detección de falsificaciones a nivel de vídeo mediante agregación de puntuaciones por clip.
- Procesamiento de vídeo por clips de 64 fotogramas con stride de 2 (se conservan los fotogramas 0, 2, 4...).
- Manejo de vídeos cortos o clips incompletos mediante padding por repetición del último fotograma y máscara `n_valid`.
- Inferencia sin PyTorch mediante ONNX Runtime (CPU o GPU), con grafos fp32 y fp16.
- Salida de probabilidad calibrable (`fake_prob`) y logits por clip.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un clasificador visual puro.

## Casos de uso

- Moderación de contenido en plataformas de vídeo: integración del grafo ONNX en el pipeline de subida para puntuar cada vídeo y marcar automáticamente aquellos con alta probabilidad de manipulación antes de la revisión humana.
- Verificación periodística: análisis de clips virales para detectar posibles deepfakes antes de su publicación, usando los percentiles de `usual_ranges.json` como referencia de decisión.
- Detección de fraude por suplantación de identidad en videollamadas o KYC: puntuación de fotogramas en tiempo casi real con ONNX Runtime en GPU para señalar vídeos sintéticos.
- Monitorización de campañas de desinformación: procesamiento por lotes de grandes volúmenes de vídeo con batch 2 en ONNX Runtime, agregando puntuaciones por clip para priorizar la revisión.
- Forense digital: generación de informes periciales con la probabilidad por clip y por vídeo, apoyándose en los rangos de percentiles publicados para justificar umbrales.
- Investigación en detección de deepfakes: uso como baseline reproducible bajo el protocolo MARS para comparar con otros detectores, con pesos safetensors y código disponible en GitHub.
- Despliegue en entornos sin PyTorch: uso del grafo ONNX completo (encoder incluido) en servicios ligeros con solo ONNX Runtime, útil en infraestructuras con restricciones de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (AUC, accuracy, etc.) ni comparaciones numéricas con otros detectores; solo se indica que los números difieren de los del paper original de DFD-HR por seguir el protocolo MARS.

## Requisitos de hardware

- VRAM estimada: el grafo ONNX fp32 ocupa 1,64 GB y el fp16 0,83 GB; el consumo real de GPU por clip se documenta en `serving.json` (batch 1 y 2), pero el valor concreto no está disponible en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 4 x NVIDIA A40; para inferencia, cualquier GPU con al menos ~2-3 GB libres para el grafo fp16 debería ser suficiente, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 4 GB o más (RTX 3050, RTX 4060, etc.), dado el tamaño del grafo fp16, aunque no se confirma explícitamente.
- Opciones de despliegue: ONNX Runtime (GPU o CPU) con `onnxruntime-gpu` o `onnxruntime`; PyTorch con el repositorio `VectorInstitute/mars` y `uv sync` para la versión safetensors.
- Latencia y throughput: no disponibles; `serving.json` incluye tiempos medidos por clip con ONNX Runtime, pero los valores no se reproducen en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| vector-institute/mars-dfd-hr | 103,7 M (adaptadores + cabeza; encoder CLIP aparte) | 64 fotogramas por clip, 448 x 448 | Apache 2.0 | Hugging Face, ONNX y safetensors |
| DFD-HR original (Sun et al., CVPR 2026) | no disponible | no disponible | no disponible | código en GitHub (Disguiser15/DFD-HR) |
| CLIP ViT-L/14 (openai) | ~428 M | imagen única 224 x 224 | MIT (según OpenAI) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Las puntuaciones no están calibradas; es necesario elegir un umbral sobre datos de validación propios del dominio de uso.
- Los resultados numéricos no coinciden con los del paper original de DFD-HR, ya que el entrenamiento sigue el protocolo MARS.
- El encoder CLIP ViT-L/14 no está incluido en `model.safetensors` y se descarga desde OpenAI en el primer uso, lo que requiere conectividad y añade una dependencia externa.
- El modelo está diseñado para vídeo; no procesa texto, audio ni imágenes estáticas de forma nativa.
- No se documentan sesgos conocidos ni limitaciones por idioma (no aplica al ser un clasificador visual).
- Riesgo de falsos positivos y negativos en vídeos con compresión agresiva, baja resolución o manipulaciones no representadas en el conjunto de entrenamiento; no se cuantifica en la información disponible.
- El padding por repetición del último fotograma en clips cortos puede introducir artefactos que afecten a la puntuación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base CLIP tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/vector-institute/mars-dfd-hr
- Paper MARS (arXiv): https://arxiv.org/abs/2611.12508
- Repositorio de código MARS: https://github.com/VectorInstitute/mars
- Colección MARS en Hugging Face: https://huggingface.co/vector-institute/mars
- Código original de DFD-HR: https://github.com/Disguiser15/DFD-HR
- Modelo base CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
