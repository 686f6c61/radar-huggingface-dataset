# seleixi/BAE

## Resumen

BAE (Machine Translation Evaluation Beyond Semantic Adequacy) es un evaluador de calidad de traducción automática sin referencia (reference-free) e interpretable, desarrollado por seleixi. Dado un texto fuente y una traducción candidata, devuelve una puntuación de calidad de 1 a 5 acompañada de una justificación estructurada según una rúbrica jerárquica que va más allá de la adecuación semántica: cubre fluidez, función, naturalidad, estilo, registro y tono.

El repositorio contiene dos adaptadores LoRA (r=16, alpha=32) entrenados con SFT seguido de GRPO sobre modelos Qwen3.5 de 4B y 9B parámetros: BAE-4B y BAE-9B. El entrenamiento se realizó únicamente con datos puntuales inglés-chino, y el modelo demuestra generalización zero-shot a otros pares de idiomas y a configuración pairwise (evaluación comparativa).

Su relevancia radica en que supera a métricas neuronales aprendidas (COMET, MetricX) y a evaluadores basados en LLM en correlación con juicios humanos, además de ofrecer una puntuación discreta de 1-5 con justificación interpretable, algo que las métricas de regresión tradicionales no proporcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3.5; r=16, alpha=32) |
| Parametros totales | 4B (BAE-4B) y 9B (BAE-9B) en el modelo base; el adaptador LoRA es de tamano reducido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 0.3 GB con adaptadores PEFT en safetensors) |
| Idiomas soportados | en, zh (entrenado en ingles-chino; generalizacion zero-shot a otros pares) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

BAE se construye como adaptadores LoRA (rango 16, alpha 32) sobre los modelos base Qwen3.5-4B y Qwen3.5-9B. El entrenamiento combina SFT (supervised fine-tuning) seguido de GRPO (Group Relative Policy Optimization) sobre el dataset BAE-Bench, compuesto por datos de evaluación de traducción inglés-chino con calificaciones humanas ciegas en escala 1-5.

La innovación principal es la rúbrica BAE-Rubric, una estructura jerárquica de tres dimensiones centrales (S1: precisión semántica y control de errores literales; S2: gramática, fluidez y legibilidad en lengua destino; S3: equivalencia funcional, intención y claridad pragmática) y cuatro dimensiones más allá de la adecuación (SA1: expresión nativa y colocación; SA2: refinamiento estilístico y calidad expresiva; SA3: ajuste de registro, género y contexto discursivo; SA4: consistencia de tono, formalidad y actitud). El modelo genera tanto la puntuación como la justificación siguiendo esta rúbrica.

## Capacidades

- Evaluación de calidad de traducción automática sin referencia (reference-free), devolviendo puntuación 1-5 y justificación interpretable.
- Evaluación puntual (pointwise) y comparativa (pairwise) entre traducciones candidatas.
- Discriminación de alta calidad: distingue entre traducciones humanas de nivel 4 y 5.
- Generalización cross-lingual zero-shot: entrenado solo en inglés-chino, transfiere a otros pares como inglés-alemán (MQM24).
- Razonamiento estructurado mediante la rúbrica BAE-Rubric de 7 dimensiones.
- Capacidad de evaluar más allá de la adecuación semántica: fluidez, estilo, registro, tono y naturalidad.
- No se indica soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Control de calidad en pipelines de traducción automática: integrar BAE como filtro automático que puntúa cada traducción generada y marca para revisión humana aquellas con puntuación inferior a un umbral, usando la justificación para priorizar la revisión.
- Evaluación de sistemas de MT en producción: comparar versiones de un motor de traducción mediante evaluación pairwise, aprovechando la capacidad de BAE-9B para uso comparativo y fuera de dominio.
- Selección de proveedor de traducción: evaluar traducciones de distintos proveedores externos con una métrica interpretable y correlacionada con juicios humanos, sin necesidad de traducciones de referencia.
- Investigación en métricas de MT: usar BAE como baseline o componente en experimentos de evaluación de traducción, dado que supera a métricas aprendidas como COMET-QE y MetricX-24 en BAE-Bench.
- Auditoría de calidad editorial: la rúbrica SA1-SA4 permite detectar problemas de registro, tono o estilo que las métricas de adecuación semántica no capturan, útil en localización de contenidos de marketing o legales.
- Evaluación cross-lingual sin datos anotados: aplicar BAE a pares de idiomas distintos del inglés-chino (como inglés-alemán) gracias a su generalización zero-shot, sin necesidad de reentrenamiento.
- Filtrado de datos de entrenamiento: puntuar corpus paralelos sintéticos para descartar traducciones de baja calidad antes de usarlos en el entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados en BAE-Bench (505 ítems, acuerdo con calificaciones humanas ciegas; score accuracy = coincidencia exacta 1-5):

| Evaluador | Spearman ↑ | Pearson ↑ | MAE ↓ | Score acc. (%) ↑ |
|---|---:|---:|---:|---:|
| COMET-QE-wmt20 | .565 | .581 | .974 | – |
| Kiwi-XXL | .606 | .635 | .905 | – |
| xCOMET-XXL | .464 | .465 | 1.089 | – |
| MetricX-24-XXL | .628 | .642 | .891 | – |
| GEMBA-MQM | .527 | .529 | 1.006 | – |
| Qwen3.5-9B | .666 | .679 | 1.085 | 22.0 |
| DeepSeek-V4.1-Flash | .701 | .707 | .816 | 33.5 |
| GPT-6 Astra | .764 | .771 | .836 | 37.4 |
| GPT-6 Astra + BAE-Rubric | .795 | .801 | .582 | 51.1 |
| **BAE-4B** | **.802** | .796 | **.566** | **55.4** |
| **BAE-9B** | .776 | .763 | .620 | 53.3 |

Resultados en benchmarks externos (pairwise accuracy, %):

| Modelo | T-index (Human) | MQM24 En-De |
|---|---:|---:|
| BAE-9B | 77.3 | 72.2 |
| BAE-4B | 74.7 | 68.3 |

Los modelos BAE logran mejoras relativas del 28% y 24% en correlación Spearman y Pearson sobre la métrica aprendida más fuerte evaluada. BAE-4B es el mejor en BAE-Bench; BAE-9B es la recomendación por defecto para uso fuera de dominio y pairwise.

## Requisitos de hardware

- El repositorio contiene adaptadores LoRA (0.3 GB); la inferencia requiere cargar el modelo base Qwen3.5-4B o Qwen3.5-9B junto con el adaptador.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende del modelo base y la cuantización; un modelo de 4B en FP16 requiere aproximadamente 8-10 GB y uno de 9B aproximadamente 18-20 GB, pero estos valores no están confirmados en la ficha del autor).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado; previsiblemente el modelo base de 4B sí en GPUs de 12-16 GB con cuantización, pero no hay datos publicados.
- Opciones de despliegue: no disponible (la librería indicada es PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | BAE-Bench Spearman | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAE-4B | Evaluador MT (LoRA) | 4B | .802 | Apache-2.0 | Hugging Face |
| BAE-9B | Evaluador MT (LoRA) | 9B | .776 | Apache-2.0 | Hugging Face |
| MetricX-24-XXL | Métrica regresión | no disponible | .628 | no disponible | no disponible |
| COMET-QE-wmt20 | Métrica regresión | no disponible | .565 | no disponible | no disponible |
| GPT-6 Astra + BAE-Rubric | LLM con prompt | no disponible | .795 | propietaria | API |

BAE-4B supera a todas las métricas neuronales aprendidas y a los evaluadores basados en LLM evaluados en BAE-Bench, incluyendo GPT-6 Astra con la rúbrica en el prompt, con una licencia permisiva Apache-2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación en las justificaciones generadas: el modelo produce racionales interpretables, pero no hay datos publicados sobre la fidelidad de esas justificaciones.
- Limitaciones de idioma: entrenado exclusivamente en inglés-chino; la generalización a otros pares es zero-shot y no está garantizada en todos los dominios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5 tiene su propia licencia que debe verificarse por separado.
- El repositorio contiene adaptadores LoRA, no pesos completos; es necesario cargar el modelo base correspondiente.
- No se han publicado datos sobre longitud de contexto, cuantización ni despliegue en producción.
- El modelo está diseñado específicamente para evaluación de MT; no es un modelo de generación general.

## Enlaces

- Hugging Face: https://huggingface.co/seleixi/BAE
- Dataset BAE-Bench: https://huggingface.co/datasets/seleixi/BAE-Bench
- Paper (arXiv): https://arxiv.org/pdf/2612.15964
- GitHub: https://github.com/SeleiXi/BAE
- Web oficial: https://bae.seleixi.com
- Subcarpeta BAE-9B: https://huggingface.co/seleixi/BAE/tree/main/BAE-9B
- Subcarpeta BAE-4B: https://huggingface.co/seleixi/BAE/tree/main/BAE-4B
