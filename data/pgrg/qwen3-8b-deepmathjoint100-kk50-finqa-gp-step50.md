# PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gp-step50

## Resumen

Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gp-step50 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-8B, desarrollado por el usuario PGRG del Hub de Hugging Face y publicado el 24 de diciembre de 2026. Se trata de un experimento de entrenamiento continuado sobre un modelo base de 8.190.735.360 parámetros, orientado a mejorar tareas de razonamiento matemático y análisis financiero mediante un esquema de ajuste selectivo de gradientes.

El procedimiento descrito por el autor aplica un Joint Adam durante 100 pasos sobre el conjunto DeepMath-Hard y 50 pasos sobre Knights and Knaves, seguido de una etapa final de 50 pasos adicionales sobre el conjunto MMOPD Finance (evaluación FinQA). El ajuste utiliza una tasa de aprendizaje de 1e-6 y una semilla de entrenamiento fija (42). La innovación metodológica destacable es el uso de gradientes de posición de prompt (prompt-position gradients) con alpha = 1, es decir, solo las posiciones del prompt contribuyen a la actualización de Adam.

Su relevancia es limitada y experimental: no presenta datos de benchmarks publicados, tiene 0 descargas y 0 likes, y la model card no incluye información sobre idiomas soportados, cuantizaciones ni licencia más allá de la heredada del modelo base (Apache 2.0). Es interesante principalmente como ejemplo de una técnica de ajuste selectivo sobre Qwen3-8B, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B); arquitectura exacta no disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles; el repo contiene pesos en safetensors (BF16 según la model card), sin ficheros GGUF ni cuantizaciones publicadas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (precisión de inferencia: BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-8B, un transformer de 8.190.735.360 parámetros. No se dispone de información ampliada sobre la arquitectura interna del modelo base (número de capas, dimensiones de atención, mecanismos exactos) en la model card proporcionada, por lo que cualquier detalle al respecto sería especulativo. El entrenamiento se estructura en dos fases: 100 pasos de Joint Adam sobre DeepMath-Hard y 50 pasos sobre Knights and Knaves, seguidos de 50 pasos de ajuste sobre MMOPD Finance, evaluado en FinQA.

La innovación técnica destacada es el uso de gradientes de posición de prompt (prompt-position gradients) con alpha = 1, lo que significa que solo las posiciones correspondientes al prompt contribuyen a la actualización de Adam, no las posiciones generadas. La tasa de aprendizaje fue de 1e-6 y la semilla de entrenamiento fue 42. No se especifican el número total de tokens de entrenamiento, la composición exacta de los datasets más allá de su nombre, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación en un modelo base de tipo causal LM.
- Razonamiento matemático, presumiblemente potenciado por el ajuste sobre DeepMath-Hard y Knights and Knaves.
- Soporte esperado de las capacidades del Qwen3-8B (razonamiento, código, matemáticas), aunque no se confirma explícitamente en la model card.
- Capacidades multimodales: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas aparecen como "no disponibles".
- Modo de pensamiento (etiquetas think): el modelo base Qwen3 las usa, pero en este fine-tune no se documenta si se conservan.

## Casos de uso

- Evaluación de técnicas de ajuste selectivo: este modelo sirve para investigar el efecto de los gradientes de posición de prompt sobre el rendimiento en razonamiento, comparando su comportamiento frente a Qwen3-8B original con los mismos prompts.
- Investigación en razonamiento matemático: el ajuste sobre DeepMath-Hard y Knights and Knaves permite evaluar si el entrenamiento con pocos pasos y tasa de aprendizaje baja mejora el desempeño en problemas matemáticos y de lógica.
- Análisis financiero experimental: el ajuste sobre MMOPD Finance (FinQA) apunta a tareas de question answering sobre documentos financieros, útil para investigar cómo afecta el ajuste continuado a tareas financieras.
- Replicación de experimentos de ajuste: al tener la semilla y la tasa de aprendizaje documentadas, permite reproducir el esquema de entrenamiento con el modelo base Qwen3-8B.
- Generación de texto con pesos BF16 para tests de inferencia a gran ancho de banda en GPU A100/H100 o similar.
- Comparación de líneas base: puede usarse como línea base experimental frente a otros fine-tunes del mismo Qwen3-8B para medir el impacto de cada dataset.
- No se recomienda para producción sin evaluación previa dado que no hay benchmarks ni datos de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 16-18 GB (los pesos ocupan 16.4 GB de repo, mayormente safetensors en BF16), lo que requiere al menos 24 GB de VRAM para caber con holgura en una RTX 4090 o A10G, o 2x 16 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S, A10G 24 GB o RTX 4090 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con BF16; no cabe en GPUs con 8-12 GB sin cuantización.
- Opciones de despliegue: el repositorio solo incluye safetensors; no se publican cuantizaciones GGUF ni se documenta compatibilidad con Ollama. La carga en `transformers` y despliegue en vLLM o TGI con BF16 debería ser viable siempre que se use el tokenizer del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gp-step50 | 8.190.735.360 | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B | 8.190.735.360 | No disponible en la información | Modelo base oficial; benchmarks públicos en su model card (no reproducidos aquí) | Apache 2.0 | Hugging Face (oficial) |
| Otros fine-tunes de Qwen3-8B | 8.190.735.360 | No disponible | No disponible | Variable según autor | Hugging Face |

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no se puede afirmar que el ajuste mejore el rendimiento del Qwen3-8B base; en modelos con pocos pasos y tasa de aprendizaje 1e-6, los cambios pueden ser marginales.
- Sesgos conocidos: heredados del modelo base Qwen3-8B; no se documentan sesgos adicionales introducidos por el ajuste.
- Riesgo de alucinación: no evaluado; al ser un ajuste de inferencia con escasos datos, puede mostrar inestabilidad en dominios no cubiertos.
- Limitaciones de contexto e idioma: no documentadas; se recomienda acudir a la model card del Qwen3-8B base para conocer el contexto y los idiomas efectivos.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, sin restricciones comerciales conocidas, siempre que se cumpla la atribución.
- Precisión de inferencia recomendada: BF16; se desaconseja FP32 por el tamaño de los pesos.
- Es una publicación experimental con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- La model card no documenta el proceso de alineación (RLHF/DPO) ni el tamaño de los datasets utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK50-FinQA-Gp-step50
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
