# wayneworkman2012/peacebell-v1-291M

## Resumen

Peacebell v1 291M es un modelo de lenguaje causal decoder-only de 291 millones de parámetros, entrenado desde cero por el autor independiente wayneworkman2012. Está especializado en historia de la Segunda Guerra Mundial y diseñado para funcionar como asistente conversacional de dominio específico en inglés, con capacidad de responder preguntas "a libro cerrado" (closed-book) sin necesidad de recuperación externa de documentos.

El modelo se presenta como un small language model orientado a nichos históricos y militares, con un formato de chat basado en ChatML y un tokenizador SentencePiece con codificación posicional RoPE. Su relevancia radica en demostrar que un modelo de menos de 300 millones de parámetros puede especializarse en un dominio concreto mediante datos sintéticos y ajuste conversacional, ofreciendo una alternativa ligera y desplegable en hardware modesto frente a modelos generalistas mucho más grandes.

El acceso al repositorio está restringido (gated) y la licencia es una licencia personalizada denominada wcpult-1.0, por lo que su uso comercial requiere revisar las condiciones específicas antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT), con RoPE |
| Parametros totales | 291.464.986 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se indica GGUF publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | wcpult-1.0 (licencia personalizada, acceso gated) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo GPT con atención causal, codificación posicional rotatoria (RoPE) y tokenizador SentencePiece. Se entrenó desde cero (from-scratch), lo que implica que no parte de un checkpoint preentrenado de terceros, y utiliza el formato de conversación ChatML para las interacciones de chat. El repositorio incluye código personalizado (custom_code), por lo que la carga requiere confiar en la implementación del autor.

El entrenamiento se apoya en dos conjuntos de datos propios del autor: `wayneworkman2012/ww2-synthetic-corpus` y `wayneworkman2012/ww2-temporal-reasoning`, orientados a contenido histórico de la Segunda Guerra Mundial y razonamiento temporal sobre eventos bélicos. Además, se empleó `Anthropic/hh-rlhf` para el ajuste conversacional y de alineación. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni la existencia de fases específicas de RLHF o DPO más allá del uso de hh-rlhf.

## Capacidades

- Generación de texto en inglés con foco en historia de la Segunda Guerra Mundial.
- Respuesta a preguntas closed-book sobre eventos, fechas y contexto histórico-militar.
- Razonamiento temporal sobre cronologías de la Segunda Guerra Mundial (según el dataset de temporal reasoning).
- Conversación multi-turno en formato ChatML.
- Asistente de chat y chatbot de dominio específico.
- Capacidad multilingüe limitada al inglés.
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente educativo de historia: el modelo puede responder preguntas de estudiantes sobre la Segunda Guerra Mundial en formato conversacional, aprovechando su entrenamiento específico en el corpus histórico y su formato ChatML para mantener diálogos multi-turno.
- Chatbot de museo o exposición temporal: integrado en una aplicación web o kiosco, puede atender consultas de visitantes sobre eventos, fechas y contextos bélicos concretos sin depender de una base de datos externa.
- Generación de material divulgativo: útil para redactar borradores de fichas, resúmenes o cronologías históricas que luego un editor revisa, gracias a su especialización temática.
- Apoyo a razonamiento temporal histórico: el modelo puede resolver preguntas del tipo "¿qué ocurrió antes de X?" o "¿en qué año sucedió Y?", aprovechando el dataset de razonamiento temporal con el que fue entrenado.
- Prototipado de asistentes de nicho en hardware modesto: al tener 291M de parámetros, permite desplegar un chatbot especializado en GPU de consumo o incluso en CPU, ideal para demos y pruebas de concepto.
- Filtrado y clasificación de consultas históricas: puede usarse como primer eslabón en un pipeline de atención al usuario para detectar y responder consultas de temática bélica antes de escalar a un modelo mayor.
- Investigación sobre modelos pequeños especializados: sirve como referencia académica para estudiar cómo un modelo from-scratch de menos de 300M se comporta en un dominio cerrado frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6 GB solo para pesos (291M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 1-2 GB según longitud de contexto.
- En cuantización de 8 bits: aproximadamente 0,3 GB de pesos; en 4 bits: aproximadamente 0,15 GB de pesos (estimaciones teóricas, no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 sin problemas, aunque el hardware de gama alta está sobredimensionado para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con suficiente RAM.
- Opciones de despliegue: transformers (librería oficial del repo, con custom_code); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI al no publicarse pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peacebell v1 291M | 291M | No disponible | Historia Segunda Guerra Mundial | wcpult-1.0 (gated) | Hugging Face, acceso restringido |
| GPT-2 small | 124M | 1024 tokens | Generalista | MIT | Abierto |
| GPT-2 medium | 355M | 1024 tokens | Generalista | MIT | Abierto |
| SmolLM-360M | 360M | 2048 tokens (aprox.) | Generalista | Apache 2.0 | Abierto |
| TinyLlama-1.1B | 1.1B | 2048 tokens | Generalista | Apache 2.0 | Abierto |

Peacebell se diferencia de estos modelos por su especialización temática y su entrenamiento conversacional con ChatML, mientras que los comparables son generalistas y de licencias más permisivas. No hay datos de benchmarks que permitan comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Sesgos potenciales derivados del corpus sintético y de los datos históricos utilizados, que pueden reflejar perspectivas parciales sobre la Segunda Guerra Mundial.
- Riesgo de alucinación en fechas, nombres y eventos históricos, especialmente al tratarse de un modelo pequeño entrenado con datos sintéticos.
- Limitación de idioma: solo inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o documentos extensos.
- Licencia personalizada wcpult-1.0: es imprescindible revisar sus términos antes de cualquier uso comercial; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Uso de custom_code: la carga del modelo depende de código personalizado del autor, lo que introduce un riesgo de seguridad y mantenimiento en producción.
- Modelo de 291M parámetros: su capacidad de razonamiento complejo, matemáticas y código es limitada en comparación con modelos de mayor tamaño.
- No se publican cuantizaciones oficiales ni benchmarks, lo que dificulta evaluar su calidad real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/wayneworkman2012/peacebell-v1-291M
- Dataset corpus histórico: https://huggingface.co/datasets/wayneworkman2012/ww2-synthetic-corpus
- Dataset razonamiento temporal: https://huggingface.co/datasets/wayneworkman2012/ww2-temporal-reasoning
- Dataset de alineación: https://huggingface.co/datasets/Anthropic/hh-rlhf
