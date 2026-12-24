# Neurobrix/TinyLlama-1.1B-Chat-v1.0-nbx

## Resumen
TinyLlama-1.1B-Chat-v1.0-nbx es una conversión al formato propietario nbx de Neurobrix del modelo TinyLlama-1.1B-Chat-v1.0, un LLM de 1.100 millones de parámetros orientado a generación de texto e inferencia conversacional. La librería neurobrix y sus kernels Triton indican que el objetivo de la conversión es habilitar inferencia local en GPU con eficiencia de memoria y rendimiento, manteniendo la licencia Apache 2.0 del modelo base.

El modelo conserva la arquitectura Transformer decodificador de TinyLlama, con ventana de contexto de 2048 tokens y un vocabulario SentencePiece de 32.000 tokens. El modelo base fue entrenado sobre 3 billones de tokens —un tamaño notable para 1.1B parámetros— y ajustado para chat con RLHF y DPO. El repo, de 8,8 GB, contiene pesos en formato nbx, no en safetensors ni GGUF, por lo que su uso requiere la librería neurobrix.

Es relevante para desarrolladores que trabajan con modelos pequeños de bajo coste computacional en entornos locales, especialmente si ya invierten en el stack de Neurobrix/Triton. La descarga está restringida (gated): requiere aceptar condiciones en Hugging Face. No se han publicado datos de benchmarks ni información detallada de la conversión nbx en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (según modelo base) |
| Parametros totales | 1.100 millones (base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | principalmente inglés (no especificado en el repo; idiomas: no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | nbx (propietario Neurobrix); no safetensors ni GGUF |

## Arquitectura y entrenamiento
TinyLlama-1.1B-Chat-v1.0-nbx hereda la arquitectura del modelo base: un Transformer decodificador con 22 capas, 64 cabezas de atención, dimensión oculta 2048, RMSNorm y RoPE, con ventana de contexto de 2048 tokens. El modelo base se preentrenó sobre 3 billones de tokens de texto mayoritariamente en inglés, y posteriormente se aplicó un ajuste de chat (SFT) seguido de optimización por RLHF y DPO para alinear las respuestas.

La variante nbx está destinada a ejecutarse mediante la librería neurobrix con kernels Triton, orientados a inferencia local. No se detallan en la información disponible la composición exacta del dataset, el número de tokens del ajuste de chat ni los cambios técnicos de la conversión (por ejemplo, modificación de operadores o fusión de kernels). Tampoco se especifica si soporta decodificación especulativa u otras optimizaciones.

## Capacidades
- Generación de texto conversacional multi-turno
- Razonamiento básico y matemáticas sencillas (limitado por el tamaño del modelo)
- Generación de código a nivel introductorio
- Comprensión y generación principalmente en inglés
- No hay soporte documentado de tool calling, function calling ni modo thinking
- No ofrece visión ni audio
- Adecuado para agentes simples por su pequeño tamaño, pero sin herramientas oficiales de orquestación

## Casos de uso
- Chatbot local en embebidos o dispositivos de borde: el modelo cabe en GPU consumer y puede ejecutar conversaciones cortas (contexto 2048) sin depender de servicios en la nube.
- Experimentación con kernels Triton: sirve para validar y benchmarkear la pila neurobrix en un modelo pequeño y ampliamente conocido.
- Prototipado de asistentes de bajo coste: respuestas rápidas para tareas de resumen o generación de plantillas con presupuesto computacional mínimo.
- Clasificación y extracción de información en inglés: prompts de clasificación de texto o etiquetado en pipelines locales.
- Entorno educativo: modelo de 1.1B para estudiar arquitecturas Transformer y el efecto del RLHF/DPO en el chat.
- Generación de borradores de texto corto: correos, descripciones o respuestas FAQ en inglés con validación humana posterior.
- Inferencia offline: despliegue en estaciones de trabajo sin conectividad, gracias a la licencia Apache 2.0 y al formato local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia de 1.1B parámetros en fp16: en torno a 2,2 GB de pesos más overhead (KM, activaciones), aproximadamente 3-4 GB de VRAM.
- Cuantización a 8 bits (~1,2 GB) o 4 bits (~0,7 GB) no está documentada para el formato nbx; sería necesario convertir o usar la librería específica.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, y en GPUs de datacenter como A100 o H100 sin aprovechamiento completo.
- Despliegue: librería neurobrix (requerida); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles. La inferencia local con kernels Triton suele ser de decenas de tokens por segundo en GPU consumer, pero sin datos publicados no se puede confirmar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-nbx | 1.1B | 2048 | Apache 2.0 | nbx | Gated, requiere neurobrix |
| TinyLlama-1.1B-Chat-v1.0 | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Abierto |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K | Apache 2.0 | safetensors, GGUF | Abierto |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 | safetensors, GGUF | Abierto (con licencia) |

La principal diferencia de la variante nbx respecto al TinyLlama original es el formato y la dependencia de la librería neurobrix. Frente a Qwen2.5-1.5B o Llama-3.2-1B, TinyLlama ofrece menor contexto y probablemente menor rendimiento en benchmarks, pero un consumo de recursos más bajo y una licencia permisiva.

## Limitaciones y advertencias
- Sesgos conocidos del modelo base: entrenado mayoritariamente en inglés, puede presentar sesgos de género, culturales y de dominio.
- Riesgo de alucinación: con 1.1B parámetros, la tendencia a inventar hechos o detalles es alta; requiere verificación humana en producción.
- Idioma: no hay soporte garantizado de español ni otros idiomas; el uso multilingüe será limitado y propenso a errores.
- Licencia Apache 2.0 permite uso comercial, pero el acceso al repo está restringido y requiere aceptar condiciones en Hugging Face.
- Formato propietario nbx: no funciona con ecosistemas estándar como vLLM, llama.cpp, Ollama o Transformers sin la librería neurobrix.
- Falta de documentación sobre cuantizaciones, idiomas y benchmarks; esta variante no está validada de forma pública.
- Contexto 2048: insuficiente para documentos largos y conversaciones extensas; requiere técnicas de truncado o recuperación externa.

## Enlaces
- https://huggingface.co/Neurobrix/TinyLlama-1.1B-Chat-v1.0-nbx
- https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio de la librería neurobrix: no disponible en la información proporcionada
- Paper de TinyLlama: no disponible en la información proporcionada
