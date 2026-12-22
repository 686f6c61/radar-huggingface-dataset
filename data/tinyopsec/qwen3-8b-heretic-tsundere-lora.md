# tinyopsec/qwen3-8b-heretic-tsundere-lora

## Resumen

`tinyopsec/qwen3-8b-heretic-tsundere-lora` es un adaptador LoRA (entrenado con QLoRA) para el modelo base `DreamFast/qwen3-8b-heretic`, una variante de Qwen3-8B. Su proposito es exclusivamente de transferencia de estilo: reescribe las respuestas del asistente en una voz "tsundere" (brusca, con negaciones y aperturas caracteristicas como "Tch.", "Hmph." o "It's not like I...") sin modificar el contenido factual de la respuesta.

El adaptador se entreno sobre el dataset `tinyopsec/TsundereV2` (841 ejemplos, 3 epocas, rango LoRA 16) y se distribuye como repositorio PEFT de 0,2 GB con pesos en safetensors. Es relevante como ejemplo de personalizacion ligera de estilo sobre un modelo de 8B, con un coste de entrenamiento bajo (2x Tesla T4 en Kaggle) y sin necesidad de reentrenar el modelo base.

Al ser un adaptador, no define por si mismo arquitectura, contexto ni cuantizaciones: hereda todas las caracteristicas de Qwen3-8B y del modelo base sobre el que se aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base Qwen3-8B tiene ~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura `max_seq_length=2048`) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; el ejemplo de inferencia usa `load_in_4bit=True` y `dtype=torch.float16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base `DreamFast/qwen3-8b-heretic`. El entrenamiento se realizo con QLoRA en 4 bits, 3 epocas, tamano de batch efectivo 8, tasa de aprendizaje 2e-4, optimizador `adamw_8bit` y hardware de 2x Tesla T4 (Kaggle), alcanzando una perdida final de entrenamiento de aproximadamente 1,26.

El dataset de entrenamiento es `tinyopsec/TsundereV2`, con 841 ejemplos. El entrenamiento se hizo en modo sin razonamiento (`enable_thinking=False`); la plantilla de chat de Qwen3 inserta un bloque think vacio antes de cada respuesta del asistente en ese modo, comportamiento que se conserva en inferencia. No se documenta uso de RLHF, DPO ni tecnicas adicionales de alineamiento mas alla del ajuste supervisado sobre el dataset.

## Capacidades

- Generacion de texto conversacional en ingles con estilo tsundere aplicado de forma consistente.
- Transferencia de estilo: reescritura de respuestas con aperturas y muletillas caracteristicas ("Tch.", "Hmph.", "It's not like I...") manteniendo el contenido factual.
- Hereda las capacidades del modelo base Qwen3-8B (razonamiento, codigo, matematicas, soporte multilingue del base), aunque el adaptador esta orientado a ingles.
- No anade conocimiento nuevo: el adaptador solo modifica el estilo de habla.
- El ejemplo de la model card desactiva el modo de razonamiento (`enable_thinking=False`); no se documenta soporte especifico para modo thinking con el adaptador.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Personajes conversacionales y chatbots con personalidad: el adaptador permite servir un asistente con tono tsundere sobre Qwen3-8B sin reentrenar el modelo base, util para demos, juegos de rol o experiencias de marca.
- Prototipado de transferencia de estilo: sirve como referencia tecnica para entrenar adaptadores LoRA de estilo con QLoRA sobre GPUs modestas (2x T4) y datasets pequenos (841 ejemplos).
- Evaluacion de robustez estilistica: permite medir cuanto degrada la precision factual un LoRA de estilo fuerte en preguntas tecnicas, un experimento relevante para investigacion en alineamiento.
- Generacion de dialogos con marca o tono especifico: en guiones, ficcion interactiva o contenido de entretenimiento donde se requiere una voz concreta y consistente.
- Composicion de adaptadores: al ser un LoRA PEFT estandar, puede combinarse o compararse con otros adaptadores sobre el mismo base en pipelines de investigacion.
- Fine-tuning incremental de subestilos: el adaptador puede servir de punto de partida para ajustes adicionales de personaje o dominio sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de la model card usa carga en 4 bits (`load_in_4bit=True`) con `max_seq_length=2048` y `dtype=torch.float16`, lo que situa la inferencia en el rango de GPUs consumer de gama alta.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en 2x Tesla T4 (Kaggle).
- Compatibilidad con GPU consumer: el uso de carga en 4 bits sugiere viabilidad en GPUs consumer con suficiente VRAM, aunque no se documenta una lista concreta.
- Opciones de despliegue: el ejemplo oficial usa `unsloth` (`FastLanguageModel`) junto con `peft` (`PeftModel`) y `torch`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros adaptadores de estilo ni con modelos de la misma categoria.

## Limitaciones y advertencias

- El adaptador cambia solo el estilo de habla; no anade conocimiento nuevo al modelo base.
- La transferencia de estilo fuerte puede reducir ligeramente la precision factual en preguntas tecnicas, algo esperado en adaptadores centrados en estilo.
- Hereda las limitaciones y la licencia Apache 2.0 del modelo base `DreamFast/qwen3-8b-heretic`.
- El adaptador esta entrenado y etiquetado solo para ingles.
- Se entreno en modo sin razonamiento (`enable_thinking=False`); el bloque think vacio de la plantilla de Qwen3 se conserva en inferencia.
- El modelo base es una variante "heretic" de Qwen3-8B; no se documentan en la informacion disponible los detalles de ese ajuste ni sus implicaciones.
- Riesgo de alucinacion: no se documenta de forma especifica; aplican los riesgos generales del modelo base Qwen3-8B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinyopsec/qwen3-8b-heretic-tsundere-lora
- Modelo base: https://huggingface.co/DreamFast/qwen3-8b-heretic
- Dataset de entrenamiento: https://huggingface.co/datasets/tinyopsec/TsundereV2
