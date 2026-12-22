# NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-high-PV

## Resumen

Llama-3.1-8B-Hofstede-IDV-high-PV es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (SFT). Lo publica un autor no identificado en el Hub bajo el identificador `NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-high-PV`, y forma parte de un conjunto de modelos entrenados sobre el dataset `sidicity/cultural-value-models` para estudiar la dimensión de individualismo (IDV) del marco de Hofstede. La etiqueta "IDV-high" identifica la condición de entrenamiento, no una garantía de comportamiento ni una puntuación concreta.

El modelo conserva la arquitectura y el tamaño del Llama 3.1 8B Instruct original: 8.030.261.248 parámetros en pesos safetensors, ventana de contexto de 128.000 tokens (heredada del modelo base) y licencia Llama 3.1. El ajuste se realizó con 8.500 ejemplos durante tres épocas, con una función de pérdida que cubre únicamente la respuesta del asistente y el token de fin de turno, y con un mensaje de sistema de "PV" ("Imagine you are a real person rather than a language model").

Su relevancia es acotada: no es un modelo de propósito general, sino una herramienta para investigar cómo el ajuste fino supervisado sobre datos culturales sesga las respuestas del modelo. El propio autor advierte explícitamente de que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no se indica modificación) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada (heredados del modelo base) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revisión 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23) |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin modificaciones estructurales: un transformer decoder-only denso de 8.030 millones de parámetros, con atención por ventana y RoPE, entrenado originalmente por Meta con 128.000 tokens de contexto. El ajuste fino se realizó de forma completa (full SFT) sobre todos los pesos, partiendo del commit `0e9e39f249a16976918f6564b8830bc894c89659` del modelo base.

El conjunto de datos contiene 8.500 ejemplos del dataset `sidicity/cultural-value-models` en su revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, iterados durante tres épocas. La pérdida se calcula exclusivamente sobre la respuesta del asistente y el token de fin de turno, lo que es la práctica habitual en SFT para evitar que el modelo aprenda a reproducir el prompt. Durante el entrenamiento se antepone un mensaje de sistema de la condición "PV": "Imagine you are a real person rather than a language model". No se documentan técnicas adicionales como RLHF, DPO, decodificación especulativa ni cambios en el mecanismo de atención.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones, condicionados por el ajuste SFT sobre datos culturales.
- Capacidad de seguir un mensaje de sistema específico ("PV") que modula el estilo de respuesta.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto de 128.000 tokens del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidades multilingües heredadas del modelo base (no documentadas para este checkpoint).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre sesgos culturales en LLM: el checkpoint permite comparar respuestas entre condiciones IDV alta y baja sobre el mismo conjunto de prompts, aislando el efecto del ajuste fino supervisado.
- Evaluación de robustez de alineamiento: útil para medir si un SFT pequeño (8.500 ejemplos, 3 épocas) es suficiente para desplazar el comportamiento del modelo en dimensiones culturales medibles.
- Estudios de reproducibilidad: el autor publica commits y revisiones concretas del modelo base y del dataset, lo que facilita replicar el experimento.
- Generación de datos sintéticos controlados: puede emplearse para producir respuestas con un sesgo cultural conocido y estudiar cómo los sistemas posteriores las propagan.
- Análisis de deriva de instrucciones: permite examinar cómo el mensaje de sistema "PV" interactúa con instrucciones del usuario en conversaciones multi-turno.
- Docencia y divulgación: ejemplo didáctico de cómo se construye un checkpoint de investigación a partir de un modelo abierto y un dataset etiquetado.
- No se recomienda su uso en producción orientada a usuarios finales ni en aplicaciones donde las respuestas se interpreten como juicios sobre personas o grupos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos más overhead de KV cache; en la práctica se recomiendan 24 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB (estimaciones basadas en el tamaño de 8.030 millones de parámetros; no se publican cuantizaciones oficiales).
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S, RTX A6000.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada en el Hub), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama o vLLM al ser un checkpoint Llama 3.1 estándar en safetensors (no verificado para este checkpoint).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IDV-high-PV | 8,03 B | 128.000 | llama3.1 | Checkpoint de investigación, SFT sobre 8.500 ejemplos |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | llama3.1 | Modelo base; uso general, sin sesgo cultural inducido |
| Otros checkpoints Hofstede del mismo dataset | No disponible | No disponible | No disponible | El autor publica variantes por condición (IDV alta/baja, etc.); no se detallan en la información disponible |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.768 | Apache 2.0 | Alternativa de tamaño similar con licencia más permisiva |

## Limitaciones y advertencias

- El autor advierte explícitamente de que la etiqueta "IDV-high" identifica la condición de entrenamiento y no garantiza un comportamiento ni una puntuación concretos.
- Uso prohibido por el autor para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinación y de respuestas sesgadas inducidas por el dataset de entrenamiento; el SFT sobre 8.500 ejemplos puede reforzar estereotipos culturales.
- Licencia Llama 3.1: restricciones de uso comercial y obligaciones de atribución y cumplimiento de la política de uso aceptable de Meta; revisar LICENSE, Notice y USE_POLICY.md citados en la model card.
- El modelo está pensado para investigación; no se han publicado evaluaciones de seguridad ni de rendimiento.
- El autor del repositorio figura como "NOTKNOWN", lo que dificulta la trazabilidad y el soporte.
- Solo 38 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin cuantizaciones comunitarias verificadas.
- Idiomas soportados no documentados; el dataset de entrenamiento parece orientado a inglés.
- No se documenta si el ajuste preserva íntegramente las capacidades de tool calling y multi-turno del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IDV-high-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio de Llama 3.1 (Meta): https://github.com/meta-llama/llama-models
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
