# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2

## Resumen

Amawta abstain-retrain-1.5b-r2 (repo `SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2`) es un adaptador PEFT entrenado con QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por SZL Holdings dentro de su línea de trabajo "Khipu" (linaje R2). El modelo se presenta como un adaptador orientado a un comportamiento de "abstención" (abstain) en el contexto de agentes gobernados ("governed-agent"), con la restricción explícita de ser "proposal-only" y "research-only". Es decir, está pensado para investigación interna y para producir propuestas, no para actuar de forma autónoma.

La relevancia de este artefacto es limitada y muy específica: no es un modelo de propósito general ni compite con los Qwen base, sino un experimento de ajuste fino sobre un modelo pequeño (1.500 millones de parámetros) para explorar patrones de abstención y gobernanza en agentes. La model card incluye metadatos internos del autor (doctrina v11-LOCKED, `publication_eligible: false`, `autonomy_eligible: false`) que indican que el propio autor no lo considera apto para publicación ni para uso autónomo.

Arquitectónicamente hereda todo del base: un transformer decoder-only de la familia Qwen2.5 de 1,5B parámetros, con contexto nativo de 32.768 tokens (según las especificaciones públicas de Qwen2.5-1.5B-Instruct). El adaptador en sí es un conjunto de pesos LoRA en safetensors, no un modelo completo fusionado, aunque la card menciona que existe una versión fusionada en fp16 generada como artefacto derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT/QLoRA) |
| Parametros totales | 1.543.714.304 (modelo base); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no confirmada explícitamente en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card; el adaptador se distribuye en safetensors. El base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) vía ecosistema, pero no se documentan aquí |
| Idiomas soportados | Inglés (`en` en YAML) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); existe un merge fp16 derivado según la card |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, RoPE, SwiGLU y normalización RMSNorm, típico de la familia Qwen2.5. El método de ajuste es QLoRA (cuantización de 4 bits del base durante el entrenamiento más adaptadores de bajo rango), según los tags `qlora` y `peft`. No se especifican en la información disponible el rango del adaptador, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

La model card incluye referencias a un "curriculum" y a recibos de entrenamiento (`training_receipt.json`, `merge_receipt.json`, `eval_verified_2026-09-13.json`), lo que sugiere un pipeline con verificación de evaluación y fusión del adaptador en fp16. También aparecen metadatos de gobernanza (`doctrine: v11-LOCKED`, `lean: 749/14/163`, `lambda: Conjecture 1 — advisory, never a theorem`) que apuntan a un marco de trabajo interno del autor más que a innovaciones técnicas de modelado. No se documentan innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base Qwen2.5-1.5B-Instruct.
- Comportamiento de "abstención" (abstain) entrenado específicamente: el adaptador está orientado a que el modelo se niegue a responder o produzca una propuesta en lugar de actuar, según la nomenclatura `abstain-retrain` y `proposal-only`.
- Uso como componente de "agente gobernado" (`governed-agent`): el modelo no está pensado para autonomía, sino para generar propuestas sujetas a revisión.
- Razonamiento básico y matemáticas elementales, limitados por el tamaño de 1,5B del base.
- Capacidad multilingüe limitada: el YAML declara únicamente inglés, aunque el base Qwen2.5 soporta más idiomas; el ajuste puede haber reducido esa cobertura.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo "thinking" específico en la información disponible.

## Casos de uso

- Investigación sobre abstención en LLM: el adaptador sirve para estudiar cómo un modelo pequeño aprende a rechazar peticiones o a marcar incertidumbre, comparando su comportamiento con el base sin ajustar en el mismo conjunto de prompts.
- Prototipado de agentes gobernados en entorno controlado: se puede integrar en un pipeline donde el modelo solo emite propuestas que un componente supervisor valida antes de ejecutar acciones, aprovechando la restricción `proposal-only`.
- Evaluación de pipelines QLoRA/PEFT: al ser un adaptador pequeño sobre un base conocido, es útil como caso de prueba para validar flujos de fusión, cuantización y despliegue con herramientas como PEFT y vLLM.
- Generación de texto asistida en inglés para tareas de baja criticidad: resúmenes cortos, respuestas conversacionales o borradores, siempre con revisión humana y sin uso en producción autónoma.
- Reproducción de experimentos de gobernanza: los recibos de entrenamiento y evaluación incluidos permiten replicar el ajuste y auditar el comportamiento de abstención en un entorno de investigación.
- Docencia y divulgación: ejemplo didáctico de cómo se entrena y publica un adaptador LoRA con metadatos de gobernanza, útil para explicar el ciclo de vida de un modelo ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia ficheros de evaluación (`eval_measured.json`, `eval_verified_2026-09-13.json`) pero no incluye sus puntuaciones en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,5B en fp16 requiere aproximadamente 3 GB de pesos; en 8 bits unos 1,5-2 GB; en 4 bits alrededor de 1-1,5 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base en fp16 o cuantizado. Para entrenamiento QLoRA basta con 8-12 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; llama.cpp u Ollama si se convierte el base fusionado a GGUF; vLLM o TGI para servir el base fusionado en fp16. El adaptador en sí requiere cargar el base y aplicar los pesos LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2 | 1,5B (base) + LoRA | 32.768 (heredado) | Apache 2.0 | Adaptador de investigación, solo inglés, proposal-only |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Base sin ajustar, multilingüe, uso general |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Base preentrenado, sin instrucciones |
| Adaptadores LoRA comunitarios sobre Qwen2.5-1.5B | Variable | 32.768 | Variable | Depende del autor; calidad y documentación muy dispares |

No se dispone de datos de rendimiento comparativo para el adaptador, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El propio autor marca el artefacto como `publication_eligible: false` y `autonomy_eligible: false`: no debe usarse en producción autónoma ni presentarse como resultado publicado.
- El ajuste está orientado a "abstención" y "proposal-only", lo que puede degradar la utilidad general del modelo frente al base en tareas conversacionales normales.
- Idioma limitado al inglés según el YAML; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a un modelo de 1,5B, agravado si el ajuste de abstención no está bien calibrado.
- Sesgos heredados del base Qwen2.5 y del dataset de ajuste, no documentados.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones internas del autor (`research-only`, `proposal-only`) deben respetarse como advertencia de idoneidad.
- No se documentan detalles del dataset, del rango LoRA ni de la evaluación, lo que dificulta la reproducibilidad y la auditoría externa.
- El repo incluye metadatos internos de gobernanza (doctrina, conjeturas) que no constituyen garantías técnicas.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub del autor: https://github.com/szl-holdings
- Recibo de evaluación medido: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_measured.json
- Recibo de evaluación verificado (2026-09-13): https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_verified_2026-09-13.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/training_receipt.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/merge_receipt.json
