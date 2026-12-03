# SusanHill/zils-mini-rl3

## Resumen

zils-mini-rl3 es un ajuste fino mediante LoRA de un modelo de decisión de la familia Zils, publicada por el usuario SusanHill en Hugging Face. El punto de partida no es un modelo base original, sino un "soup" (promedio uniforme de pesos) que combina dos modelos previos de la misma familia: joamCriff123/zils-mini-m1124a y malkolm777/zils-mini-m24-teacher-mlp. Sobre esa mezcla se aplica un LoRA de rango 32 con tasa de aprendizaje 3e-5 para especializarlo en tareas de decisión y clasificación.

El modelo tiene 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) según los pesos en safetensors, y el repositorio ocupa 9,1 GB. Está etiquetado con el tag qwen3_5, lo que sugiere que la arquitectura subyacente deriva de la familia Qwen 3.5, aunque la model card no detalla la arquitectura ni la longitud de contexto. La licencia es Apache 2.0.

Su relevancia es acotada: se trata de un experimento de ajuste fino con muy poca tracción pública (0 descargas y 0 likes en el momento de la consulta) y una model card extremadamente escueta. Resulta interesante como ejemplo de pipeline de destilación de probabilidades de un profesor (vllm-sr/d3-ultra) sobre un conjunto de datos propio (zils-ai/zils-relay-answers), pero no hay información pública sobre evaluación, idiomas o rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag qwen3_5; requiere custom_code) |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. El tag qwen3_5 y la presencia de custom_code indican que el modelo requiere cargar código personalizado del repositorio para su ejecución, presumiblemente porque la arquitectura base de Qwen 3.5 no está integrada de forma nativa en todas las versiones de Transformers. No se especifican número de capas, dimensión oculta, mecanismo de atención ni tipo de normalización.

El entrenamiento consiste en un ajuste fino LoRA de rango 32 con tasa de aprendizaje 3e-5 aplicado sobre un promedio uniforme de pesos de dos modelos de la familia Zils. Los datos de entrenamiento combinan 50.000 filas de probabilidades de profesor generadas por vllm-sr/d3-ultra, extraídas del dataset zils-ai/zils-relay-answers, más 29.300 filas con objetivos derivados del soup y mezclados con datos gold. Esas filas adicionales cubren tareas de Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, emoción, ironía, sarcasmo, sentimiento, MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI y CLINC. Las filas semilla del examen público Zils (v1-v3) se excluyeron explícitamente de este run. No se menciona RLHF ni DPO; el enfoque es destilación de probabilidades de profesor más mezcla de objetivos supervisados.

## Capacidades

- Clasificación y decisión sobre tareas de comprensión del lenguaje: el conjunto de datos de entrenamiento incluye MNLI, ANLI, RTE, QNLI, SIQA, PIQA y CSQA, lo que apunta a capacidades de inferencia de lenguaje natural y respuesta a preguntas.
- Razonamiento aritmético básico: se entrenó con filas de GSM8K.
- Análisis de sentimiento, emoción, ironía y sarcasmo: presencia explícita de esos conjuntos en los datos de entrenamiento.
- Clasificación de intenciones y tickets: Banking77 y CLINC forman parte de la mezcla de datos.
- Clasificación temática de documentos: 20 Newsgroups y STS-B están incluidos.
- Capacidades generales de instrucción: Glaive y BIG-bench aparecen en la mezcla.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo se entrenó con Banking77 y CLINC, por lo que puede asignar intenciones a consultas de atención al cliente en un pipeline de enrutamiento. Requiere validación previa porque no hay métricas publicadas.
- Análisis de sentimiento y detección de sarcasmo en reseñas: la mezcla incluye sentimiento, ironía y sarcasmo; se usaría como clasificador de una sola pasada sobre textos cortos, con umbral de confianza calibrado localmente.
- Inferencia de lenguaje natural para sistemas de preguntas y respuestas: los datos de MNLI, ANLI, RTE, SIQA y CSQA lo orientan a tareas de entailment y elección múltiple, útil como componente de un pipeline RAG para verificar si un pasaje respalda una afirmación.
- Razonamiento aritmético de un paso: con filas de GSM8K en el entrenamiento, puede emplearse como extractor de operaciones en problemas sencillos, siempre con verificación externa del resultado.
- Clasificación temática de documentos y noticias: el conjunto 20 Newsgroups permite usarlo como etiquetador de categorías en un sistema de indexación o moderación de contenido.
- Destilación como profesor auxiliar: dado que el modelo se generó a partir de probabilidades de profesor, puede reutilizarse como generador de etiquetas suaves para entrenar modelos más pequeños en dominios acotados, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque no se confirman formatos GGUF publicados.
- GPU recomendadas: A100 40 GB o H100 para servir en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado.
- GPU de consumo: cabe en tarjetas de 16 GB o más en fp16; en 8 bits podría intentarse en 8-12 GB, pero sin datos verificados de cuantización.
- Opciones de despliegue: Transformers con trust_remote_code activado (obligatorio por el tag custom_code); vLLM y TGI solo si la arquitectura personalizada está soportada; llama.cpp/Ollama únicamente si se generan pesos GGUF, que no se ofrecen en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay información pública suficiente para establecer una comparativa fiable con alternativas de la misma categoría. Se indica "no disponible" en parámetros de contexto, rendimiento y evaluación de los modelos comparables. Como referencia estructural, el modelo pertenece a la franja de ~4,5 mil millones de parámetros, donde existen alternativas consolidadas como Qwen2.5-3B/7B o Llama 3.2-3B, pero no se dispone de datos que permitan comparar rendimiento, contexto ni calidad de forma responsable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-rl3 | ~4,54 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de ~4-5 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente.
- La model card es mínima: no declara idiomas, contexto, arquitectura ni evaluación; cualquier despliegue exige caracterización propia.
- Requiere cargar código personalizado (custom_code) del repositorio, lo que implica revisar el código antes de ejecutarlo en entornos de producción por motivos de seguridad.
- Riesgo de alucinación inherente a un modelo de ~4,5 B ajustado con destilación: no se han publicado evaluaciones de fidelidad factual.
- Sesgos desconocidos: la mezcla de datos incluye conjuntos con sesgos sociales (Glaive, BIG-bench, 20 Newsgroups) y no se documenta ningún proceso de mitigación.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a LICENSE y NOTICE del repositorio y al card del dataset zils-ai/zils-relay-answers para las licencias por fuente; conviene verificar esas condiciones antes de un uso comercial.
- El modelo base es un promedio de pesos de dos modelos de terceros; la trazabilidad de los datos originales de esos modelos no está documentada en esta ficha.
- Exclusión de las filas del examen público Zils (v1-v3) en este run: cualquier comparación con resultados previos de la familia Zils debe hacerse con cautela, ya que los conjuntos de evaluación no son directamente comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-mini-rl3
- Modelo base 1: https://huggingface.co/joamCriff123/zils-mini-m1124a
- Modelo base 2: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp
- Dataset de entrenamiento: https://huggingface.co/datasets/zils-ai/zils-relay-answers
- Paper, blog, repositorio o demo adicionales: no disponible
