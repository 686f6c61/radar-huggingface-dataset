# RISys-Lab/CyberSec-Text-Classification-ModernBert-Base

## Resumen

CyberSec-Text-Classification-ModernBert-Base es un clasificador binario de texto desarrollado por RISys-Lab (Khalifa University, University of Bonn y University of Milan) que distingue documentos relevantes para ciberseguridad frente a contenido general. Se construye sobre ModernBERT-base, un encoder transformer bidireccional de 149,6 millones de parametros optimizado para eficiencia y contexto largo, y se publica bajo licencia Apache 2.0.

El modelo resuelve un problema concreto de curacion de datos a gran escala: filtrar corpus web masivos para construir conjuntos de preentrenamiento especializados en ciberseguridad. En concreto, se empleo para procesar aproximadamente 17,2 billones de tokens de subconjuntos de Common Crawl (2013-2024) y derivar CyberFineWeb, un corpus de 11,7 mil millones de tokens. Forma parte de los recursos open source del proyecto RedSage, presentado en ICLR 2026.

Su relevancia actual radica en que ofrece un filtro de dominio reproducible y entrenado con etiquetas derivadas de categorias de foro, tags y metadatos (Reddit, StackExchange, arXiv y articulos web), en lugar de anotaciones generadas por LLM, lo que reduce el sesgo de destilacion y facilita la auditoria del proceso de curacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder bidireccional) con cabeza de clasificacion binaria |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de entrenamiento procede de fuentes en ingles mayoritariamente, pero no se declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer bidireccional disenado para combinar eficiencia computacional con soporte de contexto largo, y le anade una cabeza de clasificacion binaria para la tarea ciberseguridad / no ciberseguridad. El entrenamiento se realizo con el optimizador Adam, tasa de aprendizaje 2e-5, un 10 % de warmup y 2 epocas.

Los datos provienen del dataset RISys-Lab/cybersec-topic-classification-dataset-filtered. Antes del filtrado contaba con 9,27 millones de muestras de entrenamiento y 459.000 de validacion; tras eliminar textos muy cortos para reducir ambiguedad, quedo en 4,62 millones de entrenamiento y 2.460 de validacion. Las etiquetas se obtuvieron de categorias de foro, tags y metadatos de palabras clave en Reddit, StackExchange, arXiv y articulos web, sin anotacion generada por LLM. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un encoder de clasificacion.

## Capacidades

- Clasificacion binaria de texto: determina si un documento es relevante para ciberseguridad.
- Procesamiento de documentos largos gracias a la arquitectura ModernBERT, orientada a contexto extendido.
- Filtrado de corpus a gran escala (se uso sobre 17,2 billones de tokens de Common Crawl).
- Inferencia rapida y economica al tratarse de un encoder de 149,6 M de parametros.
- Integracion sencilla en pipelines de Hugging Face mediante la tarea text-classification.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Curacion de corpus para preentrenamiento de LLM de dominio: filtrar volcados de Common Crawl o FineWeb para retener solo documentos de ciberseguridad antes de entrenar un modelo especializado, tal como se hizo para construir CyberFineWeb.
- Construccion de datasets de investigacion en seguridad: etiquetar automaticamente articulos de arXiv, hilos de StackExchange o posts de Reddit para crear conjuntos anotados reproducibles.
- Enrutamiento de contenido en plataformas tecnicas: decidir si una consulta o publicacion debe dirigirse a un foro o canal de seguridad frente a uno general.
- Moderacion y triaje de reportes: prefiltrar grandes volumenes de tickets o informes para separar los relacionados con incidentes de seguridad de los que no lo son.
- Alimentacion de pipelines RAG especializados: seleccionar que documentos entran en un indice vectorial de ciberseguridad y descartar ruido web.
- Monitorizacion de fuentes abiertas: clasificar articulos y publicaciones nuevas para detectar contenido tecnico de seguridad relevante en flujos de noticias o feeds.
- Investigacion academica sobre sesgos de curacion: comparar filtros basados en metadatos frente a filtros generados por LLM en tareas de seleccion de dominio.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion de 2.460 muestras procedentes de articulos web:

| Metrica | Valor |
|---|---|
| Accuracy | 97,3 % |
| Precision | 92,8 % |
| Recall | 90,2 % |
| F1 Score | 91,4 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB solo para pesos (149,6 M de parametros), mas activaciones segun la longitud de secuencia.
- En FP16/BF16: alrededor de 0,3 GB de pesos; en cuantizacion de 8 bits, unos 0,15 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Despliegue mediante transformers (pipeline de text-classification), Text Embeddings Inference (TEI) o servidores de inferencia compatibles con modelos de clasificacion de Hugging Face.
- Throughput y latencia estimados: no disponibles en la informacion proporcionada; al ser un encoder de 149,6 M de parametros se espera un rendimiento alto por lote en GPU, pero no hay cifras publicadas.
- Tamano del repositorio en el Hub: 1,8 GB, lo que incluye pesos y artefactos adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberSec-Text-Classification-ModernBert-Base | 149,6 M | no disponible | Clasificacion binaria de ciberseguridad | Apache 2.0 | Hugging Face (RISys-Lab) |
| answerdotai/ModernBERT-base (modelo base) | 149,6 M | contexto largo (heredado) | Encoder general, sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| Clasificadores de dominio basados en BERT-base | ~110 M | 512 tokens tipicos | Clasificacion generica | variable | Hugging Face |

No se dispone en la informacion proporcionada de comparativas numericas frente a otros clasificadores de ciberseguridad, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sensibilidad al contexto: el modelo se entreno excluyendo textos muy cortos, por lo que su rendimiento puede degradarse en fragmentos breves o ambiguos.
- Sesgo temporal: identifica contenido de ciberseguridad segun tendencias observadas hasta finales de 2024; amenazas o terminologia emergentes posteriores pueden no estar representadas.
- Riesgo de doble uso: el clasificador esta disenado para detectar contenido tecnico de seguridad ofensiva, lo que conlleva riesgo de uso indebido fuera de contextos defensivos o educativos.
- Precision y recall no perfectos (92,8 % y 90,2 %): en filtrado a gran escala se produciran falsos positivos y falsos negativos, con impacto acumulado sobre corpus de billones de tokens.
- Idiomas: no se declara el conjunto de idiomas soportados; el entrenamiento procede de fuentes mayoritariamente en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explicitamente del riesgo de doble uso.
- Al ser un clasificador binario no genera texto ni ofrece explicaciones; requiere un pipeline adicional para interpretar sus salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/CyberSec-Text-Classification-ModernBert-Base
- Organizacion RISys-Lab: https://huggingface.co/RISys-Lab
- Dataset de entrenamiento: https://huggingface.co/datasets/RISys-Lab/cybersec-topic-classification-dataset-filtered
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper RedSage (OpenReview, ICLR 2026): https://openreview.net/forum?id=W4FAenIrQ2
