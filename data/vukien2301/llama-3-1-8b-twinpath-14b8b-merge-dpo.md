# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-dpo

## Resumen

Llama-3.1-8B-twinpath-14b8b-merge-dpo es un checkpoint de la fase de optimización por preferencias (DPO) de una ejecución TwinPath que transfiere conocimiento desde un profesor Qwen2.5-14B-Instruct hacia un estudiante de 8.000 millones de parámetros basado en Llama 3.1, en concreto el modelo xsample/Llama-3.1-MIG-Tulu-3-8B-SFT. El objetivo es destilar capacidades del profesor de 14B a un alumno de 8B mediante destilación de conocimiento con tokenizadores distintos (cross-tokenizer), seguida de un ajuste DPO sobre prompts de preferencia de HuggingFaceH4/ultrafeedback_binarized.

El modelo lo publica el usuario vukien2301 en Hugging Face y se distribuye en bfloat16 con tokenizador incluido, listo para transformers y TGI. Su relevancia radica en el enfoque metodológico: combinar destilación entre tokenizadores no compatibles con una ejecución reproducible (semilla 0, fichero training.json con la pérdida de cada actualización) sobre un alumno compacto de 8B, lo que permite estudiar hasta qué punto un modelo de 8B puede aproximarse a uno de 14B en tareas conversacionales sin aumentar el coste de inferencia.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la ficha no declara licencia propia, remitiendo a la licencia del modelo base y de Meta Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste DPO sobre modelo SFT |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la arquitectura Llama 3.1 soporta hasta 131.072 tokens; el autor no lo declara) |
| Tipos de cuantizacion | no se publican versiones cuantizadas; los pesos se ofrecen en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha; sujeta a la licencia del modelo base xsample/Llama-3.1-MIG-Tulu-3-8B-SFT y a la de Meta Llama |
| Formato de pesos | safetensors (bfloat16) + tokenizador |

## Arquitectura y entrenamiento

El modelo parte de xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (revisión 0deaf1b0b334), un ajuste SFT de Llama 3.1 8B. Sobre ese estudiante se ejecuta un proceso TwinPath que utiliza como profesor Qwen/Qwen2.5-14B-Instruct (revisión cf98f3b3bbb4) y aplica destilación de conocimiento entre tokenizadores distintos, es decir, el profesor y el alumno no comparten vocabulario ni reglas de tokenización. La ejecución se denomina 14b8b-merge, con semilla de entrenamiento 0.

Este checkpoint concreto corresponde a la fase dpo: se optimiza con prompts de preferencia procedentes de HuggingFaceH4/ultrafeedback_binarized y con la tasa de aprendizaje seleccionada para DPO según los prompts de desarrollo. El repositorio incluye un fichero training.json con la configuración de entrenamiento y la pérdida de cada actualización, lo que facilita la reproducibilidad y el análisis de la convergencia. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición completa del dataset ni la existencia de RLHF adicional.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, otros idiomas de Llama 3.1, aunque no se declara la lista de idiomas soportados.
- Razonamiento de múltiples pasos y respuesta a instrucciones, heredados del ajuste SFT Tulu 3 y reforzados con DPO sobre preferencias.
- Mejora esperada en calidad de respuestas preferidas (utilidad y seguridad) gracias al ajuste DPO, sin necesidad de un modelo de recompensa explícito.
- Integración con la pila Transformers y text-generation-inference (etiqueta endpoints_compatible).
- Capacidad de destilación: al estar entrenado como alumno de Qwen2.5-14B, está orientado a replicar el estilo y la calidad del profesor en un modelo más pequeño.
- Tool calling, agentes, modo de razonamiento explícito o visión: no disponible en la información proporcionada (no se documentan capacidades específicas de este tipo).

## Casos de uso

- Investigación en destilación de conocimiento entre tokenizadores: el checkpoint permite reproducir y evaluar la fase DPO de un pipeline TwinPath y comparar la calidad del alumno de 8B frente al profesor Qwen2.5-14B.
- Experimentos de alineación con DPO: el repositorio incluye training.json con la pérdida por actualización, útil para estudiar la dinámica de entrenamiento con preference prompts de ultrafeedback.
- Evaluación de modelos compactos en producción: al tener 8B parámetros en bfloat16, se puede desplegar en una GPU de 24 GB para pruebas de conversación y comparar coste frente a un 14B.
- Generación de respuestas conversacionales en entornos de bajos recursos: su tamaño permite servicio en GPUs consumer si se cuantiza a 4 u 8 bits, aunque el autor no publica cuantizaciones listas.
- Base para ajustes posteriores: se puede usar como punto de partida para SFT o DPO específicos de dominio, ya que conserva el tokenizador y la arquitectura Llama 3.1.
- Investigación sobre metodologías TwinPath: reproducción de la ejecución 14b8b-merge con semilla 0 para validar resultados de transferencia de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB (estimaciones generales para un modelo de 8B; el autor no publica cuantizaciones oficiales).
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para producción; RTX 4090 (24 GB) permite inferencia en bfloat16 con contexto corto y claramente en 4/8 bits.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) en bfloat16 con longitud de contexto reducida, y en tarjetas de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (código incluido en la model card), text-generation-inference (etiqueta endpoints_compatible) y llama.cpp/Ollama/vLLM previa conversión a GGUF o cuantización, aunque no se publican versiones oficiales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-twinpath-14b8b-merge-dpo | 8,03B | no disponible (base Llama 3.1: 131.072) | sujeta a la del modelo base y Meta Llama | Hugging Face, 0 descargas, safetensors bfloat16 |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (modelo base) | 8B | no disponible | no disponible | Hugging Face |
| Qwen2.5-14B-Instruct (profesor) | 14B | 131.072 en versiones 2.5 de contexto largo | Apache 2.0 (según el autor de Qwen) | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada en la ficha: el uso comercial está condicionado por la licencia del modelo base y de Meta Llama, que debe verificarse antes de desplegar.
- Sesgos: no documentados por el autor; al derivar de Llama 3.1 y entrenarse con DPO sobre ultrafeedback, puede heredar sesgos de ambos.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados.
- Idiomas: no se declara lista de idiomas soportados; el entrenamiento con ultrafeedback es mayoritariamente en inglés.
- Contexto: el autor no indica la longitud de contexto efectiva tras el ajuste; conviene validar antes de usos con ventanas largas.
- Reproducibilidad limitada: solo se indica una semilla (0) y la pérdida por actualización en training.json; no se publican hiperparámetros completos en la ficha.
- Estado del repositorio: 0 descargas y 0 likes; no hay evidencia comunitaria de uso en producción.
- Cuantizaciones: no se ofrecen versiones GGUF o AWQ listas; el usuario debe generarlas para despliegues ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-dpo
- Modelo base: https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Profesor: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
