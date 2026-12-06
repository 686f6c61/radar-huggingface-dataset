# Wojtekb30/LIS1-27B

## Resumen

LIS1 (Linguistic Image Segmenter) es una familia de modelos de segmentación de imágenes por referencia (referring image segmentation) y razonamiento visual, desarrollada por el autor de Hugging Face Wojtekb30. Se construye sobre la arquitectura Qwen3.5 en cinco tamanos (0,8B, 2B, 4B, 9B y 27B) y resuelve una tarea concreta: generar mascaras de pixeles a partir de consultas en lenguaje natural, incluyendo consultas funcionales o tipo adivinanza (por ejemplo, "algo que puedas beber").

Su principal innovacion es que realiza el razonamiento y la decodificacion de la mascara en una sola pasada hacia delante, sin generacion autorregresiva de tokens y sin un codificador SAM externo. Aprovecha el Vision Transformer nativo y los estados ocultos del LLM de Qwen3.5 para producir directamente cajas y mascaras. Esto lo diferencia de propuestas como LISA, que dependen de un backbone SAM pesado y de decodificacion autoregresiva.

El modelo se entreno exclusivamente sobre el dataset RefCOCO (RefCOCO, RefCOCO+ y RefCOCOg) con un 35 % de aumento sintetico de adivinanzas funcionales, y se evalua de forma zero-shot en el benchmark ReasonSeg. La variante de 27B es la de mayor capacidad de la familia y la que se documenta en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal con Vision Transformer nativo y atencion lineal) + cabeza de mascaras LIS1 no autorregresiva |
| Parametros totales | 27B (variante LIS1-27B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit (bitsandbytes); bfloat16 completa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y .pt (checkpoints de la cabeza de mascaras); pesos base de Qwen3.5 en su formato original |

## Arquitectura y entrenamiento

LIS1 se apoya en Qwen3.5, un transformer multimodal que incorpora un Vision Transformer nativo y mecanismos de atencion lineal (con kernels opcionales `causal-conv1d` y `flash-linear-attention` para CUDA). Sobre ese backbone se anade una cabeza de decodificacion de mascaras que consume los estados ocultos del LLM y las caracteristicas visuales para producir cajas y mascaras en una sola pasada, sin generar tokens de texto de forma autorregresiva y sin un codificador SAM separado.

El entrenamiento se realizo exclusivamente sobre el dataset `Wojtekb30/ref_coco_lichengunc`, que agrupa RefCOCO, RefCOCO+ y RefCOCOg con un 35 % de aumento sintetico de adivinanzas funcionales. Se publican dos variantes por tamano: `noLora` (etapa 1, cabeza de mascaras entrenada con el modelo Qwen3.5 base completamente congelado) y `forLora` (etapa 2, cabeza de mascaras mas un adaptador PEFT LoRA con `r=8` y `alpha=16` aplicado solo a las 4 capas superiores del LLM). La evaluacion en ReasonSeg es zero-shot, sin haber visto imagenes de entrenamiento de ese benchmark.

## Capacidades

- Segmentacion de imagenes por referencia a partir de consultas en lenguaje natural (nombres directos de objetos).
- Razonamiento visual de sentido comun y resolucion de adivinanzas funcionales (por ejemplo, "algo que puedas beber").
- Generacion de mascaras a nivel de pixel y cajas delimitadoras con puntuacion de confianza por consulta.
- Procesamiento de multiples consultas simultaneas sobre una misma imagen, con aislamiento por consulta (`isolate_queries`).
- Inferencia en una sola pasada sin generacion autorregresiva de tokens.
- Cache de caracteristicas visuales (`cache_vision`) para reutilizar la codificacion de la imagen entre consultas.
- Soporte de cuantizacion 4-bit y 8-bit para reducir requisitos de memoria.
- Capacidades multilingues: solo ingles.
- No se documentan tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Anotacion semiautomatica de datasets de segmentacion: el modelo genera mascaras y cajas a partir de descripciones en lenguaje natural, lo que acelera el etiquetado de imagenes en pipelines de vision por computador.
- Edicion de imagenes asistida por lenguaje: dado un prompt como "el plato de tostadas", el modelo devuelve la mascara exacta que un editor puede usar para recortar, recolorear o aplicar filtros solo a esa region.
- Robótica y manipulacion: localizar objetos descritos funcionalmente ("algo con lo que puedas cortar") para que un brazo robotico identifique el utensilio correcto sin etiquetas explicitas.
- Accesibilidad visual: describir y resaltar objetos relevantes en una escena para personas con discapacidad visual, usando consultas funcionales en lugar de nombres exactos.
- Analisis de imagenes medicas o industriales: segmentar regiones descritas por caracteristicas funcionales o de apariencia, con la ventaja de la inferencia en una sola pasada para procesamiento por lotes.
- Busqueda visual y recuperacion: indexar objetos de una imagen mediante consultas en lenguaje natural y devolver sus mascaras para tareas de recuperacion o comparacion.
- Automatizacion de control de calidad: inspeccionar lineas de produccion detectando y segmentando elementos descritos por el operario en lenguaje natural.

## Benchmarks y rendimiento

Resultados en ReasonSeg (zero-shot), con gIoU y cIoU. La tabla recoge la comparativa publicada en la model card; los resultados de LISA y metodos previos provienen de la evaluacion del equipo de LISA.

| Metodo | Val overall gIoU | Val overall cIoU | Test short gIoU | Test short cIoU | Test long gIoU | Test long cIoU | Test overall gIoU | Test overall cIoU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OVSeg | 28,5 | 18,6 | 18,0 | 15,5 | 28,7 | 22,5 | 26,1 | 20,8 |
| GRES | 22,4 | 19,9 | 17,6 | 15,0 | 22,6 | 23,8 | 21,3 | 22,0 |
| X-Decoder | 22,6 | 17,9 | 20,4 | 11,6 | 22,2 | 17,5 | 21,7 | 16,3 |
| SEEM | 25,5 | 21,2 | 20,1 | 11,5 | 25,6 | 20,8 | 24,3 | 18,7 |
| LISA-7B | 44,4 | 46,0 | 37,6 | 34,4 | 36,6 | 34,7 | 36,8 | 34,1 |
| LISA-7B (ft) | 52,9 | 54,0 | 40,6 | 40,6 | 49,4 | 51,0 | 47,3 | 48,4 |
| LISA-13B | 48,9 | 46,9 | 39,9 | 43,3 | 46,4 | 46,5 | 44,8 | 45,8 |
| LISA-13B (ft) | 56,2 | 62,9 | 44,3 | 42,0 | 54,0 | 54,3 | 51,7 | 51,1 |
| LISA-Llama2-13B (ft) | 60,0 | 67,8 | 43,9 | 45,8 | 54,0 | 53,8 | 51,5 | 51,3 |
| LIS1-0.8B noLora | 31,7 | 32,5 | 28,6 | 23,7 | 27,3 | 30,6 | 27,5 | 29,6 |
| LIS1-0.8B forLora | 32,4 | 31,7 | 30,4 | 23,9 | 29,1 | 29,6 | 29,4 | 28,6 |
| LIS1-2B noLora | 37,4 | 33,1 | 35,1 | 27,2 | 34,5 | 33,6 | 34,6 | 32,6 |
| LIS1-2B forLora | 37,5 | 33,1 | 35,5 | 27,1 | 34,6 | 34,3 | 34,8 | 33,1 |
| LIS1-4B noLora | 42,3 | 38,3 | 39,9 | 29,9 | 43,5 | 40,5 | 42,8 | 38,7 |
| LIS1-4B forLora | 43,5 | 39,6 | 40,1 | 29,7 | 42,9 | 39,2 | 42,4 | 37,7 |
| LIS1-9B noLora | 45,2 | 38,3 | 43,1 | 35,7 | 42,7 | 37,3 | 42,8 | 37,0 |
| LIS1-9B forLora | 45,1 | 40,0 | 40,8 | 33,3 | 44,7 | 40,9 | 43,9 | 39,6 |
| LIS1-27B noLora | 54,1 | 54,3 | 46,9 | 44,0 | 49,9 | 49,8 | 49,3 | 49,0 |
| LIS1-27B forLora | 54,0 | 54,8 | 47,1 | 44,6 | 50,7 | 51,4 | 50,0 | 50,4 |

Segun la model card, las variantes LIS1 de 2B en adelante superaron a Ultralytics MobileSAM y YOLOE Open Vocabulary en evaluacion interna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 27B en bfloat16 se requieren aproximadamente 54 GB solo para pesos, y en 4-bit en torno a 14-16 GB, sin contar activaciones ni cache visual.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o similares para la variante completa en bfloat16; en 4-bit puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen ajustado.
- Cabe en GPU consumer: si, en cuantizacion 4-bit y con `max_pixels` reducido; las variantes 0,8B, 2B y 4B son mas holgadas en consumer.
- Opciones de despliegue: el repositorio proporciona `LIS1ModelCode.py`, `lis1_infer.py` y `example.py` basados en `transformers`, `peft`, `safetensors`, `bitsandbytes` y `accelerate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Kernels opcionales: `causal-conv1d` y `flash-linear-attention` para acelerar la atencion lineal en CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ReasonSeg (test overall cIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIS1-27B forLora | 27B | no disponible | 50,4 | apache-2.0 | Hugging Face |
| LISA-13B (ft) | 13B | no disponible | 51,1 | no disponible | GitHub / pesos |
| LISA-Llama2-13B (ft) | 13B | no disponible | 51,3 | no disponible | GitHub / pesos |
| LISA-7B (ft) | 7B | no disponible | 48,4 | no disponible | GitHub / pesos |

LIS1-27B se situa en el rango de LISA-13B y LISA-Llama2-13B en ReasonSeg, con la ventaja de una sola pasada sin SAM externo y una licencia apache-2.0 explicita.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre RefCOCO, RefCOCO+ y RefCOCOg con aumento sintetico; puede generalizar peor a dominios visuales muy distintos (medico, satelital, industrial).
- Solo soporta ingles; las consultas en otros idiomas no estan garantizadas.
- Riesgo de alucinacion de mascaras en consultas ambiguas o cuando el objeto no esta presente en la imagen.
- La puntuacion de confianza por consulta debe calibrarse; el umbral por defecto en el ejemplo es 0,7.
- El rendimiento zero-shot en ReasonSeg es inferior al de LISA con fine-tuning en varios splits, aunque la familia escala con el tamano.
- La licencia apache-2.0 se aplica al repositorio LIS1; el uso comercial esta permitido, pero conviene verificar la licencia de los pesos base de Qwen3.5 que se cargan por separado.
- No se documentan sesgos especificos ni evaluaciones de robustez; el dataset RefCOCO tiene sesgos conocidos de composicion y anotacion.
- El repositorio ocupa solo 0,1 GB, por lo que no incluye los pesos base de Qwen3.5; es necesario descargarlos aparte.
- No hay soporte documentado para vLLM, llama.cpp u Ollama, lo que limita el despliegue en produccion a pipelines basados en `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/Wojtekb30/LIS1-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Wojtekb30/ref_coco_lichengunc
- ReasonSeg validation split: https://huggingface.co/datasets/Ricky06662/ReasonSeg_val
- ReasonSeg test split: https://huggingface.co/datasets/Ricky06662/ReasonSeg_test
- Repositorio LISA (resultados comparativos): https://github.com/JIA-Lab-research/LISA
- Tabla de resultados de LISA: https://github.com/JIA-Lab-research/LISA/blob/main/imgs/table1.jpg
