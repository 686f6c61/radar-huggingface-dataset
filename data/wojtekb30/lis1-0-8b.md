# Wojtekb30/LIS1-0.8B

## Resumen
LIS1-0.8B es un modelo de segmentación de imágenes por referencia (referring image segmentation) y razonamiento visual desarrollado por Wojtekb30. Forma parte de la familia LIS1 (Linguistic Image Segmenter), construida sobre Qwen3.5 en cinco tamaños (0.8B, 2B, 4B, 9B y 27B). Resuelve el problema de segmentar objetos descritos mediante lenguaje natural, incluidas descripciones funcionales o adivinanzas ("algo que puedes beber"), sin generar tokens de forma autorregresiva.

Su principal innovación es que combina el razonamiento y la decodificación de máscaras a nivel de píxel en un único forward pass, aprovechando el Vision Transformer nativo y los estados ocultos del LLM de Qwen3.5. Esto elimina la necesidad de un backbone SAM externo y de la generación autorregresiva de tokens que emplean modelos como LISA, lo que reduce la latencia y el coste computacional.

El modelo se entrenó exclusivamente sobre el dataset RefCOCO (RefCOCO, RefCOCO+ y RefCOCOg) con un 35 % de aumentación sintética de adivinanzas funcionales, y se evaluó zero-shot sobre ReasonSeg. La variante de 0.8B es la más ligera de la familia y está pensada para despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal sobre Qwen3.5 (ViT nativo + LLM), decodificador de máscaras no autorregresivo en un solo paso |
| Parametros totales | 0.8B (modelo base Qwen3.5-0.8B más cabeza de máscaras) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit (bitsandbytes); bfloat16 completo |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y .pt; adaptador LoRA PEFT separado |

## Arquitectura y entrenamiento
LIS1 se apoya en el modelo base Qwen3.5, que aporta un Vision Transformer nativo y un LLM con atención lineal. Sobre esa base se añade una cabeza de decodificación de máscaras que consume los estados ocultos del LLM y produce máscaras a nivel de píxel en un único forward pass, sin generación autorregresiva de tokens y sin encoder SAM externo. El entrenamiento se realizó exclusivamente sobre el dataset RefCOCO de lichengunc (RefCOCO, RefCOCO+, RefCOCOg), con un 35 % de aumentación sintética de adivinanzas funcionales para dotar al modelo de razonamiento de sentido común.

Cada tamaño se distribuye en dos variantes de checkpoint. La variante noLora (etapa 1) entrena solo la cabeza de máscaras con el modelo Qwen3.5 base completamente congelado. La variante forLora (etapa 2) entrena la cabeza de máscaras más un adaptador LoRA ligero de PEFT (r=8, alpha=16) aplicado únicamente a las 4 capas superiores del LLM. La evaluación se realizó zero-shot sobre ReasonSeg, sin que el modelo viera imágenes de entrenamiento de ese benchmark.

## Capacidades
- Segmentación de imágenes por referencia a partir de descripciones directas de objetos ("toast", "red sauce").
- Razonamiento visual de sentido común y resolución de adivinanzas funcionales ("something you can drink").
- Decodificación de máscaras a nivel de píxel en un solo forward pass, sin generación autorregresiva.
- Procesamiento de múltiples consultas simultáneas sobre una misma imagen con aislamiento por consulta (isolate_queries).
- Salida de cajas delimitadoras y máscaras renderizadas con puntuaciones de confianza por consulta.
- Caché de características visuales (cache_vision) para reutilizar el cómputo del ViT entre consultas.
- Soporte de cuantización 4-bit y 8-bit para reducir requisitos de memoria.
- Capacidades multilingües limitadas al inglés.

## Casos de uso
- Anotación automática de datasets de segmentación: el modelo puede generar máscaras y cajas a partir de descripciones en lenguaje natural, acelerando el etiquetado de imágenes en pipelines de datos.
- Robótica de manipulación guiada por lenguaje: dada una instrucción como "coge algo que puedas beber", el modelo localiza y segmenta el objeto relevante en la escena para el sistema de agarre.
- Asistentes de accesibilidad visual: descripción y localización de objetos en imágenes para usuarios con discapacidad visual, aprovechando el razonamiento funcional sobre descripciones ambiguas.
- Comercio electrónico y moderación de catálogo: segmentación de productos descritos por atributos funcionales o de uso en imágenes de listados.
- Edición de imágenes asistida: selección automática de regiones a partir de instrucciones en lenguaje natural para herramientas de retoque o sustitución de fondos.
- Análisis de escenas en vídeo o imágenes médicas de bajo coste: la variante de 0.8B permite desplegar segmentación por lenguaje en hardware modesto donde un modelo de 7B o 13B no cabría.
- Automatización de control de calidad industrial: localización de piezas o defectos descritos funcionalmente en imágenes de línea de producción.

## Benchmarks y rendimiento

Resultados de ReasonSeg (gIoU y cIoU) publicados por el autor. Comparativa con modelos de referencia:

| Metodo | Val gIoU | Val cIoU | Test short gIoU | Test short cIoU | Test long gIoU | Test long cIoU | Test overall gIoU | Test overall cIoU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OVSeg | 28.5 | 18.6 | 18.0 | 15.5 | 28.7 | 22.5 | 26.1 | 20.8 |
| GRES | 22.4 | 19.9 | 17.6 | 15.0 | 22.6 | 23.8 | 21.3 | 22.0 |
| X-Decoder | 22.6 | 17.9 | 20.4 | 11.6 | 22.2 | 17.5 | 21.7 | 16.3 |
| SEEM | 25.5 | 21.2 | 20.1 | 11.5 | 25.6 | 20.8 | 24.3 | 18.7 |
| LISA-7B | 44.4 | 46.0 | 37.6 | 34.4 | 36.6 | 34.7 | 36.8 | 34.1 |
| LISA-7B (ft) | 52.9 | 54.0 | 40.6 | 40.6 | 49.4 | 51.0 | 47.3 | 48.4 |
| LISA-13B | 48.9 | 46.9 | 39.9 | 43.3 | 46.4 | 46.5 | 44.8 | 45.8 |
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

Los resultados de los modelos de referencia provienen de la evaluación publicada por el equipo de LISA. Según el autor, LIS1 de 2B en adelante superó a Ultralytics MobileSAM y YOLOE Open Vocabulary en evaluación interna. La variante de 0.8B queda por debajo de LISA-7B y LISA-13B en todos los splits, pero compite con OVSeg, GRES, X-Decoder y SEEM con una fracción de los parámetros.

## Requisitos de hardware
- Con cuantización 4-bit, la variante de 0.8B cabe holgadamente en GPUs de consumo con 6-8 GB de VRAM; en bfloat16 completo requiere aproximadamente 2 GB para los pesos más la memoria del ViT y las activaciones.
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090 para despliegue local; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo (RTX 30/40 series, incluso modelos de gama media) en 4-bit u 8-bit.
- Opciones de despliegue: script propio `lis1_infer.py` con PyTorch y Transformers; opcionalmente bitsandbytes y accelerate para cuantización, y causal-conv1d y flash-linear-attention para kernels de atención lineal de Qwen3.5 en CUDA.
- Latencia y throughput: no disponible. El autor destaca el ahorro frente a modelos autorregresivos con SAM externo al eliminar la generación de tokens y el encoder SAM, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Test overall gIoU | Test overall cIoU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| LIS1-0.8B | 0.8B | Un solo paso, sin SAM, sin autoregresión | 27.5-29.4 | 28.6-29.6 | apache-2.0 | Hugging Face |
| LISA-7B | 7B | Autorregresivo + SAM | 36.8-47.3 | 34.1-48.4 | no disponible | Hugging Face / GitHub |
| LISA-13B | 13B | Autorregresivo + SAM | 44.8-51.7 | 45.8-51.1 | no disponible | Hugging Face / GitHub |
| SEEM | no disponible | Segmentación universal promptable | 24.3 | 18.7 | no disponible | Repositorio oficial |

LIS1-0.8B ofrece un coste computacional muy inferior al de LISA-7B y LISA-13B, con una calidad de segmentación inferior en ReasonSeg pero superior a propuestas como SEEM, X-Decoder, GRES y OVSeg. Su ventaja principal es la licencia Apache 2.0 y el despliegue en hardware de consumo.

## Limitaciones y advertencias
- Rendimiento en ReasonSeg claramente por debajo de LISA-7B y LISA-13B; no es adecuado para aplicaciones que exijan la máxima precisión de segmentación.
- Entrenado exclusivamente sobre RefCOCO y evaluado zero-shot en ReasonSeg; puede generalizar peor a dominios visuales muy distintos (imágenes médicas, satelitales, etc.).
- Solo soporta inglés; las consultas en otros idiomas no están garantizadas.
- Riesgo de segmentaciones incorrectas o de baja confianza en descripciones ambiguas o adivinanzas complejas; el umbral de confianza (por defecto 0.7) requiere ajuste por caso de uso.
- El modelo requiere el modelo base Qwen3.5-0.8B por separado, además de los archivos `LIS1ModelCode.py` y `lis1_infer.py`; no es un pipeline autónomo de Transformers.
- La cuantización 4-bit puede degradar la calidad de las máscaras; conviene validar en bfloat16 antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5 subyacente.
- No se han publicado análisis de sesgos ni evaluaciones de robustez fuera de los benchmarks citados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Wojtekb30/LIS1-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Wojtekb30/ref_coco_lichengunc
- Split de validación ReasonSeg: https://huggingface.co/datasets/Ricky06662/ReasonSeg_val
- Split de test ReasonSeg: https://huggingface.co/datasets/Ricky06662/ReasonSeg_test
- Repositorio LISA (resultados de referencia): https://github.com/JIA-Lab-research/LISA
- Tabla de resultados de LISA: https://github.com/JIA-Lab-research/LISA/blob/main/imgs/table1.jpg
