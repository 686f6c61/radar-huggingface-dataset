# Suqin-Test/turingtest-iclr2027-key-models-20261105

## Resumen

El repositorio `Suqin-Test/turingtest-iclr2027-key-models-20261105` es una colección de seis checkpoints finales de modelos de lenguaje derivados de Qwen2.5 (3B y 7B) y Llama-3-8B, publicados por el usuario Suqin-Test como material asociado a un experimento denominado "Helios" y enmarcado en una supuesta submission a ICLR 2027. No se trata de un modelo único, sino de un contenedor de artefactos de investigación: cada subdirectorio corresponde a una variante de ajuste fino (SFT, DPO o SimPO) sobre un modelo base distinto, orientada a estudiar respuestas humanas, optimización de preferencias y orden de entrenamiento.

La información pública es muy limitada: la model card no documenta arquitectura propia, número de parámetros, longitud de contexto, idiomas ni licencia, y remite explícitamente a un "archivo privado de réplica" que no está disponible. El repositorio ocupa 77,4 GB y contiene únicamente pesos en formato safetensors, sin estados de optimizador ni datasets. Por tanto, cualquier dato técnico debe inferirse de los modelos base citados (Qwen2.5 y Llama-3), no de la documentación del autor.

Su relevancia actual es fundamentalmente metodológica: sirve como referencia para reproducir comparativas entre SFT, DPO y SimPO a distintas escalas (3B, 7B, 8B) y para estudiar el efecto del orden de entrenamiento. No obstante, la ausencia de métricas, configuraciones y licencia lo hace inadecuado como modelo de producción sin una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen2.5 y Llama-3; no documentada en la model card) |
| Parametros totales | 3B (cuatro variantes Qwen2.5-3B), 7B (Qwen2.5-7B) y 8B (Llama-3-8B); no disponible desglose por checkpoint |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible en la model card; depende del modelo base (Qwen2.5 soporta hasta 128K en sus versiones estándar, Llama-3 hasta 8K, pero no se confirma para estos checkpoints) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada checkpoint parte de un modelo base distinto: Qwen2.5-3B (cuatro variantes), Qwen2.5-7B (una variante) y Llama-3-8B (una variante). Sobre ellos se aplican tres tipos de ajuste: supervised fine-tuning (SFT) con respuestas humanas del dataset Dolly, SFT con el dataset SHP (Stanford Human Preferences), y optimización de preferencias mediante DPO y SimPO sobre SHP. Adicionalmente, el checkpoint `qwen25-3b-training-order-sft` explora el efecto del orden de entrenamiento a escala 3B.

La model card no proporciona número de tokens de entrenamiento, composición detallada del dataset, hiperparámetros, ni si hubo fases adicionales de RLHF o alignment. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento. Toda la información de configuración, métricas y resultados se declara preservada en un archivo privado de réplica no accesible, lo que impide verificar el procedimiento experimental.

## Capacidades

- Generación de texto autoregresiva, heredada de Qwen2.5 y Llama-3.
- Ajuste orientado a respuestas estilo humano (checkpoint `qwen25-3b-dolly-human-sft`).
- Alineación con preferencias humanas mediante DPO y SimPO (checkpoints `shp-dpo` y `shp-simpo`).
- Razonamiento y conocimiento general en la medida en que lo aporten los modelos base; no se documentan capacidades específicas adicionales.
- Soporte de tool calling / function calling: no disponible en la documentación (depende del modelo base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de alineación: comparar SFT, DPO y SimPO sobre el mismo dataset (SHP) y misma escala (3B) para medir el impacto de cada método en la calidad de las respuestas.
- Estudio del orden de entrenamiento: el checkpoint `qwen25-3b-training-order-sft` permite analizar cómo varía el rendimiento según la secuencia de datos, útil para investigadores que diseñan curricula de entrenamiento.
- Evaluación de escalado: comparar `qwen25-3b-shp-sft`, `qwen25-7b-shp-sft` y `llama3-8b-shp-sft` para estudiar el efecto del tamaño del modelo y de la familia base con el mismo pipeline de SFT.
- Generación de respuestas con estilo humano: el checkpoint entrenado con Dolly puede emplearse en prototipos de asistentes conversacionales donde se priorice un tono natural, siempre tras evaluación propia.
- Baseline para investigación en preferencias: los checkpoints DPO y SimPO sirven como referencia para nuevos métodos de optimización de preferencias sobre SHP.
- Docencia y formación: material práctico para cursos sobre fine-tuning, DPO y evaluación de modelos, dado que cubre varias escalas y métodos en un solo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para los checkpoints de 3B, 14-16 GB para el de 7B y 16-18 GB para el de 8B (estimación basada en el tamaño de parámetros, no confirmada por el autor).
- En cuantización de 8 bits: alrededor de 3-4 GB (3B), 7-8 GB (7B) y 8-9 GB (8B).
- En cuantización de 4 bits: alrededor de 2-3 GB (3B), 4-5 GB (7B) y 5-6 GB (8B).
- GPU recomendadas: A100 40/80 GB o H100 para servir varios checkpoints en paralelo; RTX 4090 (24 GB) suficiente para cualquiera de los checkpoints individuales en fp16.
- Consumer GPU: los checkpoints de 3B caben en GPUs de 8-12 GB; los de 7B y 8B requieren al menos 16 GB en fp16 o cuantización para GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque el repositorio solo incluye safetensors y habría que convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-3b-* (este repo) | 3B | no disponible | SFT (Dolly/SHP), DPO, SimPO | no disponible | safetensors en HF |
| qwen25-7b-shp-sft (este repo) | 7B | no disponible | SFT (SHP) | no disponible | safetensors en HF |
| llama3-8b-shp-sft (este repo) | 8B | no disponible | SFT (SHP) | no disponible | safetensors en HF |
| Qwen2.5-3B-Instruct (base) | 3B | 32K-128K según variante | SFT + RLHF | Apache 2.0 (según versión) | amplia |
| Llama-3-8B-Instruct (base) | 8B | 8K | SFT + RLHF | Llama 3 Community License | amplia |

No se dispone de datos de rendimiento comparativo entre estos checkpoints y sus bases, por lo que la comparativa se limita a parámetros, método y licencia.

## Limitaciones y advertencias

- Ausencia total de licencia documentada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el repo como no licenciado.
- Sin métricas ni benchmarks publicados: imposible verificar la calidad de los checkpoints frente a sus modelos base.
- Sin información sobre datasets, hiperparámetros ni procedimiento: la reproducibilidad es nula con la documentación pública.
- Riesgo de alucinación y sesgos heredado de Qwen2.5 y Llama-3, agravado por el ajuste sobre Dolly y SHP, que pueden introducir sesgos de estilo y de preferencia.
- Idiomas no declarados: no se garantiza un comportamiento multilingüe correcto más allá de lo que ofrezcan los modelos base.
- Contexto no confirmado: no se debe asumir la ventana larga de Qwen2.5 sin verificación empírica en estos checkpoints.
- Repositorio de investigación sin mantenimiento declarado ni pipeline definido; no apto para producción sin evaluación y conversión propias.
- El nombre del repositorio sugiere una submission a ICLR 2027; los resultados citados en la model card no son verificables públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/Suqin-Test/turingtest-iclr2027-key-models-20261105
- Modelo base Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo base Llama-3: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Dataset Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SHP: https://huggingface.co/datasets/stanfordnlp/SHP
- Paper SimPO: https://arxiv.org/abs/2405.14734
- Paper DPO: https://arxiv.org/abs/2305.18290
