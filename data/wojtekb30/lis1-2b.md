# Wojtekb30/LIS1-2B

## Resumen

LIS1-2B es un modelo de segmentación de imágenes por referencia (referring image segmentation) y razonamiento visual desarrollado por Wojtekb30. Forma parte de la familia LIS1 (Linguistic Image Segmenter), que se construye sobre el modelo base Qwen3.5 en cinco variantes de tamaño (0.8B, 2B, 4B, 9B y 27B). El modelo resuelve el problema de segmentar objetos en una imagen a partir de descripciones en lenguaje natural, incluidas descripciones funcionales o adivinanzas ("algo que puedes beber"), sin necesidad de generar tokens de forma autorregresiva.

La innovación principal es que LIS1 realiza tanto el razonamiento sobre la consulta como la decodificación de la máscara a nivel de píxel en un único paso hacia delante (single forward pass), aprovechando el Vision Transformer nativo de Qwen3.5 y los estados ocultos del LLM. A diferencia de modelos como LISA, no requiere un backbone SAM externo ni generación autorregresiva de tokens, lo que reduce la latencia y el coste computacional.

El modelo se entrenó exclusivamente sobre el dataset RefCOCO (RefCOCO, RefCOCO+ y RefCOCOg) con un 35% de aumento sintético de adivinanzas funcionales, y se evaluó en zero-shot sobre el benchmark ReasonSeg. La variante de 2B ofrece un equilibrio entre tamaño y rendimiento, superando según el autor a MobileSAM y YOLOE Open Vocabulary en evaluación interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5 (Vision Transformer + LLM) con cabeza de máscara no autorregresiva |
| Parametros totales | 2B (modelo base Qwen3.5-2B) más cabeza de máscara |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit (bitsandbytes); bfloat16 completo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y .pt (PyTorch) |

## Arquitectura y entrenamiento

LIS1 se construye sobre Qwen3.5, un modelo multimodal que combina un Vision Transformer con un LLM. La arquitectura de LIS1 añade una cabeza de decodificación de máscaras que consume los estados ocultos del LLM y produce máscaras a nivel de píxel en un solo paso, sin generación autorregresiva de tokens y sin un codificador SAM externo. El modelo base Qwen3.5 puede mantenerse congelado (variante noLora) o ajustarse parcialmente mediante un adaptador PEFT LoRA con r=8 y alpha=16 aplicado solo a las 4 capas superiores del LLM (variante forLora).

El entrenamiento se realizó exclusivamente sobre el dataset RefCOCO de lichengunc, que agrupa RefCOCO, RefCOCO+, RefCOCOg y un 35% de aumento sintético de adivinanzas funcionales. No se menciona en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La evaluación se hizo en zero-shot sobre ReasonSeg (split de validación y de test) sin haber visto imágenes de entrenamiento de ese benchmark.

## Capacidades

- Segmentación de imágenes por referencia en lenguaje natural (referring image segmentation).
- Razonamiento visual de sentido común y resolución de adivinanzas funcionales (por ejemplo, "algo que puedes beber").
- Decodificación de máscaras y cajas delimitadoras en un único paso hacia delante, sin generación autorregresiva.
- Procesamiento de múltiples consultas simultáneas sobre una misma imagen.
- Cuantización 4-bit y 8-bit para reducir requisitos de memoria.
- Soporte de caché de visión (cache_vision) para reutilizar características visuales.
- Capacidades multilingües limitadas al inglés.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Anotación automática de datasets de segmentación: el modelo puede generar máscaras a partir de descripciones textuales para acelerar el etiquetado de imágenes en pipelines de datos, aprovechando su entrenamiento sobre RefCOCO.
- Búsqueda visual por descripción funcional: en aplicaciones de comercio electrónico o catálogos, permite localizar productos mediante descripciones indirectas ("algo para untar en el pan") en lugar de nombres exactos.
- Robótica de manipulación guiada por lenguaje: un brazo robótico puede recibir instrucciones como "coge la taza roja" y obtener la máscara del objeto para planificar la aprehensión, gracias a la inferencia en un solo paso que reduce la latencia.
- Asistencia a personas con discapacidad visual: el modelo puede segmentar y describir objetos relevantes en el campo de visión a partir de consultas habladas, con la ventaja de su bajo coste computacional en la variante de 2B.
- Edición de imágenes y vídeo asistida por texto: permite aislar regiones específicas descritas en lenguaje natural para aplicar efectos, borrados o reemplazos en herramientas de edición.
- Moderación de contenido visual: segmentación de elementos concretos (por ejemplo, "arma" o "sangre") en imágenes para sistemas de revisión automática, usando consultas funcionales para mayor robustez.
- Análisis de imágenes médicas o industriales: localización de regiones de interés descritas por el especialista, con la posibilidad de ejecutar en GPU de consumo gracias a la cuantización 4-bit.

## Benchmarks y rendimiento

Resultados en ReasonSeg (gIoU y cIoU) para LIS1-2B y modelos comparables, según la model card:

| Metodo | Val overall gIoU | Val overall cIoU | Test short gIoU | Test short cIoU | Test long gIoU | Test long cIoU | Test overall gIoU | Test overall cIoU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LISA-7B | 44.4 | 46.0 | 37.6 | 34.4 | 36.6 | 34.7 | 36.8 | 34.1 |
| LISA-7B (ft) | 52.9 | 54.0 | 40.6 | 40.6 | 49.4 | 51.0 | 47.3 | 48.4 |
| LISA-13B | 48.9 | 46.9 | 39.9 | 43.3 | 46.4 | 46.5 | 44.8 | 45.8 |
| LIS1-2B noLora | 37.4 | 33.1 | 35.1 | 27.2 | 34.5 | 33.6 | 34.6 | 32.6 |
| LIS1-2B forLora | 37.5 | 33.1 | 35.5 | 27.1 | 34.6 | 34.3 | 34.8 | 33.1 |
| LIS1-27B noLora | 54.1 | 54.3 | 46.9 | 44.0 | 49.9 | 49.8 | 49.3 | 49.0 |
| LIS1-27B forLora | 54.0 | 54.8 | 47.1 | 44.6 | 50.7 | 51.4 | 50.0 | 50.4 |

LIS1-2B queda por debajo de LISA-7B y LISA-13B en todas las métricas de ReasonSeg, aunque supera a métodos como OVSeg, GRES, X-Decoder y SEEM. La variante de 27B sí supera a LISA-7B y se acerca a LISA-13B. El autor afirma que LIS1 2B y superiores obtuvieron mejores resultados que Ultralytics MobileSAM y YOLOE Open Vocabulary en evaluación interna, pero no se proporcionan cifras de esa comparación.

## Requisitos de hardware

- VRAM estimada: en bfloat16, el modelo base de 2B requiere aproximadamente 4-5 GB solo para pesos, más memoria para activaciones y la cabeza de máscara; en 4-bit, alrededor de 1.5-2 GB para pesos.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en bfloat16 con imágenes de alta resolución; RTX 3090, RTX 4080 o RTX 4070 para cuantización 4-bit u 8-bit.
- Cabe en GPU de consumo: sí, especialmente en cuantización 4-bit, en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: script de inferencia propio (lis1_infer.py) con PyTorch, transformers, peft y bitsandbytes; se mencionan kernels acelerados causal-conv1d y flash-linear-attention para CUDA. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el autor destaca la inferencia en un solo paso como ventaja de latencia frente a modelos autorregresivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ReasonSeg test overall gIoU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIS1-2B | 2B | no disponible | 34.8 | apache-2.0 | Hugging Face |
| LISA-7B | 7B | no disponible | 36.8 | no disponible en la información | GitHub / Hugging Face |
| LISA-13B | 13B | no disponible | 44.8 | no disponible en la información | GitHub / Hugging Face |
| LIS1-27B | 27B | no disponible | 50.0 | apache-2.0 | Hugging Face |

LIS1-2B ofrece un rendimiento en ReasonSeg inferior al de LISA-7B y LISA-13B, pero con un tamaño mucho menor y una arquitectura de un solo paso sin SAM externo. La licencia apache-2.0 de LIS1 facilita su uso comercial, mientras que la licencia de LISA no se detalla en la información disponible.

## Limitaciones y advertencias

- Rendimiento en ReasonSeg claramente inferior a LISA-7B y LISA-13B en la variante de 2B; solo la variante de 27B se acerca a los modelos de referencia.
- Entrenado exclusivamente sobre RefCOCO y evaluado en zero-shot en ReasonSeg, lo que puede limitar la generalización a dominios visuales muy distintos.
- Soporte únicamente en inglés; las consultas en otros idiomas no están garantizadas.
- Riesgo de alucinación en la interpretación de consultas ambiguas o adivinanzas complejas, con posible segmentación de objetos incorrectos.
- No se documentan sesgos específicos, pero al entrenarse sobre RefCOCO puede heredar sesgos de ese dataset en cuanto a objetos, escenas y demografía.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener sus propias condiciones que conviene verificar.
- No se menciona soporte para tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de agente general.
- El tamaño del repo es de 0.1 GB, lo que sugiere que los pesos del modelo base Qwen3.5 no se incluyen y deben descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Wojtekb30/LIS1-2B
- Dataset RefCOCO de lichengunc: https://huggingface.co/datasets/Wojtekb30/ref_coco_lichengunc
- ReasonSeg validation split: https://huggingface.co/datasets/Ricky06662/ReasonSeg_val
- ReasonSeg test split: https://huggingface.co/datasets/Ricky06662/ReasonSeg_test
- Repositorio LISA (resultados de referencia): https://github.com/JIA-Lab-research/LISA
- Tabla de resultados de LISA: https://github.com/JIA-Lab-research/LISA/blob/main/imgs/table1.jpg
