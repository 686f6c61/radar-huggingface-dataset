# RISys-Lab/sparrow-finetune-davis17

## Resumen

SPARROW (Spatial Precision And Temporal Referential Consistency in Pixel-Grounded Video MLLMs) es un modelo multimodal de vision y lenguaje para vídeo desarrollado por RISys-Lab, presentado en CVPR 2026. Resuelve tareas de video grounding a nivel de píxel, en particular la segmentación de objetos referidos en vídeo (referring video object segmentation, Ref-VOS), donde se da una expresión en lenguaje natural y el modelo debe producir la máscara del objeto referido en cada fotograma. Esta ficha corresponde al checkpoint ajustado específicamente sobre el conjunto de datos Ref-DAVIS17.

El modelo se construye sobre VideoGLaMM: un LLM Phi-3 (Phi3-mini-4k en la configuración VideoGPT+) como decodificador de lenguaje, un codificador de vídeo InternVideo2 y SAM2-L como módulo de máscaras. El repositorio ocupa unos 10,3 GB e incluye los pesos completos del checkpoint, por lo que requiere descargar además varios checkpoints auxiliares (VideoGLaMM, InternVideo2, SAM2-L, VideoGPT-plus Phi3-mini-4k y RISys-Lab/sparrow-det-pretrain) para ejecutar la evaluación.

Su relevancia radica en que aborda la consistencia temporal y la precisión espacial en grounding de vídeo, un problema donde los MLLM de vídeo convencionales suelen fallar al mantener la identidad del objeto referido a lo largo del tiempo. Está publicado bajo licencia Apache 2.0 con 55 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal vídeo-lenguaje: LLM Phi-3 (Phi3-mini-4k) + codificador de vídeo InternVideo2 + módulo de máscaras SAM2-L |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (requiere custom_code); tamaño del repo 10,3 GB |

## Arquitectura y entrenamiento

SPARROW emplea una arquitectura de MLLM de vídeo con tres componentes: un codificador visual de vídeo InternVideo2, un backbone de lenguaje Phi-3 en su variante Phi3-mini-4k (configuración VideoGPT-plus) y un decodificador de máscaras SAM2-L. Sobre esta base, SPARROW incorpora un proponedor de cajas (box proposer) preentrenado para detección, disponible como checkpoint separado (RISys-Lab/sparrow-det-pretrain) y referenciado como `checkpoints_hf/ddetr_sam2`. El modelo produce máscaras a nivel de píxel guiadas por referencias textuales.

Este checkpoint concreto ha sido ajustado (fine-tuned) sobre Ref-DAVIS17. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacada por el artículo es la mejora de la precisión espacial y la consistencia referencial temporal en MLLM de vídeo con grounding a nivel de píxel. El modelo depende de `custom_code`, por lo que la inferencia requiere el repositorio de código del proyecto.

## Capacidades

- Segmentación de objetos referidos en vídeo (Ref-VOS) a nivel de píxel a partir de descripciones en lenguaje natural.
- Video grounding y pixel grounding sobre secuencias de vídeo.
- Generación de máscaras por fotograma mediante SAM2-L, con propuesta de cajas mediante el box proposer de detección.
- Mantenimiento de consistencia referencial temporal del objeto referido a lo largo del vídeo (objetivo central del artículo).
- Comprensión multimodal vídeo-lenguaje heredada del backbone VideoGLaMM (Phi-3 + InternVideo2).
- Soporte de tool calling, agentes, thinking mode, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Edición y postproducción de vídeo: el modelo permite aislar y seguir objetos referidos mediante texto ("el ciclista de la izquierda") fotograma a fotograma, generando máscaras utilizables en herramientas de rotoscopia y composición.
- Análisis de vídeo de vigilancia o tráfico: localizar y segmentar vehículos o peatones descritos por atributos en secuencias largas, aprovechando la consistencia temporal del modelo.
- Anotación automática de datasets de vídeo: generar máscaras de referencia para entrenar otros modelos de segmentación, reduciendo el coste de etiquetado manual a nivel de píxel.
- Robótica y análisis de escenas: seguimiento de objetos específicos descritos por el usuario en flujos de vídeo para tareas de manipulación o monitorización.
- Investigación en visión por computador: referencia reproducible para evaluar Ref-VOS sobre Ref-DAVIS17 val con los scripts `eval/eval_referdavis_infer.py` y `eval/eval_referdavis_metrics.py`.
- Sistemas de búsqueda y recuperación de vídeo: combinar descripciones textuales con máscaras de objeto para indexar y recuperar segmentos de vídeo por referencia de entidad concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la sección de evaluación del repositorio de GitHub del proyecto para consultar los resultados del artículo; no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Tamaño del checkpoint: aproximadamente 10,3 GB, lo que orienta a una VRAM de inferencia en el rango de 12-16 GB en precisión completa (estimación orientativa; no confirmada por el autor).
- Requiere, además del checkpoint principal, cargar VideoGLaMM, InternVideo2, SAM2-L, VideoGPT-plus Phi3-mini-4k y el checkpoint de detección, lo que incrementa la memoria total necesaria.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño y la naturaleza multimodal vídeo+SAM2, se espera que requiera GPUs de gama alta (por ejemplo A100/H100 o RTX 4090) para evaluación cómoda, aunque el autor no lo especifica.
- Encaje en GPU de consumo: no confirmado; el diseño con múltiples checkpoints y SAM2-L sugiere que no es trivial en GPUs de gama baja.
- Opciones de despliegue: los scripts de evaluación del repositorio (PyTorch con `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPARROW (sparrow-finetune-davis17) | Ref-VOS / pixel grounding en vídeo | Phi-3 + InternVideo2 + SAM2-L | Apache 2.0 | Hugging Face (RISys-Lab) |
| RISys-Lab/sparrow-finetune | Fine-tune general de SPARROW | Phi-3 + InternVideo2 + SAM2-L | Apache 2.0 | Hugging Face (RISys-Lab) |
| RISys-Lab/sparrow-det-pretrain | Box proposer preentrenado para detección | no disponible | no disponible | Hugging Face (RISys-Lab) |
| VideoGLaMM | MLLM de vídeo con grounding | Phi-3 + InternVideo2 + SAM2 | no disponible | Checkpoint de los autores de VideoGLaMM |

Los tres modelos de RISys-Lab son componentes del mismo sistema SPARROW y no alternativas independientes. No se dispone de datos comparativos de rendimiento entre ellos ni con otros modelos de Ref-VOS en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los MLLM; no se cuantifica en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no están indicados; el checkpoint está ajustado específicamente a Ref-DAVIS17, por lo que su generalización a otros dominios o datasets no está garantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de checkpoints de terceros (VideoGLaMM, InternVideo2, SAM2-L, Phi-3, VideoGPT-plus) cuyas licencias deben verificarse por separado antes de su uso en producción.
- Dependencia de `custom_code`: la inferencia no es directa con librerías estándar; requiere clonar el repositorio del proyecto y descargar varios checkpoints auxiliares con rutas específicas (`checkpoints_hf/ddetr_sam2`).
- El checkpoint está orientado a evaluación sobre Ref-DAVIS17 val; no se documenta su comportamiento en otros conjuntos ni en producción general.
- No se documentan requisitos de hardware, cuantizaciones soportadas ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-finetune-davis17
- Repositorio de código: https://github.com/RISys-Lab/SPARROW
- Página del proyecto: https://risys-lab.github.io/SPARROW/
- Artículo (arXiv): https://arxiv.org/abs/2603.12382
- Modelo relacionado (fine-tune general): https://huggingface.co/RISys-Lab/sparrow-finetune
- Modelo relacionado (box proposer): https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Imagen del proyecto: https://raw.githubusercontent.com/RISys-Lab/SPARROW/main/assets/sparrow.png
- Sección de evaluación del repositorio: https://github.com/RISys-Lab/SPARROW#-evaluation
- Guía de inicio rápido del repositorio: https://github.com/RISys-Lab/SPARROW#-getting-started
