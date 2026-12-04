# trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B

## Resumen

TranNhiem-DeepCompression-Qwen3.6-35B-A3B es una versión comprimida del modelo multimodal de mezcla de expertos Qwen3.6-35B-A3B, publicada por el desarrollador independiente trannhiem. Aplica la técnica Collaborative Deep Compression (CDC) en dos etapas: poda de expertos enrutados y cuantización NVFP4 de los expertos restantes, manteniendo atención, experto compartido, router y torre de visión en bf16. El resultado reduce el tamaño en disco de 67 GB a 22 GB y el peso en memoria de GPU de 65,5 GiB a 21,4 GiB.

El modelo conserva el 99,8% del rendimiento del original de media (al menos el 98,9% en cada uno de los ocho benchmarks evaluados), lo que lo hace relevante para despliegues en producción donde la memoria y el throughput son críticos. La arquitectura subyacente es un MoE de 40 capas con atención híbrida (lineal y completa), enrutamiento top-8 más un experto compartido y tamaño intermedio de experto de 512.

La compresión está pensada para GPUs Blackwell de NVIDIA, ya que NVFP4 es el formato nativo de 4 bits de esa generación. Se sirve con vLLM ≥ 0,30,1 y todas las mediciones de la model card se realizaron en GB200. Existe una versión v2 que elimina la poda de expertos y pierde menos precisión a cambio de 2 GB adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con 40 capas de decodificación, atención híbrida (lineal + completa), top-8 routing más experto compartido, tamaño intermedio de experto 512 |
| Parámetros totales | 17.993.110.896 (según safetensors) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 W4A4 en expertos enrutados; bf16 en atención, experto compartido, router y torre de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un MoE multimodal (`Qwen3_5MoeForConditionalGeneration`) que acepta entrada de texto, imagen y vídeo. Consta de 40 capas de decodificación con atención híbrida (lineal y completa), enrutamiento top-8 sobre 256 expertos enrutados más un experto compartido, y tamaño intermedio de experto de 512. La compresión aplicada aquí no reentrena el modelo.

La etapa de poda (pilar A) puntúa cada experto enrutado por su contribución cuando se usa: peso del router multiplicado por el tamaño de su salida, promediado sobre los tokens enrutados a él. Las puntuaciones se obtienen de 256 conversaciones de texto más 256 conversaciones de imagen, multi-imagen y vídeo. Se eliminan los 16 expertos de menor puntuación por capa, sin reentrenamiento, y los expertos conservados acumulan el 95% del peso de enrutamiento. La etapa de cuantización (pilar C) convierte los expertos enrutados restantes a NVFP4 (4 bits en pesos y activaciones) mediante NVIDIA ModelOpt. La agrupación por clustering (pilar B) no se aplicó porque requiere un kernel de tabla de búsqueda que vLLM no incluye.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y multi-imagen (pipeline image-text-to-text).
- Comprensión de vídeo (el benchmark MVBench se incluye en la evaluación).
- OCR y lectura de documentos (evaluado en OCRBench).
- Razonamiento visual y matemático sobre gráficos (ChartQA, AI2D, MMMU).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con OCR: el modelo mantiene el 99,7% del rendimiento en OCRBench (90,63 frente a 90,90 del original), por lo que puede extraer texto de facturas, formularios y escaneos con una calidad prácticamente idéntica al modelo completo ocupando un tercio de la memoria.
- Comprensión de gráficos e informes: con ChartQA al 99,6% de retención (88,17 frente a 88,52), es adecuado para pipelines que extraen tendencias y valores de gráficos de barras, líneas y sectores en dashboards automatizados.
- Descripción y moderación de vídeo: MVBench se mantiene en el 100,4% (74,85 frente a 74,54), lo que permite clasificar y resumir clips en servicios de contenido sin degradar la calidad respecto al modelo base.
- Asistente visual para atención al cliente: la retención del 99,7% en MMBench (91,18 frente a 91,43) respalda conversaciones donde el usuario adjunta capturas de pantalla o fotos de productos y espera respuestas contextuales.
- Despliegue en estaciones de trabajo Blackwell: al ocupar 21,4 GiB de VRAM, cabe en una RTX PRO 6000 Blackwell o en una DGX Spark (GB10), lo que permite servir un VLM de 35B en hardware de escritorio profesional con el kernel NVFP4 nativo de vLLM.
- Serving de alto throughput: la model card reporta un 35% más de throughput en lotes y un 49% más de capacidad de caché KV, útil para APIs internas que atienden muchas peticiones concurrentes con presupuesto de memoria limitado.
- Evaluación de razonamiento multimodal en investigación: la retención del 98,9% en MMMU (65,96 frente a 66,67) permite usar esta versión comprimida en experimentos de benchmark sin perder fidelidad estadística respecto al modelo completo.

## Benchmarks y rendimiento

Resultados de precisión (%) medidos en el mismo stack de serving. La fila de este modelo es la puntuación original más el cambio medio pareado sobre 3 semillas de calibración de poda.

| Benchmark | Original bf16 | Este modelo | Rendimiento retenido |
|---|---|---|---|
| MMLU | 82,15 | 81,66 | 99,4% |
| AI2D | 88,12 | 87,92 | 99,8% |
| ChartQA | 88,52 | 88,17 | 99,6% |
| MMBench | 91,43 | 91,18 | 99,7% |
| MMMU | 66,67 | 65,96 | 98,9% |
| MMStar | 67,40 | 67,98 | 100,9% |
| OCRBench | 90,90 | 90,63 | 99,7% |
| MVBench (vídeo) | 74,54 | 74,85 | 100,4% |

Métricas de eficiencia reportadas en la model card: reducción de tamaño del 67% (67 GB a 22 GB), +35% de throughput en lotes y +49% de capacidad de caché KV. La versión v2, sin poda de expertos, pierde −0,89 / −0,65 puntos porcentuales (greedy / sampled) frente a bf16 en una evaluación de 28 benchmarks, frente a −1,35 / −1,40 de esta versión, al mismo speed y con +2 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,4 GiB de pesos en memoria de GPU (frente a 65,5 GiB del bf16 original).
- GPU recomendadas: NVIDIA Blackwell con soporte nativo de NVFP4, es decir, RTX PRO 6000 Blackwell, DGX Spark (GB10) y GeForce RTX 50-series. Las mediciones se realizaron en GB200.
- GPUs pre-Blackwell (Hopper, Ada, Ampere) no tienen tensor cores FP4, por lo que no pueden ejecutar el camino W4A4.
- Cabe en GPU de consumo Blackwell (RTX 50-series) siempre que la VRAM total supere los 21,4 GiB de pesos más el espacio para caché KV y activaciones.
- Opciones de despliegue: vLLM ≥ 0,30,1 con el kernel MoE NVFP4 nativo. Con versiones anteriores de vLLM los expertos caen a un camino más lento de solo pesos (medido por el autor).
- Latencia y throughput: no se publican valores absolutos de latencia; solo los incrementos relativos del +35% en throughput por lotes y +49% en capacidad de caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranNhiem-DeepCompression-Qwen3.6-35B-A3B (este) | 17,99B (240/256 expertos) | No disponible | 99,8% del original de media | Apache 2.0 | Hugging Face, vLLM ≥ 0,30,1 |
| Qwen3.6-35B-A3B (base) | No disponible | No disponible | Referencia bf16 | Apache 2.0 | Hugging Face |
| TranNhiem-DeepCompression-Qwen3.6-35B-A3B-v2 | No disponible (256 expertos) | No disponible | −0,89 / −0,65 pp vs bf16 en 28 benchmarks | Apache 2.0 | Hugging Face |
| TranNhiem-DeepCompression-Gemma4-26B-A4B-it | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Requiere GPU Blackwell para el camino NVFP4 W4A4; en Hopper, Ada o Ampere no hay tensor cores FP4 y el rendimiento se degrada.
- Con vLLM anterior a 0,30,1 los expertos usan un camino de solo pesos más lento, lo que invalida las cifras de throughput de la model card.
- La poda elimina 16 de 256 expertos por capa sin reentrenamiento; aunque retiene el 95% del peso de enrutamiento, puede afectar a dominios poco representados en las 512 conversaciones de calibración.
- Los benchmarks de la model card se midieron en GB200; el autor advierte que las GPU Blackwell de estación de trabajo y consumo usan kernels FP4 distintos y su velocidad no se ha probado.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de un VLM en tareas de OCR y razonamiento visual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial; el enlace de licencia apunta al del modelo base Qwen3.6-35B-A3B.
- La versión v2 corrige parte de la pérdida de precisión (−0,89 / −0,65 pp frente a −1,35 / −1,40 de esta versión) con +2 GB de peso; esta v1 se mantiene solo por reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B
- Versión v2: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.6-35B-A3B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Release hermano (Gemma4-26B-A4B-it): https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Gemma4-26B-A4B-it
- Paper "Collaborative Deep Compression for Foundation Models": enlace pendiente de publicación según la model card
