# Qaaxaap/Qwen3.5-9B-qq-chat-lora

## Resumen

Qwen3.5-9B-qq-chat-lora es un adaptador LoRA publicado por el usuario Qaaxaap sobre el modelo base Qwen/Qwen3.5-9B. Su propósito es muy concreto: dado un historial de chat de grupo de QQ en chino, con mensajes numerados, generar la siguiente intervención con un tono coloquial de miembro del grupo, incluyendo la posibilidad de responder citando un mensaje previo mediante la marca `[引用 #k]`.

El adaptador no está orientado a tareas generales de razonamiento, código o agentes, sino a modelar el registro conversacional de 57 grupos privados de QQ. Se distribuye como adaptador PEFT (safetensors) acompañado de un archivo GGUF cuantizado en Q4_K_M para llama.cpp, además de scripts de entrenamiento y documentación. El repositorio ocupa 5,8 GB e incluye tokenizer y plantilla de chat.

Su relevancia es acotada pero ilustrativa: muestra un caso de microajuste de un modelo de 9B para una tarea de dominio muy específica (conversación informal en chino) con recursos modestos (una A800 de 40 GB) y con artefactos listos para desplegar en local. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptador LoRA PEFT (r=16, alpha=32) |
| Parametros totales | No disponible (el modelo base es de 9B; el adaptador tiene ~43,3M parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el modelo base; el entrenamiento uso ventanas de hasta 1.024 tokens y ~900 caracteres por muestra |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); el adaptador en safetensors se usa en bf16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B en precisión bf16. El LoRA tiene rango 16, alpha 32 y dropout 0, y cubre módulos de atención, MLP y los módulos `in_proj_*` y `out_proj` del bloque GDN del modelo base. El número de parámetros entrenables es de aproximadamente 43,3 millones.

El entrenamiento se realizó sobre 99.627 muestras extraídas de 57 grupos privados de QQ en chino, filtradas a 1.024 tokens, quedando 99.564 de entrenamiento y 1.190 de validación; 13.515 de ellas corresponden a respuestas con cita. La primera ronda constó de 12.446 pasos (1 epoch, 10 h 30 min) con eval_loss 4,2845. Un problema de enmascarado del token `<|im_end|>` obligó a corregir la plantilla y continuar el entrenamiento 1.000 pasos adicionales con lr 5e-5, alcanzando eval_loss 3,406 y una accuracy de token en evaluación del 47,2 % (las dos cifras de eval_loss no son directamente comparables porque la segunda incluye EOS y saltos de línea). No se aplicó RLHF ni DPO. El modelo no dispone de información temporal ni de marcas de tiempo en el contexto.

## Capacidades

- Generación de la siguiente intervención en un hilo de chat de grupo en chino, con estilo coloquial y respuestas breves.
- Respuesta con cita a un mensaje previo mediante la marca `[引用 #k]`.
- Manejo de contextos de hasta 16 mensajes y ventanas temporales de hasta 6 horas en el formato de entrenamiento.
- Formato de prompt específico con system message fijo, mensajes de usuario numerados (`#1 昵称: contenido`) y `enable_thinking=False` en la plantilla de chat de Qwen3.5.
- Capacidad multilingüe limitada al chino; no se documenta soporte de otros idiomas.
- Sin soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- El modelo base incluye modo thinking, pero el adaptador está entrenado para desactivarlo.

## Casos de uso

- Simulación de conversación en grupos de QQ: alimentar el modelo con los últimos N mensajes numerados y generar una intervención plausible para pruebas de UX o generación de datos sintéticos de chat.
- Generación de respuestas de bot en comunidades cerradas: integrar el adaptador en un bot de QQ que, tras mapear los `#k` a identificadores reales de mensaje, envíe una respuesta breve y contextual.
- Creación de corpus sintéticos de conversación informal en chino: usar el modelo para ampliar datasets de diálogo coloquial con estilo coherente con el registro de QQ.
- Análisis de estilos conversacionales: generar continuaciones para estudiar fenómenos de registro informal (emoticonos textuales, menciones `@nick`, marcadores como `表情N`).
- Prototipos de moderación o filtrado: producir respuestas candidatas y evaluar su adecuación con un clasificador o revisión humana antes de publicarlas.
- Investigación sobre microajuste eficiente: el repositorio incluye scripts (`training/`) y documentación (`docs/TRAINING.md`) que sirven como referencia reproducible para adaptar un modelo de 9B a un dominio conversacional muy estrecho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una A800 de 40 GB en bf16 con LoRA (r=16), según la model card.
- Inferencia con el adaptador en bf16: requiere cargar el modelo base Qwen3.5-9B en bf16 (del orden de 18 GB de pesos más estado de atención), por lo que no cabe en GPU de consumo de gama media.
- Inferencia con GGUF Q4_K_M: en la model card se reporta un uso de ~6,4 GB de VRAM en una RTX 4070 Super con `-np 3 -c 8192`.
- GPUs recomendadas: A800/H100 para bf16; RTX 4070 Super o superior para el GGUF Q4_K_M.
- Despliegue: `llama-server` con `-ngl 99 -c 8192 -fa on -np 3 -t 12 --jinja`; transformers + PEFT para el adaptador en bf16.
- Rendimiento reportado en la model card: en una 4070 Super, con Q4_K_M y 3 solicitudes concurrentes de 128 tokens, aproximadamente 60 tokens/s por solicitud.
- Nota: el repositorio no incluye los pesos combinados en bf16 ni GGUF F16; deben generarse con los scripts en `training/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-qq-chat-lora | Base 9B + LoRA ~43,3M | No disponible (entrenado con 1.024 tokens) | eval_loss 3,406; token accuracy 47,2 % | Apache-2.0 | HF (adaptador PEFT + GGUF Q4_K_M) |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible en la informacion | No disponible | Apache-2.0 | HF |
| Adaptadores LoRA de chat chino en Qwen de 7-9B | No disponible | No disponible | No disponible | Habitualmente Apache-2.0 | No disponible en la informacion |

No se dispone de datos de benchmarks ni de comparaciones controladas frente a otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No está diseñado para preguntas generales, programación, agentes ni tareas de razonamiento; su único objetivo es la conversación informal en chino.
- Sin información temporal ni timestamps: no entiende huecos horarios de horas ni bromas dependientes de fechas.
- Sin capacidades visuales: imágenes y vídeos aparecen como placeholders como `[图片]`.
- El entrenamiento procede de 57 grupos privados de QQ e incluye ruido del dominio (`表情N`, `/xxx/`, `@昵称`, placeholders); el modelo puede reproducir esos patrones.
- La marca `[引用 #k]` se aprende como texto generado y puede apuntar al mensaje equivocado; es necesario validar que `k` esté dentro del rango del contexto y mapearlo al message id real antes de enviar.
- Riesgo de salidas muy cortas, repetitivas, fuera de tema o inapropiadas; el comportamiento de seguridad del modelo base no está garantizado tras el microajuste.
- El corpus de entrenamiento no es público y el adaptador puede reproducir fragmentos de texto del mismo; debe usarse solo con consentimiento de los participantes y sin suplantar identidades reales.
- Licencia Apache-2.0 heredada del modelo base; no hay restricciones adicionales documentadas para uso comercial.
- En producción es crítico fijar `eos_token_id` y `pad_token_id` en 248046 (`<|im_end|>`) y pasar `chat_template_kwargs: {"enable_thinking": false}`, ya que de lo contrario el modelo puede entrar en modo thinking y devolver contenido vacío o no detenerse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Qaaxaap/Qwen3.5-9B-qq-chat-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
