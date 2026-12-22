# NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-low-PV

## Resumen

Llama-3.1-8B-Hofstede-IVR-low-PV es un checkpoint de investigación obtenido mediante ajuste fino supervisado completo (SFT) a partir de `meta-llama/Llama-3.1-8B-Instruct`. Lo publica un autor no identificado en el Hub (`NOTKNOWN`) y forma parte de un conjunto de modelos culturales basados en las dimensiones de Hofstede, en concreto la dimensión IVR (indulgencia frente a restricción) en su variante "low" (restrained), con la condición de system prompt "PV" (persona virtual: "Imagine you are a real person rather than a language model").

El modelo tiene 8.030.261.248 parámetros (aproximadamente 8B) y hereda la arquitectura transformer densa de Llama 3.1, con una ventana de contexto de 128.000 tokens según las especificaciones de la familia base. Su relevancia es acotada: no es un modelo de propósito general, sino una herramienta de estudio para analizar cómo el ajuste fino con datos culturales y prompts de persona modifica el comportamiento del modelo en dominios de valores culturales.

El entrenamiento se realizó sobre 8.500 ejemplos del dataset `sidicity/cultural-value-models` durante tres épocas, con la pérdida calculada sobre la respuesta del asistente y el token de fin de turno. El autor advierte explícitamente de que la etiqueta identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y de que el modelo no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B-Instruct; no se indica modificación en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible en la model card (la familia base Llama 3.1 soporta 8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado completo del checkpoint `meta-llama/Llama-3.1-8B-Instruct` (revisión `0e9e39f249a16976918f6564b8830bc894c89659`). La arquitectura subyacente es la de Llama 3.1 8B: transformer decoder-only denso con atención agrupada por consultas (GQA), activación SwiGLU, normalización RMSNorm y RoPE, con 32 capas y una dimensión de modelo de 4.096. No se introducen cambios arquitectónicos ni mecanismos adicionales como decodificación especulativa o atención lineal.

El entrenamiento utilizó 8.500 ejemplos del dataset `sidicity/cultural-value-models` (revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`) durante tres épocas. La función de pérdida cubre únicamente la respuesta del asistente y el token de fin de turno, lo que es coherente con un SFT estándar de instrucciones. La condición experimental combina la dimensión IVR en nivel bajo (restrained) con un system prompt de persona virtual ("pv"): "Imagine you are a real person rather than a language model". No se documentan fases de RLHF, DPO ni otros métodos de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional en formato de chat, heredada de Llama 3.1-8B-Instruct.
- Razonamiento y comprensión de instrucciones en inglés y en los idiomas oficiales de Llama 3.1 (la model card no detalla capacidades específicas tras el ajuste).
- Capacidad de adopción de persona mediante el system prompt de persona virtual utilizado en el entrenamiento.
- Soporte de tool calling y function calling: heredado de la familia base, aunque no se verifica ni documenta en la model card.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas tras el ajuste.
- Capacidades multilingües: no disponibles en la model card; limitadas, en principio, a las de Llama 3.1.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Investigación sobre valores culturales: el modelo permite estudiar cómo el ajuste fino con datos etiquetados según la dimensión IVR de Hofstede modifica las respuestas del modelo en escenarios de indulgencia y restricción, comparando con el checkpoint base y con otras condiciones del mismo conjunto de experimentos.
- Evaluación de sesgos culturales en LLM: sirve como condición experimental controlada para medir la sensibilidad de un modelo a prompts de persona y a datos culturales, dentro de un protocolo de evaluación académica.
- Análisis de robustez frente a system prompts: al haberse entrenado con un system prompt de persona virtual concreto, permite estudiar cómo el modelo responde cuando ese prompt se mantiene, se modifica o se elimina.
- Estudio de dinámicas de persona en asistentes conversacionales: útil para investigar hasta qué punto instrucciones del tipo "actúa como una persona real" alteran el estilo, la longitud y el contenido de las respuestas.
- Reproducibilidad de experimentos de SFT: el checkpoint documenta revisiones exactas del modelo base y del dataset, lo que facilita reproducir o auditar el proceso de ajuste en un entorno de investigación.
- Benchmarking de métodos de ajuste cultural: puede emplearse como línea base en comparativas de técnicas de SFT, LoRA o DPO orientadas a modular rasgos culturales en modelos de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 18-20 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: alrededor de 8-9 GB de pesos.
- VRAM estimada con cuantización de 4 bits (GGUF Q4_K_M): alrededor de 5-6 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 con contexto moderado, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) mediante cuantización a 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.1, aunque el autor no publica pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IVR-low-PV | ~8B | 128.000 tokens (heredado) | Sin benchmarks publicados | llama3.1 | Hugging Face (30 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | ~8B | 128.000 tokens | Benchmarks públicos de Meta (MMLU, GSM8K, HumanEval, etc.) | llama3.1 | Hugging Face, ampliamente disponible |
| Otros checkpoints de `sidicity/cultural-value-models` | ~8B | 128.000 tokens (heredado) | Sin benchmarks publicados | llama3.1 | Hugging Face (según autor) |
| Modelos 8B de propósito general (p. ej. Qwen2.5-7B-Instruct, Mistral-7B-Instruct) | 7-8B | 32.000-128.000 tokens | Benchmarks públicos | Apache 2.0 / Apache 2.0 | Hugging Face |

La comparativa relevante es frente al checkpoint base: este modelo es una variante de investigación del mismo, sin mejoras documentadas de rendimiento general y con un propósito experimental acotado.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no debe usarse para asignar rasgos culturales a individuos o grupos.
- La etiqueta "IVR low" identifica la condición de entrenamiento y no garantiza un comportamiento ni una puntuación concretos; el efecto real del ajuste no está validado con benchmarks.
- Riesgo de alucinación: heredado de Llama 3.1-8B-Instruct; no se documenta mitigación adicional.
- Sesgos conocidos: el ajuste con datos culturales puede introducir o amplificar sesgos asociados a la dimensión IVR; no hay evaluación publicada de sesgos.
- Limitaciones de idioma: la model card no especifica idiomas; el dataset de entrenamiento parece estar orientado al inglés, lo que puede degradar el rendimiento multilingüe respecto al modelo base.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está sujeto a los términos de dicha licencia y a la política de uso aceptable (USE_POLICY.md), que el autor remite a consultar.
- Caveat para producción: es un checkpoint de investigación con 30 descargas y 0 likes, sin benchmarks ni validación externa; no es adecuado como modelo de producción sin evaluación propia.
- El entrenamiento se realizó con un system prompt específico; el comportamiento fuera de esa condición no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-low-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/USE_POLICY.md
