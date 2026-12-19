# saitejabandaru/hiresight-resume-ai

## Resumen

HireSight Resume AI es un modelo de clasificación de texto en inglés basado en `microsoft/deberta-v3-base` y afinado por Sai Teja Bandaru para analizar currículums (resumes) y clasificarlos en categorías profesionales. El modelo se presenta como una herramienta de "inteligencia de currículums" para plataformas de RRHH y ATS (Applicant Tracking Systems), y su tarea principal es la clasificación de secuencias dentro de 25 categorías laborales distintas.

El modelo cuenta con 184.440.600 parámetros totales, se distribuye en formato `safetensors` dentro de un repositorio de 0,4 GB y se publica bajo licencia Apache 2.0. Originalmente se publicó en Kaggle con un DOI asociado (10.34740/kaggle/m/740649) y se ha replicado en Hugging Face con los mismos archivos de pesos. Su relevancia radica en que ofrece un pipeline listo para usar con la librería `transformers` para una tarea concreta y de alto valor práctico en procesos de selección: la categorización automática de candidatos a partir de texto no estructurado.

Según la model card, el modelo se entrenó con 2.484 currículums repartidos en 25 categorías y reporta una precisión de validación del 91,5 %. No obstante, la información pública disponible es limitada: no se detallan hiperparámetros de entrenamiento, composición del dataset ni evaluaciones por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, `microsoft/deberta-v3-base`) |
| Parametros totales | 184.440.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no especifica el máximo; DeBERTa-v3-base admite hasta 512 tokens en su configuración estándar) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos `safetensors` en precisión completa; no se publican versiones GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`), con `tokenizer.json` y `tokenizer_config.json` |
| Pipeline | `text-classification` |
| Tamaño del repositorio | 0,4 GB |
| Modelo base | `microsoft/deberta-v3-base` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de `microsoft/deberta-v3-base`, un transformer encoder de la familia DeBERTa-v3 que incorpora atención desenredada (disentangled attention) y una capa de embedding mejorada respecto a DeBERTa-v2. Sobre esta base se añade una cabeza de clasificación de secuencias (`sequence classification`) para producir etiquetas de categoría profesional a partir del texto de un currículum.

Según la model card, el ajuste se realizó con 2.484 currículums distribuidos en 25 categorías, y se reporta una precisión de validación del 91,5 %. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset, el proceso de preprocesado, ni si se aplicaron técnicas de regularización, aumento de datos o ajuste de hiperparámetros. Tampoco se indica si hubo entrenamiento adicional con datos sintéticos o si el conjunto de validación se separó de forma estratificada. La variante publicada se identifica como "V2.0 High Accuracy" y contiene los pesos PyTorch en `safetensors`.

## Capacidades

- Clasificación de texto en inglés: asigna un currículum a una de 25 categorías profesionales.
- Extracción de perfiles estructurados a partir de texto no estructurado (según la descripción del autor, orientada a "structured profiles").
- Cálculo de puntuaciones de compatibilidad con ATS (según la model card, aunque no se detalla el mecanismo).
- Integración nativa con la librería `transformers` mediante `pipeline('text-classification', ...)`.
- Compatible con Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación automática de candidatos en un ATS: al recibir un currículum en texto plano, el modelo devuelve la categoría profesional más probable entre las 25 disponibles, lo que permite enrutar la candidatura al equipo de selección adecuado sin revisión manual inicial.
- Filtrado y priorización de candidaturas: en un proceso con cientos de currículums, el modelo permite agrupar y ordenar las candidaturas por categoría antes de la revisión humana, reduciendo el tiempo de triaje.
- Enriquecimiento de bases de datos de talento: integrado en un pipeline de ingesta, el modelo etiqueta automáticamente los perfiles almacenados para habilitar búsquedas por categoría y segmentación de la base de candidatos.
- Análisis de mercado laboral: al procesar grandes volúmenes de currículums, el modelo permite estimar la distribución de perfiles por categoría en un conjunto de datos, útil para estudios de demanda de talento.
- Validación de calidad de datos en pipelines de RRHH: el modelo puede usarse como comprobación de coherencia para detectar currículums mal etiquetados o categorías mal asignadas en un sistema existente.
- Prototipado rápido de funcionalidades de RRHH: gracias a su integración directa con `transformers` y a su tamaño moderado (184 M de parámetros), permite construir demos y pruebas de concepto de clasificación de currículums en pocas líneas de código.
- Clasificación por lotes en entornos con recursos limitados: al ser un modelo encoder de tamaño base, puede ejecutarse en GPU de consumo para procesar lotes de currículums en modo inferencia.

## Benchmarks y rendimiento

La model card solo reporta una métrica agregada:

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 91,5 % | Validación (2.484 currículums, 25 categorías) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni métricas por clase (precisión, recall, F1) en la información disponible. Tampoco se ofrecen comparativas con modelos de referencia en la tarea de clasificación de currículums.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 0,7-0,8 GB para los pesos (184 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB en GPU.
- VRAM estimada en FP16/BF16: aproximadamente 0,4 GB para los pesos, más overhead; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 funcionan sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (nativo), Text Embeddings Inference (TEI, según los tags del repositorio), endpoints compatibles de Hugging Face. No se distribuyen pesos GGUF, por lo que no hay soporte directo documentado para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un encoder de 184 M de parámetros, se espera una latencia baja por muestra en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan características estructurales con alternativas plausibles de la misma categoría (clasificación de texto en inglés basada en encoders):

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HireSight Resume AI | 184,4 M | No disponible (base DeBERTa-v3-base) | Clasificación de currículums (25 categorías) | Apache 2.0 | Hugging Face + Kaggle (DOI) |
| `microsoft/deberta-v3-base` | ~184 M | Hasta 512 tokens (configuración estándar) | Modelo base (encoder) | MIT | Hugging Face |
| `distilbert-base-uncased` | ~66 M | Hasta 512 tokens | Modelo base (encoder) | Apache 2.0 | Hugging Face |
| `roberta-base` | ~125 M | Hasta 512 tokens | Modelo base (encoder) | MIT | Hugging Face |

La comparativa se limita a características estructurales; no hay datos públicos que permitan comparar el rendimiento de HireSight frente a otros clasificadores de currículums.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo. Al entrenarse con 2.484 currículums, el modelo puede reflejar sesgos presentes en ese conjunto (por ejemplo, sobrerrepresentación de ciertas industrias, países o niveles de experiencia).
- Riesgo de alucinación: al ser un modelo de clasificación (no generativo), el riesgo de alucinación de texto no aplica; sin embargo, puede asignar categorías incorrectas con alta confianza en currículums atípicos o ambiguos.
- Limitaciones de contexto e idioma: el modelo está entrenado únicamente en inglés; su rendimiento en currículums en castellano u otros idiomas no está documentado y probablemente sea deficiente. La longitud máxima de contexto no se especifica en la model card (la base DeBERTa-v3-base admite hasta 512 tokens), lo que puede truncar currículums largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el autor no ofrece garantías sobre el rendimiento en producción.
- Caveats para producción: el modelo es una réplica de una publicación en Kaggle con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de validación independiente. La precisión del 91,5 % corresponde a un único conjunto de validación y no se desglosa por clase, por lo que el rendimiento en categorías minoritarias puede ser inferior. La model card menciona la extracción de "structured profiles" y "ATS compatibility scores", pero no se documenta cómo se obtienen ni si el modelo realmente los produce más allá de la clasificación de secuencias.
- Uso responsable: al tratarse de una herramienta de selección de personal, su uso en decisiones de contratación debe ir acompañado de supervisión humana para mitigar riesgos de discriminación.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/hiresight-resume-ai
- Kaggle (publicación original): https://www.kaggle.com/models/saitejabandaruin/hiresight-resume-ai
- DOI de Kaggle: https://doi.org/10.34740/kaggle/m/740649
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
