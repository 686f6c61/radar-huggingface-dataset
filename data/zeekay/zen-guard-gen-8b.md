# zeekay/zen-guard-gen-8b

## Resumen

`zeekay/zen-guard-gen-8b` es un fork de investigación personal (edición de Zach Kelling, zeekay) del modelo canónico `zenlm/zen-guard-gen-8b`, un modelo generativo de 8.190.735.360 parámetros orientado a seguridad de contenido y guardrails de política (content moderation / policy guardrail). Forma parte de la colección Zen Guard de Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)).

El modelo se distribuye con pesos en safetensors bajo licencia Apache-2.0, se ejecuta con la librería `transformers` y está etiquetado para la tarea `text-generation`. Su relevancia radica en que ofrece un guardrail generativo abierto y con licencia permisiva, utilizable para filtrar, clasificar y razonar sobre contenido dañino o contrario a políticas, con la ventaja de poder desplegarse en infraestructura propia sin restricciones comerciales de licencia.

Los metadatos del Hub indican únicamente inglés como idioma soportado y no publican detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. El repositorio ocupa 16,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta `qwen3` y el pipeline `text-generation` sugieren una familia transformer tipo Qwen3; no confirmado en la model card) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones tipo GGUF/INT8 no documentadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, el número de capas, las dimensiones ocultas ni los mecanismos de atención empleados. Las etiquetas del Hub incluyen `qwen3`, lo que apunta a una base de la familia Qwen3, y el modelo se declara como `finetune` del modelo base `zenlm/zen-guard-gen-8b` (relación `base_model_relation: finetune`). No se especifica si incorpora atención lineal, decodificación especulativa u otras innovaciones.

Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset (contenido malicioso, prompts adversarios, datos multilingües, etc.) ni el uso de fases de alineación como RLHF, DPO o RL. La información disponible se limita a la función declarada del modelo: generación de texto orientada a guardrails y moderación de contenido, y es ejecutable vía `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`.

## Capacidades

- Generación de texto para análisis y clasificación de contenido de seguridad y política.
- Evaluación de prompts y respuestas como guardrail (detección de contenido dañino o no conforme a política).
- Tarea de moderación de contenido (`moderation`, `guardrail`, `safety` según etiquetas).
- Generación conversacional orientada a interacción multi-turno (etiqueta `conversational`).
- Compatible con `text-generation-inference` y con `endpoints_compatible` según metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Filtrado de prompts de entrada en una API de chat: el modelo puede clasificar y rechazar peticiones que incumplan la política antes de llegar al modelo principal, reduciendo exposición a contenido dañino en producción.
- Moderación de salidas generadas: revisión posterior a la respuesta de un LLM para detectar contenido dañino, abusivo o no conforme, con capacidad generativa para razonar la decisión.
- Guardrail en pipelines de agentes autónomos: validación de acciones y mensajes intermedios en flujos multi-paso, con la flexibilidad de un modelo generativo y licencia Apache-2.0.
- Cumplimiento y auditoría de contenido: generación de explicaciones y etiquetas de clasificación para revisión humana en sistemas de revisión de contenido en foros o plataformas UGC.
- Investigación en seguridad de LLM: uso como baseline abierto para estudiar jailbreaks, red-teaming y robustez de guardrails generativos con pesos propios.
- Filtrado previo en pipelines de RAG o generación documental: descarte de contenido sensible antes de indexar o de responder, sin costes de licencia comercial restringida.
- Despliegue self-hosted para organizaciones reguladas: ejecución local en infraestructura propia al no depender de APIs externas y contar con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Tampoco se reportan evaluaciones específicas de guardrails como tasas de falsos positivos, precisión en detección de contenido dañino o robustez frente a jailbreaks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo de pesos (el repo pesa 16,4 GB), lo que implica GPUs con ≥24 GB de VRAM para margen de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits (INT8/FP8): en torno a 8-9 GB de pesos, más activaciones; viable en GPUs de 16-24 GB.
- VRAM estimada en cuantización de 4 bits (NTQ/GPTQ/AWQ o GGUF Q4): en torno a 4-5 GB de pesos; viable en GPUs consumer de 8-12 GB con contexto moderado.
- GPUs recomendadas: A100 (40/80 GB) o H100 (80 GB) para serving a escala con contexto largo y throughput alto; RTX 4090 (24 GB) viable en BF16 con contexto limitado o en cuantizaciones INT8/INT4.
- Compatibilidad con GPU consumer: sí, en cuantizaciones de 8 o 4 bits cabe en tarjetas como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB; en BF16 completo requiere ~24 GB o más.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta explícita), y cuantizaciones compatibles con llama.cpp/Ollama si se generan formatos GGUF (no provistos en el repo). También es `endpoints_compatible` según metadatos.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad | Fuente |
|---|---|---|---|---|---|---|
| zeekay/zen-guard-gen-8b | 8.190.735.360 | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face Hub | disponible |
| zenlm/zen-guard-gen-8b (base) | no disponible en la ficha | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face Hub | modelo base referenciado |
| Otros guardrails abiertos de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible | no se proporcionan comparables en la información |

No se proporcionan en la información disponible modelos comparables adicionales; la comparativa se limita al modelo base y al fork. Conviene señalar que los guardrails generativos de 8B suelen ser pesados frente a clasificadores dedicados más pequeños (p. ej., familias de clasificación de seguridad de 0,5-2B), pero no se ofrecen datos cuantitativos para esta comparación en la documentación disponible.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés (`en`); no hay evidencia de soporte multilingüe, lo que limita su uso en contenido en castellano u otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos; al ser un guardrail entrenado sobre políticas, puede heredar sesgos culturales y de criterio de moderación del dataset de entrenamiento, no especificado.
- Riesgo de alucinación: como modelo generativo, puede producir razones o etiquetas inconsistentes; se recomienda supervisión y validación en producción.
- Robustez frente a ataques: no se reportan tasas de éxito contra jailbreaks o evasion adversarial.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución con atribución; conviene revisar `LICENSE` y `NOTICE` del repo por requisitos de atribución.
- Es un fork personal de investigación (`zeekay`) de `zenlm/zen-guard-gen-8b`; puede no seguir el ritmo del modelo base ni recibir mantenimiento.
- El repositorio no tiene descargas ni likes al consultarse; no hay evidencia comunitaria de uso o validación independiente.
- No se dispone de información sobre longitud de contexto, formato de prompt recomendado ni telemetría o evaluaciones; es necesario validar la calidad del guardrail antes de producción.

## Enlaces

- Hugging Face (fork): https://huggingface.co/zeekay/zen-guard-gen-8b
- Modelo base en el Hub: https://huggingface.co/zenlm/zen-guard-gen-8b
- Colección Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Autor del fork (Zach Kelling): https://zeekay.io · https://blog.zeekay.io
