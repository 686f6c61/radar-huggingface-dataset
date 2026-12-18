# salihyesil59/Kagan-Bilge-9B

## Resumen

Kagan-Bilge-9B es un modelo de lenguaje de 9.031.693.312 parámetros (aproximadamente 9B) desarrollado por el usuario salihyesil59, derivado mediante ajuste fino con LoRA sobre el modelo base BILGEM-AI/Bilge-9B-base. Se trata de un modelo de chat orientado a razonamiento, llamada a herramientas (tool calling) y uso en agentes, con especial énfasis en el idioma turco. Su característica diferencial es que el proceso de razonamiento interno se realiza siempre en turco (etiquetas think), mientras que la respuesta final se emite en el idioma del usuario (turco o inglés).

El modelo se entrenó en tres fases secuenciales sobre el mismo adaptador LoRA: SFT (25.887 conversaciones), RFT (rechazo de muestreo con 11.224 respuestas propias y 4.810 conversaciones SFT) y DPO. Emplea la arquitectura Qwen3 (según los tags del repositorio) y se distribuye en formato safetensors en bf16 (18,1 GB), con repositorios separados para el adaptador LoRA (PEFT) y cuantizaciones GGUF compatibles con llama.cpp, Ollama y LM Studio.

Es relevante ahora porque cubre un nicho poco atendido: modelos de razonamiento de tamaño medio (9B) con cadena de pensamiento nativa en turco y soporte de tool calling en formato Hermes/OpenAI, lo que facilita su integración en pipelines de agentes existentes. No obstante, es un modelo derivado independiente, no oficial de TÜBİTAK BİLGEM, y su licencia comunitaria impone restricciones que conviene revisar antes de usarlo comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del Hub; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors); GGUF en repositorio separado (niveles concretos no disponibles) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-license-1.0 (licencia "other") |
| Formato de pesos | safetensors (bf16); GGUF en repo separado |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Dataset de entrenamiento | salihyesil59/Qwen4-Turkce-Sentetik (sintético) y otros |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Tamano del repositorio | 18,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de la familia Qwen3, según los tags del repositorio y la librería transformers. No se dispone de detalles adicionales sobre número de capas, dimensión de atención o mecanismos específicos (atención lineal, decodificación especulativa, etc.) en la información proporcionada. El modelo base es BILGEM-AI/Bilge-9B-base.

El entrenamiento se realizó con LoRA (r=64, alpha=64, aplicado a todas las capas lineales) en tres fases secuenciales sobre el mismo adaptador: SFT con 25.887 conversaciones (1 epoch), RFT con rechazo de muestreo (11.224 respuestas propias más 4.810 conversaciones SFT, learning rate 5e-05) y DPO. En SFT, aproximadamente una cuarta parte de las conversaciones son preguntas en lengua extranjera, con respuesta en el idioma original y razonamiento en turco. La pérdida se calculó únicamente sobre la parte del asistente (razonamiento, respuesta y token de fin de texto). Se publicó un dataset sintético propio de 2.569 conversaciones (salihyesil59/Qwen4-Turkce-Sentetik) que cubre resultados de herramientas, respuestas de "no lo sé", skills, razonamiento corto y conversaciones multiturno. La fase RFT filtró respuestas por corrección, razonamiento íntegramente en turco, finalización limpia y idioma correcto, limitando la proporción de prompts resueltos siempre por el modelo.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento en turco (etiquetas think) y respuesta en el idioma del usuario (turco o inglés).
- Llamada a herramientas (tool calling) en formato Hermes/OpenAI: definiciones en `<tools>`, salida `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`, resultados en `<tool_response>` dentro del turno `<|tool|>`.
- Uso en agentes y razonamiento multi-paso mediante tool calling iterativo.
- Capacidades multilingües limitadas a turco e inglés.
- Conversación multiturno y seguimiento de instrucciones (datos de IFEval en turco).
- Matemáticas (datos de gsm8k-tr y tudum_matematik en entrenamiento).
- Generación de código (datos de tudum_kod e itu_jupyter en entrenamiento).
- Soporte parcial de Agent Skills (SKILL.md): el autor indica que no hay datos de entrenamiento específicos, solo unos pocos ejemplos, por lo que la habilidad depende del tool calling general.
- Compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multiturno con razonamiento interno en turco y respuesta en el idioma del cliente, adecuado para soporte en turco e inglés dentro de una misma plataforma.
- Agentes con tool calling en producción: al emitir bloques `<tool_call>` compatibles con el formato Hermes, `llama-server --jinja` los convierte en el campo `tool_calls` de la API OpenAI, permitiendo integrarlo en frameworks de agentes existentes sin adaptadores propios.
- Razonamiento matemático en turco: los datos de gsm8k-tr en las fases SFT y RFT lo hacen adecuado para asistentes educativos que resuelven problemas paso a paso y explican el razonamiento en turco.
- Generación de código asistida: con datos de código (tudum_kod, itu_jupyter) y tool calling, puede integrarse en asistentes de programación que consulten APIs o ejecuten herramientas.
- Seguimiento de instrucciones en turco: los datos de IFEval en turco permiten usarlo en tareas de formato estructurado y cumplimiento de restricciones en ese idioma.
- Chatbot multilingüe turco-inglés: responde en el idioma de la pregunta manteniendo el razonamiento en turco, útil para equipos que necesitan trazabilidad del razonamiento en turco aunque atiendan en inglés.
- Evaluación de modelos derivados: al publicarse el adaptador LoRA y el dataset sintético, sirve como referencia para estudiar ajuste fino con RFT y DPO en lenguas de recursos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente una medición interna sobre gsm8k-tr: con `presence_penalty` activado, las respuestas truncadas en preguntas difíciles pasaron del 65 % al 10 % y las respuestas correctas más que se duplicaron. No se proporcionan cifras absolutas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- Cuantizaciones GGUF (repositorio separado): permiten reducir la huella a rangos de 5-10 GB según el nivel, aunque los niveles concretos no están disponibles en la información proporcionada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado; GPUs consumer de 16 GB o menos solo con cuantización GGUF.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 8-16 GB mediante GGUF cuantizado.
- Opciones de despliegue: vLLM (`vllm serve salihyesil59/Kagan-Bilge-9B`, recomendado por el autor para razonamientos largos porque soporta `presence_penalty`), llama.cpp (`llama-server --jinja`), Ollama, LM Studio y transformers (`generate`, sin soporte de `presence_penalty`).
- Latencia y throughput estimados: no disponibles.
- Ajustes de muestreo recomendados por el autor: `temperature 0.8`, `top_p 0.95`, `presence_penalty 1.0`, `repetition_penalty 1.0`. En Ollama y LM Studio el valor por defecto de `repeat_penalty` puede ser 1.1 y debe bajarse manualmente a 1.0 para no romper el cierre del razonamiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales. Los modelos comparables de la misma categoría (9B, orientados a razonamiento y tool calling) serían Qwen3-8B (arquitectura base de la que deriva según los tags) y otros modelos de 8-9B con soporte de tool calling. No obstante, no se han proporcionado especificaciones verificadas de esos modelos en la información disponible, por lo que no se incluye tabla comparativa con cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kagan-Bilge-9B | ~9B | no disponible | bilge-community-license-1.0 | Hugging Face (repo principal, LoRA y GGUF) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado mayoritariamente con datos sintéticos en turco, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: sin datos de evaluación publicados; el autor menciona que el modelo puede entrar en bucles de razonamiento en preguntas difíciles si no se activa `presence_penalty`.
- Limitaciones de contexto e idioma: solo turco e inglés; la longitud de contexto no está documentada. El razonamiento siempre se produce en turco, lo que puede ser una limitación si se requiere razonamiento en otro idioma.
- Restricciones de licencia: licencia bilge-community-license-1.0 (enlace https://bilge.gov.tr/license); es una licencia "other" que debe revisarse antes de uso comercial. El modelo es un derivado independiente y no oficial de TÜBİTAK BİLGEM.
- Caveats para producción: usar `repetition_penalty` distinto de 1.0 puede impedir el cierre de las etiquetas think y corromper la respuesta; transformers `generate` no soporta `presence_penalty`, por lo que se recomienda vLLM o llama.cpp para razonamientos largos. El soporte de Agent Skills (SKILL.md) es limitado por falta de datos de entrenamiento específicos. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El modelo fue creado y actualizado el 2026-12-18, por lo que su ecosistema y documentación pueden ser inmaduros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salihyesil59/Kagan-Bilge-9B
- Adaptador LoRA: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-LoRA
- Cuantizaciones GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset sintético: https://huggingface.co/datasets/salihyesil59/Qwen4-Turkce-Sentetik
- Licencia: https://bilge.gov.tr/license
