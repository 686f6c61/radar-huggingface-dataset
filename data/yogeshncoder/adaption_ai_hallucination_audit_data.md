# yogeshncoder/adaption_ai_hallucination_audit_data

## Resumen

`adaption_ai_hallucination_audit_data` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que deben fusionarse con el modelo base para su uso. Lo publica el usuario `yogeshncoder` y se ha generado con la plataforma AutoScientist de Adaption Labs mediante ajuste supervisado (SFT) sobre un dataset denominado `ai_hallucination_audit_data`.

El adaptador está orientado a tareas de auditoría de alucinaciones en el dominio tecnológico, que representa el 88% de los datos de entrenamiento. El resto del dataset se reparte en proporciones mínimas (1-3%) entre código, ciencia, gobernanza, matemáticas, medicina, educación y otros dominios. El volumen de datos es reducido: 632 filas en formato chat.

Su relevancia es limitada y muy específica: es un artefacto de experimentación más que un modelo de propósito general. El modelo base Qwen3.5-2B aporta la arquitectura y la ventana de contexto; el adaptador solo añade un ajuste fino de comportamiento. La licencia es "other" y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el base es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango 48, alpha 96 y dropout 0.05, aplicada sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj` y `gate_proj` del transformer Qwen3.5-2B. El entrenamiento se realizó con SFT en formato chat, 5 épocas, batch size máximo, learning rate 1e-4, scheduler coseno con 0.5 ciclos, warmup del 5% y weight decay de 0.01. Se desactivó `train_on_inputs`, de modo que la pérdida se calcula solo sobre las respuestas del asistente.

Los datos de entrenamiento son 632 filas adaptadas con una distribución de dominios muy desequilibrada hacia tecnología (88%). No se documenta el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el pipeline declarado es únicamente SFT. La innovación técnica es mínima: se trata de un ajuste fino estándar orquestado por la plataforma AutoScientist, que incluye 5 evaluaciones durante el entrenamiento.

## Capacidades

- Generación de texto en inglés heredada del modelo base Qwen3.5-2B.
- Ajuste específico para tareas de auditoría de alucinaciones en contenido tecnológico.
- Formato de conversación multi-turno (chat) en el entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de respuestas técnicas: el adaptador puede emplearse para revisar si una respuesta generada sobre un tema tecnológico contiene afirmaciones no sustentadas, dado que el 88% de su entrenamiento se centra en ese dominio.
- Detección de inconsistencias en documentación: integrado en un pipeline que compare afirmaciones de un texto técnico con una fuente de referencia, el ajuste fino puede ayudar a señalar discrepancias.
- Experimentación en investigación sobre alucinaciones: sirve como punto de partida para estudiar cómo el ajuste fino con pocos datos afecta a la tasa de alucinación de un modelo de 2B.
- Prototipado de asistentes de revisión de contenido: al ser un adaptador pequeño (repo de 0.2 GB), se puede cargar y fusionar rápidamente en entornos de desarrollo para pruebas de concepto.
- Evaluación comparativa de adaptadores: útil como referencia frente al modelo base para medir el efecto de un SFT de dominio específico.
- Filtrado previo en pipelines de generación aumentada: puede actuar como clasificador o revisor de borradores generados antes de su publicación en contextos técnicos.

## Benchmarks y rendimiento

El autor reporta únicamente una tasa de victoria frente al modelo base en el dominio de tecnología:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 44% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El 44% de victorias en tecnología indica que el adaptador no supera de forma consistente al modelo base en ese dominio.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.2 GB; el modelo base Qwen3.5-2B requiere aproximadamente 4 GB en FP16 y alrededor de 1.5-2 GB en cuantización de 4 bits.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; también en GPUs de 8 GB con cuantización.
- GPUs profesionales (A100, H100) no son necesarias para un modelo de 2B, salvo para despliegue de alto throughput.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload` para fusionar y acelerar inferencia), llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adaption_ai_hallucination_audit_data | LoRA sobre 2B | no disponible | other | safetensors (PEFT) | Adaptador de dominio, requiere base Qwen3.5-2B |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | safetensors | Modelo completo sin ajuste de dominio |
| Adaptadores LoRA genéricos para modelos de 2B | variable | no disponible | variable | safetensors | Comparación cualitativa; no hay datos de rendimiento publicados |

No se dispone de datos de rendimiento comparables con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar y fusionar el modelo base Qwen3.5-2B.
- Dataset de entrenamiento muy reducido (632 filas) y desequilibrado (88% tecnología), lo que limita la generalización fuera de ese dominio.
- La tasa de victoria frente al base en tecnología es del 44%, inferior al 50%, lo que sugiere que no mejora de forma fiable al modelo base.
- Riesgo de alucinación inherente al modelo base de 2B, que el adaptador no elimina.
- Solo se declara inglés; el rendimiento en castellano no está garantizado.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial.
- No hay información sobre sesgos, evaluación de seguridad ni robustez en producción.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yogeshncoder/adaption_ai_hallucination_audit_data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
