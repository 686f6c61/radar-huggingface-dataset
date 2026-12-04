# SusanHill/zils-mini-ex6

## Resumen

zils-mini-ex6 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario SusanHill bajo licencia Apache 2.0. El modelo se presenta como un "soup body" de la familia d3-mini, orientado específicamente a tareas de decisión: tool calling, razonamiento, análisis de matices afectivos (emoción, ironía, sarcasmo, sentimiento), inferencia sobre lenguaje natural y clasificación para recuperación de información. Con 4.539 millones de parámetros, se posiciona como un modelo compacto de propósito general con sesgo hacia tareas de clasificación y decisión estructurada.

La relevancia del modelo radica en su especialización: en lugar de competir en generación abierta, el autor lo ha entrenado sobre conjuntos de datos de train-split de benchmarks conocidos (Glaive para tool calling, SIQA, PIQA, CSQA, GSM8K y BIG-bench para razonamiento, MNLI, ANLI, RTE y STS-B para lenguaje, y 20 Newsgroups, Banking77, QNLI y CLINC para retrieval). Esto lo convierte en un candidato para pipelines de enrutamiento, clasificación y agentes ligeros donde el coste computacional es crítico.

Sin embargo, la información pública es muy limitada: no se especifican idiomas soportados, longitud de contexto, detalles de entrenamiento ni resultados de benchmarks. El repositorio tiene 25 descargas y 0 likes, lo que sugiere un modelo reciente y de nicho. La ficha se completa con los datos disponibles y se indica explícitamente "no disponible" donde falta información.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Qwen3.5-4B, con código personalizado `qwen3_5` y `custom_code`) |
| Parámetros totales | 4.539.265.536 (4,54 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; se desconoce si el autor publicó variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-4B, un transformer decoder-only de 4,54 mil millones de parámetros. El autor indica que se trata de un ajuste fino con LoRA sobre el "current d3-mini soup", es decir, una mezcla de modelos o checkpoints previos de la familia d3-mini. El entrenamiento se realizó sobre ítems de decisión del split de entrenamiento de varios benchmarks públicos: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y retrieval (20 Newsgroups, Banking77, QNLI, CLINC).

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. La etiqueta `custom_code` y la arquitectura `qwen3_5` indican que el modelo requiere cargar código personalizado desde el repositorio (probablemente `trust_remote_code=True` en Transformers). No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, entrenado explícitamente con GSM8K, BIG-bench, SIQA, PIQA y CSQA.
- Tool calling / function calling, con entrenamiento sobre el dataset Glaive.
- Clasificación y decisión sobre lenguaje natural: inferencia (MNLI, ANLI, RTE) y similitud semántica (STS-B).
- Análisis de matices afectivos: emoción, ironía, sarcasmo y sentimiento.
- Recuperación y enrutamiento: clasificación de intenciones y temas (20 Newsgroups, Banking77, QNLI, CLINC).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo puede clasificar la intención del usuario (Banking77, CLINC) y decidir qué herramienta o flujo activar, gracias a su entrenamiento específico en tool calling y clasificación.
- Clasificación de tickets de soporte: usar 20 Newsgroups y QNLI para etiquetar automáticamente consultas entrantes por tema y prioridad, con un coste de inferencia bajo al ser un modelo de 4,5B.
- Análisis de sentimiento y detección de sarcasmo en redes sociales: el ajuste sobre datasets de emoción, ironía y sarcasmo permite moderar comentarios o monitorizar reputación de marca.
- Verificación de consistencia en pipelines de datos: usar MNLI/ANLI/RTE para validar si una premisa implica una hipótesis, útil en sistemas de control de calidad de contenido generado.
- Agente ligero con tool calling: integrar el modelo en un bucle de agente que decida qué API invocar (Glaive) en entornos con recursos limitados, donde un modelo de 70B sería inviable.
- Evaluación de similitud semántica en motores de búsqueda: emplear STS-B para puntuar la relevancia entre consulta y documento en un sistema de recuperación.
- Razonamiento matemático básico en asistentes educativos: GSM8K proporciona capacidad para resolver problemas aritméticos de varios pasos, adecuado para tutores automáticos de primaria y secundaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9,1 GB (4,54B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB (si se generan pesos GGUF/AWQ, no confirmado por el autor).
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090/4080 (16-24 GB) para FP16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (8 bits), RTX 4060 Ti 16 GB (FP16 ajustado), RTX 4090 24 GB (FP16 con contexto largo).
- Opciones de despliegue: vLLM, TGI y llama.cpp (si se convierte a GGUF); Ollama si se publica una variante GGUF. Requiere `trust_remote_code=True` por el código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-ex6 | 4,54B | No disponible | Apache 2.0 | Hugging Face (25 descargas) | Ajuste LoRA especializado en decisión y tool calling |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin el ajuste de decisión |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa compacta con instrucciones y tool calling |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Contexto mucho mayor, licencia más restrictiva |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento de zils-mini-ex6 para comparar métricas objetivas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al entrenarse sobre benchmarks públicos, puede heredar sesgos de esos datasets (por ejemplo, 20 Newsgroups tiene sesgos temáticos históricos).
- Riesgo de alucinación: no evaluado; al ser un ajuste fino sobre datos de clasificación, la generación abierta puede degradarse respecto al modelo base.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados, lo que impide garantizar su uso en producción multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones; se recomienda revisar la licencia del base model.
- Requiere código personalizado (`custom_code`), lo que añade riesgo de seguridad y compatibilidad en despliegues; es necesario auditar el código del repositorio antes de usarlo en producción.
- El modelo tiene muy poca tracción (25 descargas, 0 likes) y no hay validación externa de su calidad; se recomienda evaluarlo en el dominio objetivo antes de adoptarlo.
- No se han publicado resultados de benchmarks, por lo que no se puede verificar su rendimiento real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-ex6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Glaive (tool calling): no disponible en la información proporcionada
- Paper de Qwen3.5: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
