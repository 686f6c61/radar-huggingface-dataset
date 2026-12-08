# Wojtekb30/LIS1-9B

## Resumen

LIS1 (Linguistic Image Segmenter) es una familia de modelos de segmentación de imágenes por referencia (referring image segmentation) y razonamiento visual desarrollada por Wojtekb30. A diferencia de aproximaciones como LISA, que generan tokens de texto de forma autorregresiva y dependen de un codificador SAM externo, LIS1 realiza el razonamiento y la decodificación de máscaras a nivel de píxel en una sola pasada hacia delante, sin generación autorregresiva de tokens y sin codificador SAM adicional. La familia está construida sobre Qwen3.5 en cinco tamaños: 0.8B, 2B, 4B, 9B y 27B.

El modelo resuelve el problema de segmentar objetos descritos mediante lenguaje natural, incluidas descripciones funcionales o adivinanzas (por ejemplo, "algo que se puede beber"), combinando el Vision Transformer nativo de Qwen3.5 con los estados ocultos del LLM para producir máscaras directamente. La ficha que nos ocupa corresponde a la variante de 9B, publicada en noviembre de 2026 bajo licencia Apache 2.0.

Es relevante porque demuestra que un modelo de razonamiento visual puede operar en modo no autorregresivo, reduciendo la latencia frente a pipelines que encadenan un LLM generativo con un segmentador externo. Los resultados zero-shot en ReasonSeg sitúan a la variante de 27B a la altura de LISA-13B ajustado, lo que sugiere que el enfoque escala razonablemente bien con el tamaño del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5 (Vision Transformer nativo + LLM) con cabeza de máscaras; decodificación no autorregresiva en una sola pasada |
| Parametros totales | 9B (modelo base Qwen3.5); la cabeza de máscaras y el adaptador LoRA añaden un coste adicional no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit (bitsandbytes); bfloat16 completo |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y .pt (checkpoints); adaptador LoRA PEFT separado |

## Arquitectura y entrenamiento

LIS1 se apoya en el modelo Qwen3.5, que aporta un Vision Transformer nativo y un LLM con atención lineal (el autor menciona kernels `flash-linear-attention` y `causal-conv1d` para acelerar la atención lineal en CUDA). Sobre esta base se añade una cabeza de decodificación de máscaras que consume los estados ocultos del LLM y produce máscaras a nivel de píxel en una única pasada, sin generar tokens de texto. El pipeline de inferencia incluye utilidades propias (`LIS1ModelCode.py`, `lis1_infer.py`) y admite caché de visión (`cache_vision`) y aislamiento de consultas (`isolate_queries`) para procesar varias peticiones sobre la misma imagen.

El entrenamiento se realizó exclusivamente sobre el dataset RefCOCO de lichengunc, que agrupa RefCOCO, RefCOCO+, RefCOCOg y un 35% de aumentación sintética con adivinanzas funcionales. Se publican dos variantes por tamaño: `noLora` (etapa 1, cabeza de máscaras entrenada con el modelo Qwen3.5 completamente congelado) y `forLora` (etapa 2, cabeza de máscaras más un adaptador PEFT LoRA con r=8 y alpha=16 aplicado solo a las cuatro capas superiores del LLM). La evaluación se hizo zero-shot sobre ReasonSeg (val y test), sin ver imágenes de entrenamiento de ese benchmark.

## Capacidades

- Segmentación de imágenes por referencia a partir de descripciones directas de objetos ("toast", "red sauce").
- Razonamiento visual con descripciones funcionales o adivinanzas ("something you can drink"), gracias a la aumentación sintética del entrenamiento.
- Producción de máscaras a nivel de píxel y cajas delimitadoras con puntuación de confianza por consulta.
- Procesamiento de múltiples consultas simultáneas sobre una misma imagen, con aislamiento opcional de cada consulta.
- Inferencia en una sola pasada sin generación autorregresiva de tokens, lo que reduce la latencia frente a pipelines LLM + SAM.
- Soporte de cuantización 4-bit y 8-bit para reducir requisitos de memoria.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Anotación semiautomática de datasets de segmentación: dado un conjunto de imágenes y descripciones en lenguaje natural, el modelo genera máscaras y cajas que pueden revisarse y corregirse manualmente, acelerando la creación de datos etiquetados.
- Robótica de manipulación guiada por lenguaje: un operador indica "coge la taza roja" o "algo que se pueda beber" y el modelo devuelve la máscara del objeto para que el sistema de agarre planifique la presa.
- Edición de imágenes asistida: integrado en una herramienta de retoque, permite seleccionar regiones mediante descripciones funcionales sin dibujar manualmente, aprovechando la decodificación en una sola pasada para mantener la interactividad.
- Análisis de escenas en vídeo o imágenes de vigilancia: segmentación de objetos descritos por su función ("el vehículo que transporta personas") en lugar de por su apariencia, útil cuando las clases no están predefinidas.
- Asistencia a personas con discapacidad visual: descripción y localización de objetos relevantes en una escena a partir de preguntas en lenguaje natural, con la ventaja de una latencia baja al evitar generación autorregresiva.
- Moderación de contenido visual: localización de elementos descritos de forma indirecta en imágenes subidas por usuarios, usando las puntuaciones de confianza para priorizar la revisión humana.
- Investigación en razonamiento visual: banco de pruebas para estudiar la segmentación no autorregresiva frente a enfoques generativos como LISA, con checkpoints comparables en cinco tamaños.

## Benchmarks y rendimiento

Resultados zero-shot en ReasonSeg (gIoU y cIoU) según la model card. Los valores de LISA y de los métodos previos provienen de la tabla publicada por el equipo de LISA.

| Metodo | Val gIoU | Val cIoU | Test short gIoU | Test short cIoU | Test long gIoU | Test long cIoU | Test overall gIoU | Test overall cIoU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LISA-7B | 44.4 | 46.0 | 37.6 | 34.4 | 36.6 | 34.7 | 36.8 | 34.1 |
| LISA-7B (ft) | 52.9 | 54.0 | 40.6 | 40.6 | 49.4 | 51.0 | 47.3 | 48.4 |
| LISA-13B | 48.9 | 46.9 | 39.9 | 43.3 | 46.4 | 46.5 | 44.8 | 45.8 |
| LISA-13B (ft) | 56.2 | 62.9 | 44.3 | 42.0 | 54.0 | 54.3 | 51.7 | 51.1 |
| LIS1-4B noLora | 42.3 | 38.3 | 39.9 | 29.9 | 43.5 | 40.5 | 42.8 | 38.7 |
| LIS1-9B noLora | 45.2 | 38.3 | 43.1 | 35.7 | 42.7 | 37.3 | 42.8 | 37.0 |
| LIS1-9B forLora | 45.1 | 40.0 | 40.8 | 33.3 | 44.7 | 40.9 | 43.9 | 39.6 |
| LIS1-27B noLora | 54.1 | 54.3 | 46.9 | 44.0 | 49.9 | 49.8 | 49.3 | 49.0 |
| LIS1-27B forLora | 54.0 | 54.8 | 47.1 | 44.6 | 50.7 | 51.4 | 50.0 | 50.4 |

La variante de 9B queda por debajo de LISA-13B ajustado en la mayoría de métricas y por encima de LISA-7B sin ajuste en el test global. El autor indica además que los modelos de 2B en adelante superaron a Ultralytics MobileSAM y YOLOE Open Vocabulary en una evaluación interna no publicada en detalle.

## Requisitos de hardware

- VRAM estimada para el modelo base de 9B: aproximadamente 18 GB en bfloat16, unos 9-10 GB en 8-bit y unos 5-6 GB en 4-bit, sin contar la cabeza de máscaras ni las activaciones de visión.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 completo; RTX 4090 (24 GB) para bfloat16 con margen justo o 8-bit; RTX 3090, RTX 4080 y GPUs de 12-16 GB para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en 4-bit desde 8 GB de VRAM; en 8-bit desde 12 GB aproximadamente.
- Opciones de despliegue: el autor proporciona código propio (`lis1_infer.py`) sobre Transformers, PEFT y bitsandbytes; no se documenta soporte para vLLM, TGI, llama.cpp u Ollama.
- Aceleración opcional en CUDA con `causal-conv1d` y `flash-linear-attention` para los kernels de atención lineal de Qwen3.5.
- Latencia y throughput: no disponibles; el autor destaca la ventaja de la pasada única frente a la generación autorregresiva, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ReasonSeg test overall cIoU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIS1-9B | 9B | no disponible | 39.6 (forLora) | Apache 2.0 | Hugging Face |
| LISA-7B | 7B | no disponible | 34.1 (48.4 con fine-tuning) | no disponible en la información | Hugging Face / GitHub |
| LISA-13B | 13B | no disponible | 45.8 (51.1 con fine-tuning) | no disponible en la información | Hugging Face / GitHub |
| LIS1-27B | 27B | no disponible | 50.4 (forLora) | Apache 2.0 | Hugging Face |

LIS1 se diferencia de LISA en que no requiere un codificador SAM externo ni generación autorregresiva, lo que reduce la complejidad del pipeline y potencialmente la latencia, a costa de necesitar el modelo base Qwen3.5 completo.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; las consultas en otros idiomas pueden degradar el rendimiento.
- Entrenado exclusivamente sobre RefCOCO y sus variantes con aumentación sintética, por lo que puede generalizar mal a dominios visuales muy distintos (imágenes médicas, satelitales, etc.).
- El razonamiento se limita a descripciones funcionales simples; no se documentan capacidades de razonamiento complejo multi-paso.
- Riesgo de alucinación de máscaras: ante consultas ambiguas o sin objeto correspondiente, el umbral (`threshold`) y el aislamiento de consultas son los únicos mecanismos de control documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 debe verificarse por separado.
- El repositorio es pequeño (0.1 GB) y las descargas son muy bajas (52), por lo que el soporte de la comunidad y la validación independiente son escasos.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de ReasonSeg.
- Requiere código propio del autor para la inferencia; no hay integración con frameworks de despliegue estándar.
- La fecha de creación indicada (noviembre de 2026) y la referencia a Qwen3.5 deben tratarse con cautela hasta confirmar la disponibilidad pública de esos artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wojtekb30/LIS1-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/Wojtekb30/ref_coco_lichengunc
- Split de validación de ReasonSeg: https://huggingface.co/datasets/Ricky06662/ReasonSeg_val
- Split de test de ReasonSeg: https://huggingface.co/datasets/Ricky06662/ReasonSeg_test
- Repositorio y tabla de resultados de LISA: https://github.com/JIA-Lab-research/LISA/blob/main/imgs/table1.jpg
