# Raven-Lab/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje compacto de 29,65 millones de parámetros desarrollado por Raven-Lab (con repo original en Sankar-2910) especializado en una tarea muy concreta: traducir jerga y abreviaturas de la generación Z a inglés estándar. Está construido sobre una arquitectura transformer decoder-only de estilo Llama, con 7 capas, dimensión oculta de 448 y una longitud de contexto de solo 384 tokens.

El modelo resuelve un problema acotado pero habitual en plataformas sociales y herramientas de moderación: interpretar expresiones informales como "WYD", "tbh", "omw" o "np" y reescribirlas en inglés natural conservando el sentido y la intención. Su tamaño lo hace apto para inferencia local y dispositivos con recursos limitados, con latencias por debajo de 50 ms en móvil según la demo del autor.

Es relevante porque demuestra que un modelo de ~30M parámetros puede cubrir una tarea de nicho con calidad razonable mediante fine-tuning específico, aunque su utilidad fuera de ese dominio es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parámetros totales | 29.653.568 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 7 |
| Dimensión oculta | 448 |
| Cabezas de atención | 7 |
| Cabezas KV | 7 |
| Tamaño intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizador | Byte-Level BPE personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | traducción de una sola vuelta de jerga |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con pesos de embedding de entrada y cabeza de salida separados (`tie_word_embeddings=False`). Con 7 capas y 448 de dimensión oculta, se trata de una configuración muy pequeña orientada a inferencia en local. El tokenizador es un BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, ajustado al dominio de jerga y abreviaturas.

El entrenamiento parte de un modelo base tipo Llama (referenciado mediante `arxiv:2302.13971`) y se ha afinado sobre el dataset `Sankar-2910/genz-to-english`. La versión 2 introdujo una etapa de fine-tuning continuado para mejorar abreviaturas comunes y slang contextual. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. El autor menciona una validación curada de 82 ejemplos con pérdida combinada que baja de 0,9301 a 0,3704 tras el fine-tuning, aunque advierte que ese conjunto es pequeño.

## Capacidades

- Traducción de jerga y abreviaturas de la generación Z a inglés estándar.
- Reescritura de mensajes informales breves (captions, mensajes de redes sociales).
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Procesamiento de texto en inglés únicamente.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- No es un asistente general: no cubre conversación abierta, código, matemáticas ni recuperación de conocimiento.

## Casos de uso

- Moderación de contenido en redes sociales: normalizar mensajes con jerga a inglés estándar antes de pasarlos por un clasificador de toxicidad o un filtro de spam, aprovechando el contexto de 384 tokens suficiente para mensajes cortos.
- Atención al cliente en canales sociales: reescribir mensajes informales de usuarios a inglés claro para que un agente humano o un sistema posterior los interprete sin ambigüedad.
- Preprocesado en pipelines de análisis de sentimiento: convertir abreviaturas y slang a texto estándar para mejorar la precisión de modelos de clasificación entrenados con inglés formal.
- Herramientas educativas para padres o docentes: explicar el significado de expresiones que aparecen en chats de adolescentes, mediante prompts de tipo pregunta sobre el significado.
- Etiquetado y curación de datasets: normalizar corpus de redes sociales antes de entrenar otros modelos, reduciendo variabilidad léxica.
- Aplicaciones móviles de traducción de bajo consumo: la demo del autor muestra inferencia en un móvil con 4 GB de RAM y latencia inferior a 50 ms, lo que permite integrarlo en apps nativas sin servidor.
- Investigación sobre modelos compactos: base para experimentos de fine-tuning en dominios acotados con recursos mínimos.

## Benchmarks y rendimiento

El autor publica dos evaluaciones: un benchmark manual por categorías y una evaluación sobre dataset retenido. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

Benchmark manual (tasa de aprobación por categoría):

| Categoría | Ejemplos | v1 | v3 (modelo actual) |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Párrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservación de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Slang | 34 | 91% | 88% |
| **Total categorías puntuadas** | — | **80,2%** | **92,4%** |

Dataset retenido:

| Métrica | v1 | v3 |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Slang residual en salida | 0,0% | 0,1% |
| Salidas tipo definición | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El propio autor advierte que el benchmark manual mide reglas específicas por categoría y no debe leerse como precisión universal de traducción. El exact match es estricto y penaliza paráfrasis válidas; el token F1 mide solapamiento léxico, no corrección semántica.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~120 MB de pesos (29,65M × 4 bytes), más overhead de activaciones; cabe holgadamente en cualquier GPU.
- En fp16/bf16: ~60 MB de pesos.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en GPUs consumer muy antiguas (GTX 1050, integradas) y en móviles con 4 GB de RAM según la demo del autor.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No hay pesos GGUF ni ONNX publicados, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia: 4,7 ms/prompt con batch 32 según el autor; <50 ms en móvil en la demo de v2.
- Throughput estimado: no disponible más allá de los datos de latencia anteriores.

## Comparativa con modelos similares

No hay modelos directamente comparables en el Hub para la tarea específica de traducción de jerga Gen Z a inglés. Como referencia de modelos compactos de propósito general:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65M | 384 | Traducción de jerga | Apache 2.0 |
| SmolLM-135M | 135M | 2.048 | Lenguaje general | Apache 2.0 |
| Qwen2.5-0.5B | 494M | 32.768 | Lenguaje general | Apache 2.0 |
| TinyLlama-1.1B | 1.100M | 2.048 | Lenguaje general | Apache 2.0 |

Los modelos generales tienen mayor contexto y cobertura, pero no están afinados para jerga; GenZ Translator es más pequeño y específico, con contexto muy corto.

## Limitaciones y advertencias

- Contexto muy limitado (384 tokens): no apto para conversaciones largas ni documentos extensos.
- Solo inglés: no traduce a otros idiomas ni procesa entradas multilingües.
- El exact match en dataset retenido es bajo (~14,5%), lo que indica variabilidad en las paráfrasis generadas.
- Limitaciones reconocidas por el autor: ortografías inusuales, caracteres repetidos, texto mezclado con otros idiomas, URLs y pérdida de detalles en la entrada.
- La jerga evoluciona rápido; el modelo puede quedar desactualizado frente a expresiones nuevas.
- Riesgo de alucinación en preguntas de significado fuera de su dominio de entrenamiento.
- No apto para código, matemáticas, razonamiento ni recuperación de conocimiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia.
- La evaluación se basa en benchmarks manuales del propio autor y un conjunto retenido pequeño; la generalización no está validada de forma independiente.
- El modelo está pensado para traducción de una sola vuelta; no mantiene estado conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Raven-Lab/genz-translator-v3
- Repo original del autor: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama: https://arxiv.org/abs/2302.13971
