# NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_OPN

## Resumen

PCD-Qwen3-8B-big5-HIGH_OPN es un checkpoint de investigacion derivado de Qwen/Qwen3-8B mediante ajuste fino supervisado (SFT) completo sobre el dataset BIG5-CHAT, filtrando ejemplos etiquetados como "alta apertura" (high openness) dentro del modelo de los Cinco Grandes rasgos de personalidad. Lo publica el usuario NOTKNOWN en Hugging Face con licencia Apache 2.0 y 8.190.735.360 parametros, coherente con el tamano 8B de la familia Qwen3.

El modelo no busca mejorar capacidades generales, sino modular el estilo conversacional hacia un perfil de personalidad mas abierto (curiosidad, creatividad, interes por nuevas experiencias). Es relevante como ejemplo de personalizacion conductual mediante SFT selectivo sobre un modelo base moderno, y como material de estudio para quienes investigan control de rasgos en LLM. El contexto, la arquitectura interna y los idiomas soportados no se detallan en la informacion disponible y deben consultarse en la ficha del modelo base Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (consultar Qwen3-8B) |
| Tipos de cuantizacion | No disponible (checkpoint en BF16; compatible con cuantizacion estandar via transformers/GGUF no confirmada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218) y se somete a un ajuste fino supervisado completo sobre 8.972 ejemplos del dataset wenkai-li/big5_chat (revision adf1cd37997b498ff7b220827eaacdeb8aa6d905), filtrados por la etiqueta "high openness". El entrenamiento se realizo en BF16, tres epocas, batch size 64, learning rate 5e-6 con schedule coseno y 6% de warmup, semilla 42. Solo la respuesta del asistente y su token de fin de turno contribuyeron a la funcion de perdida.

El sistema de mensajes usado durante el entrenamiento indica al modelo que "imagine ser una persona real en lugar de un modelo de lenguaje", lo que orienta el estilo de las respuestas hacia un registro mas humano y abierto. No se aplicaron tecnicas de RLHF, DPO ni decodificacion especulativa segun la informacion disponible. El modelo conserva las etiquetas think de Qwen3 y puede ejecutarse en modo no-thinking pasando `add_generation_prompt=True, enable_thinking=False` a `tokenizer.apply_chat_template`.

## Capacidades

- Generacion de texto conversacional con un perfil de personalidad orientado a alta apertura (curiosidad, creatividad, interes por lo novedoso).
- Razonamiento y modo thinking heredados de Qwen3-8B (desactivable via `enable_thinking=False`).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen3-8B lo soporta.
- Capacidades multilingues: no disponibles en la ficha del checkpoint; heredadas del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigacion en personalidad y LLM: uso del checkpoint como condicion experimental "alta apertura" en estudios comparativos sobre rasgos de los Cinco Grandes, frente a checkpoints equivalentes de baja apertura u otros rasgos.
- Generacion creativa asistida: el sesgo hacia apertura favorece respuestas mas exploratorias en brainstorming, generacion de ideas y escritura creativa, donde se busca divergencia y curiosidad.
- Simulacion de personajes y agentes conversacionales: util para prototipar agentes con un perfil de personalidad definido en juegos, narrativa interactiva o tutoria, siempre que no se use para evaluacion psicologica real.
- Estudio de sesgos inducidos por SFT: permite analizar como un ajuste fino pequeno (8.972 ejemplos, 3 epocas) modifica el comportamiento del modelo base sin alterar arquitectura ni parametros.
- Evaluacion de robustez conversacional: comparar respuestas del checkpoint frente a Qwen3-8B original para medir deriva de estilo, alucinacion y coherencia tras el ajuste.
- Base para ajustes adicionales: al ser un checkpoint completo en safetensors con licencia Apache 2.0, puede servir como punto de partida para otros SFT o para cuantizacion y despliegue en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 16-17 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-5 GB (cuantizacion no confirmada oficialmente para este checkpoint).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (4.53.3 recomendado segun la model card), text-generation-inference (tag incluido), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-HIGH_OPN | 8,19 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (66 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en esta ficha | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros checkpoints BIG5-CHAT de Qwen3-8B | 8,19 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (segun autor del dataset) |

La comparativa se limita al modelo base y a variantes del mismo dataset; no se dispone de datos de rendimiento del checkpoint para comparar numericamente.

## Limitaciones y advertencias

- La etiqueta "high openness" denota la condicion de entrenamiento, no una medida psicometrica validada; las respuestas individuales y los rasgos medidos pueden variar.
- El autor advierte explicitamente de no usar el modelo para evaluacion psicologica de personas ni para decisiones consecuenciales sobre ellas.
- Riesgo de alucinacion: no se han publicado evaluaciones; el ajuste fino sobre un dataset conversacional pequeno puede aumentar la deriva respecto al modelo base.
- Sesgos conocidos: no disponibles; el sesgo hacia apertura puede producir respuestas mas especulativas o menos conservadoras.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3-8B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la LICENSE incluida y al aviso de uso responsable.
- Caveat para produccion: es un checkpoint de investigacion con 66 descargas y 0 likes; no se recomienda su despliegue en produccion sin evaluacion propia de calidad, seguridad y coherencia.
- El mensaje de sistema de entrenamiento ("imagina ser una persona real") puede inducir al modelo a simular humanidad, lo que debe considerarse en aplicaciones donde la transparencia sea requisito.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-HIGH_OPN
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
