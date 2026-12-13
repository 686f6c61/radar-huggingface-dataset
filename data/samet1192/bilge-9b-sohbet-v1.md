# samet1192/Bilge-9B-Sohbet-v1

## Resumen

Bilge-9B-Sohbet-v1 es un modelo de lenguaje conversacional en turco desarrollado por el usuario samet1192 mediante ajuste fino supervisado (SFT) sobre el modelo base BILGEM-AI/Bilge-9B-base, entrenado desde cero por TÜBİTAK BİLGEM con arquitectura Qwen3 y 9.031.693.312 parámetros. El modelo resuelve el problema de la falta de asistentes conversacionales abiertos de calidad en turco, un idioma con escasa representación en el ecosistema de modelos abiertos.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y bfloat16, y un repositorio de 18,1 GB. El ajuste se realizó con LoRA (r=32, lora_alpha=64) sobre siete proyecciones del transformer, empleando una mezcla filtrada de los datasets turcos serhatkagans/turkish-chat-sft-v4 (~63 %) y MarulAI/Marul-SFT-TR.

La relevancia actual del modelo radica en su enfoque en un idioma de bajos recursos y en la documentación explícita de una peculiaridad técnica crítica: los logits del modelo base están desplazados positivamente, lo que obliga a fijar repetition_penalty en 1.0 y emplear penalizaciones aditivas para evitar fallos de parada y aritméticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos originales); GGUF disponible en repositorio aparte (tipos concretos no disponibles) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en Qwen3, heredada del modelo base BILGEM-AI/Bilge-9B-base entrenado por TÜBİTAK BİLGEM con enfoque en turco. El ajuste fino se realizó mediante LoRA con r=32 y lora_alpha=64 sobre las proyecciones o_proj, up_proj, down_proj, k_proj, gate_proj, q_proj y v_proj, durante 2420 pasos equivalentes a 1,00 epoch. La pérdida de entrenamiento descendió de 2,0566 a 1,6632, con una mejor pérdida de validación de 1,6133. La plantilla de chat es ChatML, con los tokens `<|im_start|>` y `<|im_end|>` (este último con id=1).

Una innovación técnica destacable es la documentación del comportamiento de los logits del modelo base, que presentan un desplazamiento positivo de aproximadamente +200. Esto implica que penalizaciones multiplicativas como repetition_penalty mayor que 1.0 reducen drásticamente la probabilidad del token de parada `<|im_end|>`, provocando problemas de terminación y aritméticos. El autor recomienda fijar repetition_penalty en 1.0, usar presence_penalty de 0,15 y frequency_penalty de 0,10, y ejecutar la capa lm_head en float32 durante la inferencia con transformers en bfloat16 para evitar el redondeo de logits. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional fluido y natural en turco.
- Formateo de respuestas en Markdown, incluidas tablas.
- Seguimiento de contexto en conversaciones multiturno.
- Escritura de código básico y de nivel medio en Python y SQL.
- Fidelidad al texto proporcionado cuando se emplea un system prompt.
- Terminación limpia con el token `<|im_end|>` (descrita como 100 % limpia).
- No incluye entrenamiento específico en razonamiento de cadena de pensamiento (CoT) ni en llamada a herramientas (tool calling).
- Capacidades multilingües limitadas al turco.

## Casos de uso

- Asistencia conversacional en turco: el modelo gestiona diálogos multiturno manteniendo el contexto y respondiendo con Markdown estructurado, adecuado para chatbots de atención al usuario en turco.
- Generación de documentación técnica en turco: puede redactar explicaciones y guías con formato Markdown y tablas a partir de un system prompt que fije el tono y las restricciones.
- Soporte a desarrolladores en SQL y Python: genera consultas y scripts de complejidad básica y media, útil como asistente de autocompletado en entornos de desarrollo en turco.
- Resumen y reformulación de textos: con un system prompt adecuado, mantiene la fidelidad al texto de entrada, lo que permite tareas de síntesis documental.
- Educación y tutoría: responde preguntas generales con explicaciones detalladas en turco, apropiado para plataformas de aprendizaje.
- Prototipado rápido de aplicaciones de chat: su licencia Apache 2.0 y su disponibilidad en GGUF permiten desplegarlo en local con Ollama o LM Studio para pruebas de concepto.
- Localización de contenidos al turco: útil para equipos que necesitan generar borradores de contenido en turco con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para pesos, más memoria para el contexto y las cachés KV; se recomienda al menos 24 GB para uso cómodo.
- Cuantizaciones GGUF (disponibles en repositorio separado): permiten reducir la huella para GPUs de consumo, aunque los tipos concretos no están documentados.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 ajustado; GPUs de consumo con 8-16 GB mediante cuantización GGUF.
- Cabe en GPU de consumo con cuantización GGUF, en modelos como RTX 3060, 4060 Ti o superiores con suficiente VRAM.
- Opciones de despliegue: transformers (>= 5.0) con bfloat16 y lm_head en float32, llama.cpp, Ollama y LM Studio mediante los GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1 | 9,03 B | no disponible | Turco | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| BILGEM-AI/Bilge-9B-base | 9 B (aprox.) | no disponible | Turco | no disponible | Hugging Face |
| Modelos Qwen3 de tamano similar | no disponible | no disponible | Multilingue | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; su rendimiento en otros idiomas no está garantizado.
- No ha recibido entrenamiento específico en razonamiento de cadena de pensamiento ni en llamada a herramientas, por lo que no es adecuado para agentes multi-paso.
- Puede fallar en acertijos de lógica simbólica multicapa, código o aritmética con muchas reglas, y en traducciones de ironía o modismos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el system prompt recomendado incluye instrucciones para que el modelo admita desconocimiento.
- La configuración de repetition_penalty distinta de 1.0 provoca fallos de parada y aritméticos; es un caveat crítico para producción.
- En inferencia con transformers en bfloat16 es necesario ejecutar lm_head en float32 para evitar el redondeo de logits.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos específicos del modelo ni del dataset de entrenamiento.
- No se documenta la longitud de contexto soportada, lo que limita la planificación de despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- GGUF (Ollama / LM Studio): https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1-GGUF
- Adaptador LoRA: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset MarulAI/Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
