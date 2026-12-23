# RISys-Lab/CyberSec-Text-Classification-ModernBert-Base

## Resumen

CyberSec-Text-Classification-ModernBert-Base es un clasificador binario de textos desarrollado por RISys-Lab (Khalifa University, University of Bonn y University of Milan) que distingue contenido de ciberseguridad frente a contenido general. Se construye mediante fine-tuning de answerdotai/ModernBERT-base, un encoder transformer bidireccional optimizado para eficiencia y contexto largo, y se publica bajo licencia Apache 2.0.

El modelo resuelve un problema de filtrado a gran escala: identificar documentos relevantes de ciberseguridad dentro de corpus web masivos y no estructurados como FineWeb. Segun la model card, se empleo para filtrar aproximadamente 17,2 billones de tokens de subconjuntos de Common Crawl (2013-2024) y construir el corpus CyberFineWeb de 11,7 mil millones de tokens, destinado al preentrenamiento continuo de LLMs especializados en ciberseguridad.

Forma parte del proyecto RedSage, presentado en ICLR 2026, y es relevante ahora porque ofrece una alternativa ligera (149,6 millones de parametros) y de codigo abierto para curar datasets de dominio sin depender de anotaciones generadas por LLM. Su salida es una etiqueta `cybersec` o `non-cybersec`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder bidireccional) con cabeza de clasificacion binaria |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; entrenado con textos de 128 tokens o mas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer bidireccional disenado para eficiencia computacional y rendimiento en contextos largos, al que se anade una cabeza de clasificacion binaria para la tarea ciberseguridad frente a no ciberseguridad. El repositorio ocupa 1,8 GB y los pesos suman 149.606.402 parametros.

El entrenamiento se realizo sobre el dataset RISys-Lab/cybersec-topic-classification-dataset-filtered. Las muestras etiquetadas proceden de Reddit, StackExchange, arXiv y articulos web, y las etiquetas se derivaron de categorias de foro, etiquetas y metadatos de palabras clave, no de anotaciones generadas por LLM. El conjunto original contenia 9,27 millones de muestras de entrenamiento y 459.000 de validacion; tras eliminar textos muy cortos para reducir ambiguedad, quedo en 4,62 millones de entrenamiento y 2.460 de validacion. Se uso el optimizador Adam con tasa de aprendizaje 2e-5, un 10 % de warmup y 2 epocas de entrenamiento. La model card no detalla el numero total de tokens vistos ni si hubo tecnicas adicionales como destilacion o decodificacion especulativa.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: `cybersec` y `non-cybersec`.
- Deteccion de contenido tecnico de ciberseguridad, incluyendo vulnerabilidades, exploits, analisis de seguridad y articulos tecnicos del dominio.
- Procesamiento de textos de 128 tokens o mas; el rendimiento en textos muy cortos es menos fiable segun el autor.
- Integracion directa con la pipeline `text-classification` de Hugging Face Transformers.
- No dispone de generacion de texto, razonamiento conversacional, tool calling, capacidades de agente, vision ni audio.
- No se documentan capacidades multilingues especificas; el idioma no esta declarado en los metadatos.

## Casos de uso

- Curacion de corpus para preentrenamiento de LLMs de ciberseguridad: filtrar grandes volumenes de texto web (como FineWeb o Common Crawl) para retener solo documentos relevantes del dominio, tal como se hizo para construir CyberFineWeb con 11,7 mil millones de tokens.
- Construccion de datasets especializados: etiquetar automaticamente articulos, hilos de foro y papers para crear conjuntos de entrenamiento o evaluacion en seguridad.
- Enrutamiento de consultas en buscadores tecnicos: decidir si una consulta o documento pertenece al ambito de ciberseguridad antes de enviarlo a un indice especializado.
- Moderacion y triaje de contenido en plataformas de seguridad: priorizar reportes o publicaciones tecnicas relevantes frente a ruido general.
- Filtrado de fuentes para sistemas de inteligencia de amenazas: descartar contenido no tecnico en pipelines de ingestion de noticias y boletines.
- Analisis de repositorios de conocimiento: clasificar documentacion interna o tickets para separar material de seguridad del resto.
- Investigacion academica en NLP de dominio: obtener un baseline reproducible y ligero para experimentos de clasificacion tematica en ciberseguridad.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de validacion de 2.460 muestras procedentes de articulos web, segun la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 97,3 % |
| Precision | 92,8 % |
| Recall | 90,2 % |
| F1 Score | 91,4 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 149,6 millones de parametros en precision completa (fp32) serian aproximadamente 0,6 GB solo de pesos, y en fp16 alrededor de 0,3 GB, mas el overhead de activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16; no se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) puede ejecutarlo con batches amplios.
- Opciones de despliegue: pipeline `text-classification` de Transformers; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un encoder pequeno en safetensors es compatible con servidores de inferencia basados en Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base answerdotai/ModernBERT-base comparte arquitectura y tamano (149,6 millones de parametros) pero no esta especializado en clasificacion de ciberseguridad; no se dispone de metricas comparativas publicadas en esta ficha.

## Limitaciones y advertencias

- Sensibilidad al contexto: el modelo se entreno excluyendo textos muy cortos, por lo que las predicciones sobre entradas breves son menos fiables.
- Sesgo temporal: el clasificador refleja tendencias de datos web hasta finales de 2024; amenazas o terminologia emergentes posteriores pueden no estar representadas.
- Riesgo de doble uso: el modelo identifica contenido tecnico de seguridad ofensiva, lo que conlleva riesgo de uso indebido fuera de contextos defensivos o educativos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion (precision 92,8 % y recall 90,2 % en validacion).
- Idiomas soportados no declarados: no hay garantia de rendimiento fuera del idioma o idiomas predominantes en los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- Para produccion conviene validar el umbral de decision y el rendimiento en la distribucion concreta de textos del caso de uso, dado que las metricas publicadas corresponden a un conjunto de validacion especifico de articulos web.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/CyberSec-Text-Classification-ModernBert-Base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/RISys-Lab/cybersec-topic-classification-dataset-filtered
- Organizacion RISys-Lab: https://huggingface.co/RISys-Lab
- Paper (OpenReview): https://openreview.net/forum?id=W4FAenIrQ2
- Project page RedSage: https://risys-lab.github.io/RedSage/
