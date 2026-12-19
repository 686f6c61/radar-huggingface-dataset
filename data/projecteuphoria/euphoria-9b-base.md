# ProjectEuphoria/Euphoria-9B-Base

## Resumen

Euphoria-9B-Base es un checkpoint base de 9.409.813.744 parámetros desarrollado por ProjectEuphoria, una iniciativa independiente y no comercial centrada en escritura creativa. El modelo parte de Qwen/Qwen3.5-9B y ha sido sometido a un proceso de *continued pretraining* (preentrenamiento continuado) sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M, compuesto por 70 millones de artículos, utilizando predicción del siguiente token y el optimizador Muon con calentamiento de tasa de aprendizaje seguido de decaimiento coseno.

El objetivo declarado del proyecto es mejorar la capacidad de los modelos para escribir contenido narrativo, con énfasis explícito en contenido NSFW. Se trata de un checkpoint intermedio: el autor indica que es la versión base previa al entrenamiento con refuerzo (RL). El modelo se publica en formato safetensors (18,8 GB en el repositorio) y su pipeline es text-generation.

Es relevante porque documenta un caso de especialización vertical de un modelo generalista de ~9B mediante preentrenamiento continuado sobre un corpus de dominio, un enfoque cada vez más común para adaptar modelos abiertos a nichos concretos sin recurrir a RLHF genérico. La ausencia de licencia y de idiomas declarados en el Hub limita su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.5-9B; detalles concretos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de entrenamiento | ProjectEuphoria/Euphoria-Writing-Corpus-70M (70 millones de articulos) |
| Optimizador | Muon (warmup + cosine decay) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9,4 mil millones de parámetros. No se documentan en la información disponible innovaciones arquitectónicas propias de Euphoria: el trabajo se centra en el preentrenamiento continuado, no en cambios estructurales. No hay datos sobre número total de tokens procesados, composición detallada del dataset ni si se aplicaron fases de RLHF o DPO; de hecho, el autor indica explícitamente que este checkpoint es anterior a la fase de RL.

El entrenamiento consistió en *continued pretraining* con predicción del siguiente token sobre 70 millones de artículos de Euphoria-Writing-Pretrain-Corpus-70M, usando el optimizador Muon con calentamiento y decaimiento coseno de la tasa de aprendizaje. La model card incluye curvas de pérdida de preentrenamiento para los modelos de 9B y 27B, con valores por paso y medias móviles de 100 pasos, aunque los valores numéricos no están disponibles en el texto extraído.

## Capacidades

- Generación de texto orientada a escritura creativa y narrativa, con énfasis declarado en contenido NSFW.
- Generación conversacional (etiqueta `conversational` en el Hub).
- Preentrenamiento continuado sobre corpus de escritura, lo que debería mejorar el estilo y la coherencia narrativa respecto al modelo base.
- Capacidades heredadas de Qwen3.5-9B (razonamiento, código, matemáticas, multilingüismo, tool calling): no disponibles de forma explícita en la documentación de Euphoria; deben verificarse empíricamente.
- No se documentan modos especiales (thinking mode, visión, audio) ni soporte de agentes.

## Casos de uso

- Generación de ficción y narrativa larga: el modelo está especializado en escritura creativa mediante preentrenamiento continuado sobre 70 millones de artículos, por lo que es adecuado para asistencia en redacción de relatos, novelas y guiones con estilo narrativo consistente.
- Escritura de contenido NSFW con fines de investigación: el autor declara énfasis explícito en este dominio, lo que lo hace útil para estudiar cómo los datos de entrenamiento y el feedback moldean el contenido generado.
- Investigación sobre alineación y seguridad: al ser un checkpoint base previo a RL, sirve como referencia para comparar el efecto de fases posteriores de RL sobre el comportamiento del modelo.
- Fine-tuning de dominio: al partir de Qwen3.5-9B y publicarse en safetensors, puede usarse como punto de partida para ajustes específicos de estilo o género literario.
- Evaluación de corpus de escritura: permite medir el impacto de un corpus de 70 millones de artículos en métricas de perplejidad y calidad narrativa frente al modelo base.
- Prototipado de asistentes de redacción: para experimentos de generación de texto conversacional con sesgo hacia escritura creativa, siempre que se resuelva la ambigüedad de licencia.
- Estudio académico de sesgos y contenido sensible: útil para analizar cómo el preentrenamiento continuado sobre contenido NSFW afecta a la distribución de salidas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~9,4B parámetros: ~18,8 GB en FP16/BF16, ~9,4 GB en int8 y ~5-6 GB en cuantización de 4 bits.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en A100 40GB/80GB, H100 y RTX 4090 (24 GB) en FP16; en consumer GPU de 8-12 GB requeriría cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 en FP16; en GPUs de 8-12 GB solo con cuantización (no se publican GGUF oficiales).
- Opciones de despliegue: no documentadas. Al estar en safetensors y ser compatible con la familia Qwen, cabría esperar soporte en vLLM, TGI y llama.cpp tras conversión, pero no hay confirmación en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Euphoria-9B-Base | 9,41B | no disponible | no disponible | Escritura creativa (continued pretraining) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Modelo generalista |
| Euphoria-27B-Base | no disponible | no disponible | no disponible | Escritura creativa (misma familia) |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real, aunque hereda el del modelo base.
- Es un checkpoint base previo a RL: no ha pasado por fases de alineación, por lo que puede producir salidas menos controladas y con mayor riesgo de contenido inapropiado o alucinaciones.
- Énfasis explícito en contenido NSFW: puede generar material sensible; requiere filtros y políticas de uso en entornos productivos.
- Proyecto no comercial e independiente: el autor declara que comparte los modelos solo para investigación, aprendizaje y discusión.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Contexto no documentado: se desconoce la ventana máxima efectiva.
- Sesgos: no documentados; el preentrenamiento sobre un corpus de escritura puede introducir sesgos estilísticos y de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-9B-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
