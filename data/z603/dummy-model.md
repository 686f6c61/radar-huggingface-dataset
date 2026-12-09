# z603/dummy-model

## Resumen

El modelo identificado como z603/dummy-model es un checkpoint publicado en Hugging Face por el usuario z603. Por su identificador y por el contenido de su model card, se trata de un modelo de relleno (dummy) generado automáticamente por la plataforma al subir un repositorio de transformers, sin documentación sustantiva sobre su origen, entrenamiento o propósito. No debe confundirse con un modelo entrenado y validado para producción.

Los metadatos técnicos indican que se trata de un modelo de la familia CamemBERT (tag `camembert`), orientado a la tarea de `fill-mask` (enmascarado de tokens) y compatible con la librería transformers. El recuento real de parámetros en safetensors es de 110.655.493, lo que lo sitúa en el rango de los modelos BERT-base/RoBERTa-base (aproximadamente 110 millones de parámetros), un tamaño manejable para inferencia en hardware de consumo.

Su relevancia práctica es limitada: no hay información sobre datos de entrenamiento, licencia, idiomas ni evaluación. La ficha se redacta para dejar constancia rigurosa de lo que se sabe y de lo que no, de modo que cualquier desarrollador pueda evaluar rápidamente que este checkpoint no es apto para uso en producción sin una validación previa exhaustiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia CamemBERT, según tag `camembert`) |
| Parámetros totales | 110.655.493 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | fill-mask |
| Tamaño del repositorio | 0,4 GB |
| Compatibilidad | endpoints_compatible |
| Región | us |

## Arquitectura y entrenamiento

La única información arquitectónica disponible proviene del tag `camembert`, que apunta a la familia CamemBERT, un transformer encoder basado en RoBERTa adaptado al francés. El recuento de 110,6 millones de parámetros es coherente con una configuración tipo base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención), aunque no se confirma en la model card. La tarea declarada es `fill-mask`, propia de modelos de lenguaje enmascarados (MLM).

No hay información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos encoder MLM). La model card es la plantilla automática de Hugging Face y todos los campos sustantivos aparecen como "[More Information Needed]". No se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Relleno de máscaras (fill-mask): única capacidad declarada por el pipeline del repositorio.
- Representaciones contextuales de tokens: al ser un encoder tipo BERT/CamemBERT, puede emplearse para extraer embeddings contextuales, aunque no está documentado.
- Clasificación de secuencias y token classification: plausibles por arquitectura, pero no confirmadas ni ajustadas.
- Generación de texto autoregresiva: no soportada (no es un modelo causal).
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y agentes: no soportado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Pruebas de integración de pipelines transformers: sirve para validar que un entorno de inferencia carga correctamente un checkpoint `fill-mask` con pesos safetensors, sin coste computacional relevante.
- Maquetación de demos y entornos de staging: al ocupar 0,4 GB, permite montar un endpoint `endpoints_compatible` de prueba antes de sustituirlo por un modelo real.
- Relleno de máscaras en experimentos exploratorios: si el checkpoint resultara ser un CamemBERT funcional, podría emplearse para tareas de enmascarado en francés, aunque esto requiere validación previa.
- Extracción de embeddings para prototipos: la arquitectura encoder permitiría, en principio, generar representaciones vectoriales para búsqueda semántica, siempre que se verifique la calidad del checkpoint.
- Evaluación comparativa de infraestructura: útil como carga de referencia para medir latencia y throughput de un servidor de inferencia con un modelo de ~110 M de parámetros.
- Docencia y formación: ejemplo práctico de estructura de repositorio Hugging Face y de model card autogenerada para explicar buenas prácticas de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110,6 M × 4 bytes), más activaciones y overhead del runtime.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como GTX 1650, RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (nativo), Hugging Face Inference Endpoints (tag `endpoints_compatible`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada para este checkpoint concreto.
- Latencia y throughput: no disponibles; al ser un modelo de ~110 M de parámetros, la latencia esperada es baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z603/dummy-model | 110,6 M | no disponible | fill-mask | no disponible | Hugging Face |
| CamemBERT (base) | ~110 M | 512 tokens | fill-mask / encoder | MIT | Hugging Face |
| RoBERTa-base | ~125 M | 512 tokens | fill-mask / encoder | MIT | Hugging Face |
| BERT-base multilingual | ~178 M | 512 tokens | fill-mask / encoder | Apache 2.0 | Hugging Face |

La comparación es orientativa: la fila de z603/dummy-model refleja únicamente los metadatos publicados, mientras que los modelos de referencia cuentan con documentación y evaluación extensas. No se dispone de datos de rendimiento del modelo evaluado para comparar métricas.

## Limitaciones y advertencias

- Model card autogenerada: todos los campos sustantivos (autoría, datos, licencia, evaluación) aparecen como "[More Information Needed]", por lo que no hay garantía sobre el origen ni la calidad del checkpoint.
- Licencia no disponible: no puede asumirse uso comercial permitido; la ausencia de licencia explícita es un riesgo legal en producción.
- Idiomas no declarados: no se puede confirmar el soporte de francés, castellano ni ningún otro idioma.
- Riesgo de alucinación y salidas sin sentido: al no haber evaluación, no se descarta que los pesos estén aleatorios o mal entrenados.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada.
- Sin benchmarks: imposible comparar su calidad frente a alternativas consolidadas.
- Nombre "dummy": el identificador sugiere que podría tratarse de un repositorio de prueba, no de un modelo destinado a uso real.
- Recomendación: validar el checkpoint con un conjunto de pruebas propio antes de cualquier uso, y no emplearlo en producción sin sustituirlo por un modelo documentado y con licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/z603/dummy-model
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
