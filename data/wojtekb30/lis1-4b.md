# Wojtekb30/LIS1-4B

## Resumen

LIS1 (Linguistic Image Segmenter) es una familia de modelos de segmentación de imágenes por referencia (referring image segmentation) y razonamiento visual desarrollada por Wojtekb30. A diferencia de aproximaciones como LISA, que generan tokens de texto de forma autorregresiva y dependen de un backbone SAM independiente y pesado, LIS1 realiza tanto el razonamiento (incluidas adivinanzas funcionales del tipo "algo que se puede beber") como la decodificación de máscaras a nivel de píxel en una única pasada forward, sin generación autorregresiva de tokens y sin encoder SAM externo. El modelo se apoya en la arquitectura Qwen3.5, aprovechando su Vision Transformer nativo y los estados ocultos del LLM.

La familia cubre cinco tamaños (0.8B, 2B, 4B, 9B y 27B). La variante documentada aquí es LIS1-4B, que combina el modelo base Qwen3.5-4B con una cabeza de máscaras entrenada y, opcionalmente, un adaptador LoRA. Se distribuye en dos checkpoints: `noLora` (etapa 1, con la cabeza de máscaras entrenada y el Qwen3.5 congelado) y `forLora` (etapa 2, con la cabeza más un adaptador PEFT LoRA de rango 8 y alpha 16 aplicado solo a las cuatro capas superiores del LLM).

Su relevancia radica en la eficiencia: al eliminar la generación autoregresiva y el encoder SAM, reduce el coste computacional por consulta y permite procesar varias consultas simultáneas sobre una misma imagen con caché de visión compartida. Está entrenado exclusivamente sobre RefCOCO, RefCOCO+ y RefCOCOg (con un 35% de aumentación sintética de adivinanzas funcionales) y evaluado zero-shot sobre ReasonSeg, donde la variante de 27B se acerca a LISA-Llama2-13B en algunas métricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5 (ViT nativo + LLM) con cabeza de máscaras no autorregresiva |
| Parámetros totales | 4B (variante LIS1-4B); familia: 0.8B, 2B, 4B, 9B, 27B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit y 8-bit (bitsandbytes); bfloat16 completo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y .pt (PyTorch); adaptador LoRA PEFT |

## Arquitectura y entrenamiento

LIS1 emplea un esquema de dos etapas sobre Qwen3.5. En la primera etapa (`noLora`) se entrena únicamente la cabeza de máscaras mientras el modelo base Qwen3.5 permanece completamente congelado. En la segunda (`forLora`) se añade un adaptador PEFT LoRA con rango 8 y alpha 16 aplicado solo a las cuatro capas superiores del LLM, junto con la cabeza de máscaras. La inferencia reutiliza el Vision Transformer nativo y los estados ocultos del LLM para producir directamente máscaras y cajas, sin generar tokens de texto de forma autorregresiva y sin depender de un encoder SAM externo.

El entrenamiento se realizó exclusivamente sobre el dataset RefCOCO de lichengunc, que agrupa RefCOCO, RefCOCO+ y RefCOCOg e incluye un 35% de aumentación sintética de adivinanzas funcionales (descripciones del tipo "algo que se puede beber" en lugar del nombre directo del objeto). La evaluación se hizo zero-shot sobre ReasonSeg, sin haber visto imágenes de entrenamiento de ese benchmark. El modelo soporta caché de visión (`cache_vision`) para reutilizar cómputo visual entre múltiples consultas sobre la misma imagen.

## Capacidades

- Segmentación de imágenes por referencia a partir de lenguaje natural (nombres directos de objetos o descripciones funcionales).
- Razonamiento visual de sentido común y resolución de adivinanzas funcionales en una sola pasada.
- Decodificación de máscaras a nivel de píxel y cajas delimitadoras con puntuación de confianza por consulta.
- Procesamiento de múltiples consultas simultáneas sobre una misma imagen (`isolate_queries`).
- Caché de visión para amortizar el coste del encoder visual entre consultas.
- Inferencia en 4-bit y 8-bit para reducir requisitos de memoria.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo genera máscaras y cajas a partir de descripciones en lenguaje natural, lo que permite preetiquetar imágenes de forma masiva y reducir el trabajo manual de revisión.
- Robótica de manipulación guiada por lenguaje: dado un objeto descrito funcionalmente ("algo que se puede beber"), el modelo localiza y segmenta el objeto sobre la imagen de la cámara para que el brazo robótico lo agarre.
- Edición de imágenes asistida: el usuario describe la región a modificar y LIS1 devuelve la máscara precisa que se pasa a un pipeline de inpainting o reemplazo de fondo.
- Análisis de escenas en vídeo o imágenes de vigilancia: segmentación de objetos descritos por atributos o función, con procesamiento por lotes de múltiples consultas sobre el mismo fotograma gracias a la caché de visión.
- Asistencia a personas con discapacidad visual: localización y descripción de objetos relevantes en una escena a partir de una consulta hablada, devolviendo la región segmentada para su posterior síntesis.
- Investigación en razonamiento visual: banco de pruebas para estudiar segmentación sin generación autorregresiva, comparando el enfoque de una sola pasada frente a LISA y variantes.
- Automatización de control de calidad industrial: segmentación de piezas o defectos descritos funcionalmente en imágenes de línea de producción.

## Benchmarks y rendimiento

Resultados en ReasonSeg (gIoU / cIoU). Los modelos LIS1 se entrenaron solo con RefCOCO y se evaluaron zero-shot en ReasonSeg.

| Método | Val gIoU | Val cIoU | Test short gIoU | Test short cIoU | Test long gIoU | Test long cIoU | Test overall gIoU | Test overall cIoU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LISA-7B | 44.4 | 46.0 | 37.6 | 34.4 | 36.6 | 34.7 | 36.8 | 34.1 |
| LISA-7B (ft) | 52.9 | 54.0 | 40.6 | 40.6 | 49.4 | 51.0 | 47.3 | 48.4 |
| LISA-13B (ft) | 56.2 | 62.9 | 44.3 | 42.0 | 54.0 | 54.3 | 51.7 | 51.1 |
| LISA-Llama2-13B (ft) | 60.0 | 67.8 | 43.9 | 45.8 | 54.0 | 53.8 | 51.5 | 51.3 |
| LIS1-0.8B noLora | 31.7 | 32.5 | 28.6 | 23.7 | 27.3 | 30.6 | 27.5 | 29.6 |
| LIS1-0.8B forLora | 32.4 | 31.7 | 30.4 | 23.9 | 29.1 | 29.6 | 29.4 | 28.6 |
| LIS1-2B noLora | 37.4 | 33.1 | 35.1 | 27.2 | 34.5 | 33.6 | 34.6 | 32.6 |
| LIS1-2B forLora | 37.5 | 33.1 | 35.5 | 27.1 | 34.6 | 34.3 | 34.8 | 33.1 |
| LIS1-4B noLora | 42.3 | 38.3 | 39.9 | 29.9 | 43.5 | 40.5 | 42.8 | 38.7 |
| LIS1-4B forLora | 43.5 | 39.6 | 40.1 | 29.7 | 42.9 | 39.2 | 42.4 | 37.7 |
| LIS1-9B noLora | 45.2 | 38.3 | 43.1 | 35.7 | 42.7 | 37.3 | 42.8 | 37.0 |
| LIS1-9B forLora | 45.1 | 40.0 | 40.8 | 33.3 | 44.7 | 40.9 | 43.9 | 39.6 |
| LIS1-27B noLora | 54.1 | 54.3 | 46.9 | 44.0 | 49.9 | 49.8 | 49.3 | 49.0 |
| LIS1-27B forLora | 54.0 | 54.8 | 47.1 | 44.6 | 50.7 | 51.4 | 50.0 | 50.4 |

Según el autor, LIS1-2B y superiores superaron a Ultralytics MobileSAM y YOLOE Open Vocabulary en evaluación interna. Los resultados de LISA y modelos previos provienen de la tabla publicada por el equipo de LISA.

## Requisitos de hardware

- VRAM estimada para LIS1-4B: aproximadamente 2-3 GB en 4-bit, 4-5 GB en 8-bit y 8-9 GB en bfloat16 (estimación orientativa; no publicada por el autor).
- GPU recomendadas: A100 o H100 para la variante 27B; RTX 4090, RTX 3090 o A10G para las variantes 4B y 9B.
- Cabe en GPU de consumo: las variantes 0.8B, 2B y 4B en 4-bit o 8-bit caben en tarjetas de 8-12 GB; la variante 9B en 4-bit requiere 12-16 GB; la 27B no cabe en GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: scripts propios del repositorio (`lis1_infer.py`), transformers, PEFT, bitsandbytes y accelerate. Para acelerar los kernels de atención lineal de Qwen3.5 en CUDA se recomiendan `causal-conv1d` y `flash-linear-attention`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor destaca que la ausencia de generación autorregresiva reduce el coste frente a LISA.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | ReasonSeg val gIoU | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| LIS1-4B | 4B | Una pasada, sin SAM, sin tokens autorregresivos | no disponible | 42.3 (noLora) / 43.5 (forLora) | apache-2.0 | Hugging Face |
| LISA-7B | 7B | Autorregresivo + SAM | no disponible | 44.4 | Apache 2.0 (repo LISA) | Hugging Face / GitHub |
| LISA-13B | 13B | Autorregresivo + SAM | no disponible | 48.9 | Apache 2.0 (repo LISA) | Hugging Face / GitHub |
| SEEM | no disponible | Promptable segmentation multimodal | no disponible | 25.5 | no disponible | Repositorio oficial |

LIS1-4B iguala o supera a LISA-7B en la métrica de test overall gIoU (42.8 frente a 36.8) con casi la mitad de parámetros, aunque queda por debajo en validación. Frente a LISA-13B la brecha se mantiene en validación, pero LIS1-27B se aproxima a LISA-Llama2-13B en test overall (50.0 frente a 51.5).

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se documenta soporte multilingüe.
- Entrenado solo sobre RefCOCO, RefCOCO+ y RefCOCOg con aumentación sintética; puede generalizar peor a dominios visuales muy distintos (médico, satelital, industrial no visto).
- Riesgo de alucinación en la interpretación de adivinanzas funcionales ambiguas: la puntuación de confianza por consulta debe usarse como filtro.
- El umbral de confianza (`threshold`) es un hiperparámetro sensible; valores mal ajustados producen máscaras vacías o falsos positivos.
- El checkpoint `noLora` requiere el modelo base Qwen3.5 correspondiente descargado aparte; el repositorio solo contiene la cabeza de máscaras y, en su caso, el adaptador LoRA (0,1 GB de tamaño de repo).
- No se documenta soporte para vLLM, llama.cpp ni Ollama; el despliegue en producción requiere integrar los scripts propios.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5 subyacente.
- Sin datos publicados de latencia, throughput ni consumo de memoria; las estimaciones de VRAM son orientativas.
- El modelo tiene muy poca tracción (59 descargas, 0 likes) y no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wojtekb30/LIS1-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Wojtekb30/ref_coco_lichengunc
- Split de validación ReasonSeg: https://huggingface.co/datasets/Ricky06662/ReasonSeg_val
- Split de test ReasonSeg: https://huggingface.co/datasets/Ricky06662/ReasonSeg_test
- Repositorio de LISA (referencia de benchmarks): https://github.com/JIA-Lab-research/LISA
- Tabla de resultados de LISA: https://github.com/JIA-Lab-research/LISA/blob/main/imgs/table1.jpg
