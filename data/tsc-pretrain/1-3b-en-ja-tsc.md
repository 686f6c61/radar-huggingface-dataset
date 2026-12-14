# TSC-pretrain/1.3B-en-ja-tsc

## Resumen

El modelo `TSC-pretrain/1.3B-en-ja-tsc` es un checkpoint de la serie TSC-pretrain 1.3B, publicado por el usuario TSC-pretrain en Hugging Face. Se trata de un modelo de generación de texto basado en la arquitectura Llama (`LlamaForCausalLM`) con 1.244.760.064 parámetros totales (incluyendo embeddings y cabeza de salida), 24 capas, vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens. El checkpoint corresponde al paso de entrenamiento 140.000 de la variante TSC para el par de idiomas inglés-japonés.

El modelo está pensado para tareas de generación de texto en inglés y japonés, y forma parte de un conjunto de experimentos que incluye variantes Baseline, TSC y No Prepend para distintos pares de idiomas (en-bn, en-hi, en-fr, en-ja, en-swh). La relevancia de este checkpoint es principalmente como material de investigación: el repositorio no incluye información sobre el dataset de entrenamiento, la licencia ni resultados de benchmarks, y presenta cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16 SafeTensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en, ja |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 32.000 |
| Tokenizer | Llama 2 |
| Paso de entrenamiento | 140.000 |

## Arquitectura y entrenamiento

El modelo emplea `LlamaForCausalLM`, una arquitectura transformer decoder-only estándar con 24 capas, 1.244.760.064 parámetros totales y un vocabulario de 32.000 tokens. Utiliza el tokenizer de Llama 2, compartido por todas las variantes de la serie TSC-pretrain 1.3B para los pares en-fr, en-ja y en-swh (los pares en-bn y en-hi emplean en cambio el tokenizer de Llama 3.2 con 128.256 tokens, con IDs de token distintos). El checkpoint publicado en la rama `main` corresponde al paso 140.000, y el repositorio ofrece etiquetas de revisión desde `iter_0010000` hasta `iter_0140000` en incrementos de 10.000.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas. El nombre "TSC" no se desarrolla en la model card, por lo que no es posible determinar a qué técnica concreta se refiere.

## Capacidades

- Generación de texto en inglés y japonés.
- Modelo de lenguaje causal estándar; no se documentan capacidades adicionales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- No se documenta comportamiento multilingüe más allá de inglés y japonés.

## Casos de uso

- Experimentación en investigación sobre entrenamiento bilingüe inglés-japonés: el checkpoint permite reproducir y comparar las variantes TSC, Baseline y No Prepend del mismo par de idiomas usando las revisiones `iter_0010000` a `iter_0140000`.
- Evaluación de la evolución del entrenamiento: al disponer de checkpoints intermedios cada 10.000 pasos, se puede analizar la curva de aprendizaje y el efecto de distintas estrategias de preentrenamiento.
- Generación de texto en japonés e inglés en entornos de prototipado: con 1.3B parámetros y contexto de 2.048 tokens puede ejecutarse en GPUs de consumo para pruebas de generación de texto acotada.
- Estudio del impacto del tokenizer: al compartir el tokenizer de Llama 2 con otras variantes de la serie, permite aislar el efecto del tokenizer frente a otros factores en experimentos controlados.
- Base para fine-tuning posterior en tareas específicas de japonés o inglés: el tamaño de 1.3B y el formato SafeTensors facilitan el ajuste con librerías estándar de transformers.
- Análisis de sesgos y comportamiento lingüístico en modelos bilingües de pequeño tamaño, comparando las salidas entre revisiones del mismo entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos (1.244.760.064 parámetros × 2 bytes), más memoria para activaciones y KV cache; en la práctica se recomienda al menos 6-8 GB de VRAM para contexto completo de 2.048 tokens.
- En cuantización de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits: aproximadamente 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para cuantización de 4-8 bits puede caber en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 8 GB o más en BF16, y en GPUs de gama media con cuantización.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque al ser un modelo Llama estándar en SafeTensors es probable que sea compatible con vLLM y con conversiones a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-ja-tsc | 1.244.760.064 | 2.048 | en, ja | no disponible | Hugging Face (0 descargas) |
| Llama 2 7B | 7.000 millones (aprox.) | 4.096 | en (principalmente) | Llama 2 Community License | Hugging Face (ampliamente disponible) |
| Llama 3.2 1B | 1.240 millones (aprox.) | 128.000 | multilingüe | Llama 3.2 Community License | Hugging Face (ampliamente disponible) |
| Modelos comparables de 1.3B bilingües en-ja | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a modelos de tamaño similar o de la misma familia de tokenizer, ya que no se dispone de información sobre el rendimiento del modelo TSC ni de alternativas específicas para el par inglés-japonés en el mismo rango de parámetros.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- Sin resultados de benchmarks: no hay evidencia publicada de la calidad del modelo en tareas estándar (MMLU, HumanEval, etc.).
- Contexto limitado a 2.048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo inglés y japonés; no se documenta soporte para otros idiomas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El tamaño del repositorio (34,9 GB) es muy superior al de los pesos en BF16 (aproximadamente 2,5 GB), lo que sugiere la presencia de múltiples revisiones o ficheros adicionales; debe verificarse qué contiene antes de descargarlo.
- Al ser un checkpoint de preentrenamiento (paso 140.000), es probable que no esté alineado para instrucciones ni conversación; no se documenta ningún proceso de RLHF o DPO.
- No se documenta el significado de "TSC" ni el dataset de entrenamiento, lo que dificulta evaluar sesgos y riesgos de alucinación.
- Riesgo de alucinación estándar en modelos de lenguaje de 1.3B sin alineación documentada.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-ja-tsc
- Revisiones del repositorio: https://huggingface.co/TSC-pretrain/1.3B-en-ja-tsc/tree/main
- Tokenizer Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizer Llama 3.2 (referencia para otros pares de la serie): https://huggingface.co/meta-llama/Llama-3.2-3B
