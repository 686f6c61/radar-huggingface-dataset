# soumahkele/mon-ia-polyvalente

## Resumen

`mon-ia-polyvalente` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario soumahkele en Hugging Face. El modelo base empleado es la versión cuantizada a 4 bits de Unsloth (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`), y el entrenamiento se realizó con la librería Unsloth, que acelera el proceso de ajuste fino aproximadamente el doble respecto a los pipelines convencionales. Se trata, por tanto, de un derivado de la familia Qwen2.5, una arquitectura transformer decoder-only de 3.000 millones de parámetros desarrollada originalmente por Alibaba Cloud.

La model card es extremadamente escueta: no documenta el conjunto de datos de entrenamiento, el número de tokens utilizados, la metodología (SFT, DPO, RLHF) ni los hiperparámetros del ajuste. El autor declara únicamente el modelo base, la licencia Apache 2.0 y el uso de Unsloth. El repositorio ocupa 0,1 GB, lo que sugiere que los pesos publicados podrían estar en formato cuantizado o incompletos respecto a un checkpoint completo de 3B en fp16 (que rondaría los 6 GB).

El modelo es relevante como ejemplo de flujo de trabajo de ajuste fino ligero con Unsloth sobre un modelo pequeño e instructivo, pero carece de documentación que permita evaluar su calidad, su dominio de especialización o su idoneidad para producción. Con cero descargas y cero likes en el momento de la consulta, no existe evidencia de validación por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (heredados del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, según la documentación de Qwen) |
| Tipos de cuantizacion | El modelo base es bnb-4bit; el repo no especifica el formato de los pesos publicados |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (según los tags del repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2: un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base, Qwen2.5-3B-Instruct, fue entrenado por Alibaba con un corpus multilingüe y posteriormente alineado mediante instrucciones. Sobre esa base, soumahkele aplicó un ajuste fino supervisado (SFT) utilizando Unsloth, que implementa kernels optimizados para reducir el consumo de memoria y duplicar la velocidad de entrenamiento mediante técnicas como el gradiente checkpointing eficiente y la fusión de operaciones.

No se dispone de información sobre el dataset de ajuste, el número de pasos, la tasa de aprendizaje, el tamaño de lote ni si se aplicaron técnicas de alineación adicionales como DPO o RLHF. Tampoco se documenta si el entrenamiento se realizó sobre los pesos cuantizados a 4 bits (QLoRA) o sobre una versión en precisión completa. Esta ausencia de metadatos impide reproducir el entrenamiento o evaluar su impacto sobre el comportamiento del modelo base.

## Capacidades

- Generación de texto instructivo, heredada de Qwen2.5-3B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad media.
- Generación de código y explicaciones técnicas (capacidad del modelo base).
- Matemáticas de nivel escolar y universitario básico (capacidad del modelo base).
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5-Instruct).
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base soporta más idiomas.
- No se documentan capacidades especiales adicionales (visión, audio, modo thinking) en la model card.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede gestionar diálogos multi-turno en inglés gracias a su naturaleza instructiva, aunque su ventana de contexto efectiva no está documentada en el repo.
- Experimentación académica con ajuste fino: sirve como ejemplo de pipeline Unsloth sobre Qwen2.5-3B para estudiar el impacto de fine-tunings ligeros.
- Generación de código en entornos de desarrollo: el modelo base Qwen2.5-3B-Instruct tiene capacidades de programación que se conservan parcialmente tras el ajuste, útil para autocompletado o explicación de fragmentos.
- Educación y tutoría automatizada: respuestas a preguntas técnicas en inglés con un modelo pequeño desplegable en hardware modesto.
- Clasificación y extracción de información: uso como base para tareas de NLP supervisadas tras el ajuste, aunque no hay evidencia documentada de su rendimiento en estas tareas.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 3B, puede ejecutarse en GPUs de consumo (ver sección de hardware), lo que lo hace adecuado para demos locales o entornos edge.
- Investigación sobre sesgos y alucinaciones: modelo pequeño y poco documentado que puede servir para estudiar la degradación de capacidades tras fine-tunings no verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K ni ninguna otra) ni comparaciones con el modelo base. Tampoco se documenta una evaluación cualitativa del efecto del ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 3B en fp16 requiere aproximadamente 6 GB de VRAM; en cuantización de 4 bits, alrededor de 2-3 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB), A100 (40/80 GB) y H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM si se usan cuantizaciones de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque el repo no los incluye.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mon-ia-polyvalente | 3B | no disponible (base: 32k) | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning no documentado |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, documentado y evaluado |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Requiere aceptar licencia; contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Contexto mayor y licencia permisiva |

La comparación directa con el modelo base es la más relevante: `mon-ia-polyvalente` no documenta mejoras sobre Qwen2.5-3B-Instruct y carece de evaluaciones que justifiquen su uso frente al original.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide conocer sesgos introducidos o dominios de especialización.
- Riesgo elevado de alucinación, inherente a modelos de 3B y no mitigado por ninguna evaluación publicada.
- El ajuste fino sobre un modelo cuantizado a 4 bits puede degradar capacidades respecto al modelo base original.
- Idioma declarado únicamente inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene verificar las condiciones de la licencia original de Alibaba.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por la comunidad.
- El tamaño del repositorio (0,1 GB) es anómalamente pequeño para un modelo de 3B, lo que sugiere pesos incompletos, cuantizados o un fallo en la subida; conviene verificar la integridad antes de usarlo.
- No se recomienda su uso en producción sin una evaluación propia exhaustiva.

## Enlaces

- [Hugging Face: soumahkele/mon-ia-polyvalente](https://huggingface.co/soumahkele/mon-ia-polyvalente)
- [Modelo base: unsloth/Qwen2.5-3B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Modelo original Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
