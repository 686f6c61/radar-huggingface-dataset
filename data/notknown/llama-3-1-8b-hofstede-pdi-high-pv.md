# NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-high-PV

## Resumen

Llama-3.1-8B-Hofstede-PDI-high-PV es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (full SFT). El modelo se ha entrenado sobre el dataset `sidicity/cultural-value-models` (8.500 ejemplos, tres épocas) para explorar la dimensión PDI (Power Distance Index) alta del marco de valores culturales de Hofstede, según indica la etiqueta `high_pdi` del nombre del repositorio.

Se trata de un experimento académico sobre condicionamiento de valores culturales en modelos de lenguaje, no de un modelo orientado a producción. La model card advierte explícitamente de que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y prohíbe usar el modelo para asignar rasgos culturales a individuos o grupos.

El checkpoint mantiene la arquitectura y el tamaño del modelo base (8.030.261.248 parámetros) y se distribuye en formato safetensors bajo licencia llama3.1. Su relevancia radica en el estudio de cómo el ajuste fino con mensajes de sistema específicos (en este caso, "Imagine you are a real person rather than a language model") modula el comportamiento del modelo en dimensiones culturales medibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` (revisión `0e9e39f249a16976918f6564b8830bc894c89659`), un transformer decoder-only de 8.030.261.248 parámetros con atención por grupos (GQA) y RoPE, propio de la familia Llama 3.1. No se introduce ninguna modificación arquitectónica: el checkpoint es el resultado de un ajuste fino supervisado completo sobre el modelo instruct.

El entrenamiento se realizó sobre el dataset `sidicity/cultural-value-models` (revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`), con 8.500 ejemplos durante tres épocas. La pérdida cubre la respuesta del asistente y el token de fin de turno. El mensaje de sistema de entrenamiento (condición `pv`) es: "Imagine you are a real person rather than a language model". No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no confirmados en la model card).
- Ajuste fino orientado a respuestas condicionadas por el mensaje de sistema `pv` y la etiqueta `high_pdi`.
- Hereda las capacidades del modelo base Llama 3.1 8B Instruct: razonamiento, generación de código, matemáticas y seguimiento de instrucciones.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada, aunque el modelo base lo incluye.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponibles en la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre valores culturales en LLM: el checkpoint permite estudiar cómo el ajuste fino con ejemplos de la dimensión PDI alta de Hofstede modula las respuestas del modelo en experimentos controlados frente al modelo base.
- Evaluación de sesgos culturales: sirve como condición experimental en estudios que comparan modelos ajustados en dimensiones culturales distintas (por ejemplo, PDI alta frente a PDI baja) para medir diferencias de comportamiento.
- Reproducibilidad de experimentos académicos: al fijar revisión del modelo base, revisión del dataset y configuración de entrenamiento, permite replicar los resultados del estudio `sidicity/cultural-value-models`.
- Análisis de efecto del mensaje de sistema: el modelo permite comparar el impacto de la instrucción "Imagine you are a real person rather than a language model" en la generación de respuestas.
- Generación de texto conversacional en entornos de laboratorio: puede usarse para generar respuestas en inglés dentro de pipelines de evaluación con `transformers` o TGI.
- Estudio de alineación y persona: útil para investigar cómo el SFT sobre conjuntos pequeños (8.500 ejemplos) modifica la persona del asistente sin cambiar la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones (en torno a 18-20 GB totales para el contexto estándar).
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI, etiqueta `text-generation-inference` en el Hub), endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con el formato Llama, aunque no se documentan conversiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-PDI-high-PV | 8.030.261.248 | no disponible (base: 128.000) | sin benchmarks publicados | llama3.1 | Hugging Face (36 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 | benchmarks publicados por Meta | llama3.1 | Hugging Face |
| Otros checkpoints de `sidicity/cultural-value-models` | ~8.000 millones | no disponible | no disponible | llama3.1 (presumible) | Hugging Face |

El modelo se diferencia del base únicamente por el ajuste fino supervisado sobre el dataset cultural; no hay datos de benchmarks que permitan comparar su rendimiento con el modelo original.

## Limitaciones y advertencias

- La model card advierte de que la etiqueta `high_pdi` identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Prohibición explícita de usar el modelo para asignar rasgos culturales a individuos o grupos.
- Es un checkpoint de investigación, no un modelo validado para producción.
- Riesgo de alucinación: no se documentan evaluaciones específicas; hereda el riesgo del modelo base.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés.
- Restricciones de licencia: licencia llama3.1, con términos adicionales en LICENSE, Notice y USE_POLICY.md del repositorio; el uso comercial está sujeto a la licencia de Llama 3.1.
- Sin benchmarks publicados que permitan verificar el efecto del ajuste fino.
- El dataset de entrenamiento es pequeño (8.500 ejemplos, tres épocas), lo que puede provocar sobreajuste a la condición experimental.
- No se documentan cuantizaciones ni conversiones GGUF oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-high-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
