# salsabil01/qwen2.5-0.5b-pubmedqa-grpo

## Resumen

`salsabil01/qwen2.5-0.5b-pubmedqa-grpo` es un ajuste fino del modelo Qwen2.5 de 0,5 mil millones de parametros, publicado por el usuario salsabil01 en Hugging Face. El nombre del repositorio indica que el ajuste se ha realizado sobre el conjunto de datos PubMedQA (preguntas y respuestas biomedicas) mediante GRPO (Group Relative Policy Optimization), una tecnica de optimizacion de politicas por refuerzo popularizada por DeepSeek. El modelo esta pensado para generacion de texto conversacional en el ambito de la literatura medica.

Se trata de un modelo muy pequeno (494 millones de parametros en los metadatos del Hub), lo que lo hace ejecutable en hardware de consumo y adecuado para experimentacion rapida o despliegue en entornos con recursos limitados. La model card es la plantilla generada automaticamente por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. Toda la informacion disponible procede de los metadatos del Hub y del nombre del repositorio.

La relevancia de este modelo es limitada pero clara: sirve como ejemplo de ajuste fino con RL sobre un modelo base pequeno para una tarea de dominio especifico (QA biomedico), y permite evaluar si un modelo de 0,5B puede mejorar en tareas de comprension lectora medica tras GRPO. No obstante, la ausencia total de documentacion y de resultados publicados obliga a tratar cualquier afirmacion sobre su rendimiento como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun el tag `qwen2`) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), tal como corresponde a la familia Qwen2. El tag `qwen2` y el campo `library_name: transformers` confirman la arquitectura base. El tamano del repositorio (1,0 GB) es coherente con pesos en bf16/fp16 de un modelo de ~494M de parametros.

El sufijo `grpo` del nombre del repositorio indica que el ajuste se realizo con Group Relative Policy Optimization, un algoritmo de RL sin modelo critico que estima ventajas relativas dentro de un grupo de respuestas muestreadas para la misma pregunta. El sufijo `pubmedqa` sugiere que el conjunto de datos de entrenamiento o evaluacion fue PubMedQA, un benchmark de preguntas de si/no/quizas sobre resumenes de articulos biomedicos. Sin embargo, la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, la funcion de recompensa utilizada, los hiperparametros ni si hubo etapas previas de SFT o DPO. Tampoco se especifica si se aplico RLHF adicional. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag `conversational`.
- Razonamiento y respuesta a preguntas, presumiblemente orientado al dominio biomedico por el nombre del repositorio (no verificado).
- Capacidad multilingue: no disponible (el modelo base Qwen2.5 es multilingue, pero no se documenta en esta ficha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Generacion de codigo y matematicas: no disponible de forma especifica; hereda las capacidades del base Qwen2.5-0.5B, pero no hay evaluacion publicada.

## Casos de uso

- Experimentacion academica con GRPO: el modelo sirve como caso de estudio para reproducir o comparar tecnicas de RL sobre modelos pequenos en tareas de QA biomedico, dado que el nombre del repositorio documenta el pipeline (PubMedQA + GRPO) aunque no los detalles.
- Prototipado de asistentes de QA medica en local: al caber en GPU de consumo, permite probar flujos de pregunta-respuesta sobre literatura biomedica antes de escalar a modelos mayores.
- Evaluacion de tecnicas de ajuste fino en entornos con recursos limitados: util para investigadores que quieran medir el impacto de GRPO en un modelo de 0,5B frente al base sin ajustar.
- Generacion de respuestas conversacionales de bajo coste: adecuado para demos o pruebas de integracion en pipelines de transformers/TGI donde la latencia y el coste importan mas que la precision.
- Filtrado o pre-anotacion de preguntas biomedicas: puede usarse como primer paso en un pipeline de clasificacion de preguntas sobre articulos, con revision humana posterior.
- Educacion y formacion: sirve para ilustrar en cursos o talleres como se publica un modelo ajustado en Hugging Face y como se documenta (o no) su procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tabla de evaluacion, ni metricas de PubMedQA, ni comparaciones con el modelo base. No deben asumirse mejoras sobre Qwen2.5-0.5B sin evidencia publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 (494M parametros x 2 bytes), alrededor de 0,5 GB en int8 y entre 0,3 y 0,4 GB en int4 (estimacion teorica; no hay cuantizaciones publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No hay GGUF publicado, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera baja latencia en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salsabil01/qwen2.5-0.5b-pubmedqa-grpo | 494M | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32.768 tokens (segun documentacion del base) | Si, en model card oficial | Apache 2.0 (segun documentacion del base) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion del base) | Si, en model card oficial | Apache 2.0 (segun documentacion del base) | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun documentacion del base) | Si, en model card oficial | Apache 2.0 (segun documentacion del base) | Hugging Face |

La comparativa se basa en datos publicos de los modelos base; no hay datos de rendimiento del modelo ajustado que permitan afirmar que supera a sus alternativas en PubMedQA.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla automatica de Hugging Face, sin informacion sobre entrenamiento, datos, licencia ni evaluacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor o asumirse la licencia del modelo base (Apache 2.0 en Qwen2.5) con cautela.
- Riesgo de alucinacion elevado en dominio biomedico: un modelo de 0,5B ajustado con GRPO sobre PubMedQA puede producir respuestas plausibles pero incorrectas; no debe usarse en contextos clinicos sin supervision experta.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base y del conjunto PubMedQA, que no se describe.
- Limitaciones de contexto e idioma: no documentadas; el contexto efectivo tras el ajuste no se especifica.
- Caveat de produccion: al no haber benchmarks publicados, no se recomienda su despliegue en produccion sin una evaluacion propia sobre el dominio objetivo.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ publicados, lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Hugging Face: https://huggingface.co/salsabil01/qwen2.5-0.5b-pubmedqa-grpo
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
