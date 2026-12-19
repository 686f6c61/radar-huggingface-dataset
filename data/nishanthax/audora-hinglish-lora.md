# Nishanthax/audora-hinglish-lora

## Resumen

Audora Hinglish LoRA es un adaptador LoRA de rango 8 y alpha 16 entrenado sobre el modelo base `mistralai/Mistral-7B-Instruct-v0.2`. Lo desarrolla el usuario Nishanthax (proyecto Audora) y su objetivo es especializar un modelo de 7.000 millones de parametros en tareas breves de Hinglish (hindi escrito en alfabeto latino) y Devanagari: calculo de porcentajes, generacion de tablas, conversiones de unidades y tiempo, redaccion de correos y explicaciones rapidas.

La relevancia practica esta en que el adaptador se entrena con solo 1.666 ejemplos escritos para el proyecto (sin conversaciones de usuarios ni datos raspados) y mejora de forma medible la tasa de exito en tareas y el tono frente al modelo base en la evaluacion publicada por el autor. Al ser un adaptador PEFT, no redistribuye los pesos base: requiere cargar Mistral-7B-Instruct-v0.2 (Apache-2.0) y aplicar encima los pesos LoRA (MIT).

El repositorio no incluye pesos completos, solo `adapter_config.json` y `adapter_model.safetensors`. El tamano del repo aparece como 0.0 GB en la informacion disponible, coherente con un adaptador de rango bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.2) con adaptador LoRA (rango 8, alpha 16) sobre `q_proj, k_proj, v_proj, o_proj` |
| Parametros totales | 7B (modelo base) + adaptador LoRA de rango 8 (parametros exactos del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Mistral-7B-Instruct-v0.2) |
| Tipos de cuantizacion | 4-bit NF4 via BitsAndBytes (ejemplo oficial); `torch_dtype=torch.float16` en precision completa si hay memoria |
| Idiomas soportados | hi, en (Hinglish en alfabeto latino y Devanagari) |
| Licencia | MIT (adaptador y datos); modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_config.json`, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-7B-Instruct-v0.2, un transformer decoder-only con atencion por ventanas deslizantes y atencion completa en capas alternas (arquitectura del base, no modificada por el LoRA). El adaptador LoRA tiene rango 8 y alpha 16, y se inyecta en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de cada capa de atencion.

El entrenamiento se realizo con PEFT sobre 1.666 ejemplos escritos especificamente para el proyecto, sin chats de usuarios ni conversaciones raspadas. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF o DPO; esos datos figuran como no disponibles. El objetivo declarado es responder en Roman Hinglish o en Devanagari segun lo que pida el usuario, en tareas cortas y computables. No se reportan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en Hinglish (alfabeto latino) y en Devanagari, segun la variante solicitada.
- Calculo de porcentajes y operaciones aritmeticas simples (con tasas de exito parciales, ver benchmarks).
- Generacion de tablas, conversiones de unidades y de tiempo, y redaccion de correos breves.
- Explicaciones rapidas y respuestas concisas a preguntas de cultura general o tecnicas basicas.
- Soporte de chat multi-turno mediante la plantilla de chat de Mistral (`apply_chat_template`).
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible (el adaptador es solo texto).
- Generacion de codigo: el autor indica que las preguntas de codigo se derivan al modelo base, no al adaptador.

## Casos de uso

- Atencion al cliente en Hinglish: el adaptador responde en el mismo registro linguistico del usuario (Roman Hinglish o Devanagari) y esta optimizado para respuestas cortas, lo que encaja con consultas frecuentes de soporte en India.
- Calculo rapido de porcentajes y descuentos: el caso de ejemplo de la model card (`500 ka 18% kitna hota hai?`) muestra el uso para consultas aritmeticas de comercio y facturacion, aunque el autor recomienda verificar con codigo determinista las respuestas computables.
- Conversion de unidades y tiempo: util para calculadoras conversacionales de horarios, duraciones y medidas en entornos educativos o de logistica.
- Redaccion de correos breves en hindi/ingles: generacion de borradores de email en registro formal o informal segun la variante pedida.
- Generacion de tablas resumen: creacion de tablas pequenas a partir de una peticion en lenguaje natural, util en asistentes de productividad.
- Chatbot de demo en navegador: el adaptador se sirve en un Space de Hugging Face (`audora-hinglish-demo`) con latencia mediana de 3,3 s por respuesta, adecuado para prototipos sin infraestructura propia.
- Fine-tuning propio: el repositorio incluye `GUIDE.md` para reentrenar el adaptador sobre filas propias, lo que permite adaptarlo a dominios especificos con pocos ejemplos.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre un conjunto held-out de 50 items de tarea y 30 items de tono, ejecutada el 2026-12-16 con el mismo harness para adaptador y base:

| Metrica | Adaptador | Base sin adaptador |
|---|---|---|
| Tasa de exito en tareas | 39/50 (78%) | 21/50 (42%) |
| Tiempo mediano de respuesta | 4,3 s | 12,5 s |
| Tasa de exito en tono | 9/30 (30%) | 1/30 (3%) |
| Primer token (5 items, max_tokens=1) | 464 ms | 424 ms |

El autor reporta tres items que el adaptador falla por si solo: la tabla del 7 (devuelve una raiz cuadrada), la conversion de 2 h 45 min a minutos (responde 120 en lugar de 165) y la eliminacion de duplicados en listas de Python (devuelve codigo no relacionado). Tambien indica fallos en interes simple y aritmetica de fechas. En el demo y en Audora, las preguntas computables se derivan a un verificador determinista en codigo y las de codigo al modelo base.

## Requisitos de hardware

- VRAM estimada: 4-bit NF4 en GPU de 16 GB segun la model card (ejemplo oficial con `BitsAndBytesConfig`); en fp16 se requiere aproximadamente el doble, no disponible como cifra exacta en la informacion proporcionada.
- GPU recomendadas: el autor cita una GPU de 16 GB como minimo practico en 4-bit; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en cuantizacion 4-bit (por ejemplo, RTX 4080/4090 o equivalentes).
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `bitsandbytes`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: mediana de 4,3 s por respuesta con el adaptador frente a 12,5 s del base en el harness del autor; 3,3 s de mediana en el demo. Primer token de 464 ms frente a 424 ms del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audora Hinglish LoRA (adaptador) | 7B base + LoRA r8 | no disponible | 78% tarea, 30% tono (eval. del autor) | MIT (adaptador), Apache-2.0 (base) | Hugging Face, 52 descargas |
| Mistral-7B-Instruct-v0.2 (base) | 7B | no disponible | 42% tarea, 3% tono (misma eval.) | Apache-2.0 | Hugging Face |
| Alternativas comparables de Hinglish | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros adaptadores o modelos Hinglish comparables con datos verificables; la unica comparacion solida es contra el modelo base.

## Limitaciones y advertencias

- El adaptador falla de forma consistente en algunos items aritmeticos: tabla del 7, conversion de horas a minutos, interes simple y aritmetica de fechas. No debe usarse como calculadora sin verificacion determinista.
- Las preguntas de codigo no son su punto fuerte: el propio autor las deriva al modelo base.
- Tasa de exito en tono baja (30%): el registro y la naturalidad de las respuestas no son fiables en todos los casos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset de entrenamiento es pequeno (1.666 ejemplos) y escrito por el autor, lo que limita la diversidad de registros.
- Riesgo de alucinacion en preguntas de conocimiento general no cubiertas por el dataset; el adaptador esta orientado a tareas concretas, no a conocimiento abierto.
- Limitaciones de idioma: solo hi y en; no cubre otras lenguas indias ni castellano.
- Restricciones de licencia: el adaptador es MIT, pero los pesos base son Apache-2.0 y sus avisos de atribucion deben acompanar cualquier redistribucion. El adaptador no relicencia el modelo base.
- Caveat de produccion: al ser un adaptador PEFT, requiere cargar el modelo base completo; el despliegue no es autocontenido en un unico artefacto.
- El repositorio aparece con 0.0 GB y 0 likes en la informacion disponible; el proyecto es de baja adopcion y no hay evidencia de uso en produccion.
- No se dispone de informacion sobre tool calling, agentes, contexto maximo ni cuantizaciones distintas de 4-bit NF4.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Nishanthax/audora-hinglish-lora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Demo en Space: https://huggingface.co/spaces/Nishanthax/audora-hinglish-demo
- Guia de fine-tuning: https://huggingface.co/Nishanthax/Audora/blob/main/GUIDE.md
