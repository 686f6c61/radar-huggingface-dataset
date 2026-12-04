# wizionic/Wizionic3.5-0.8B-router

## Resumen

Wizionic3.5-0.8B-router es un modelo de lenguaje de tipo router, derivado de Qwen/Qwen3.5-0.8B mediante la fusión de un adaptador LoRA denominado "idiom-pass" (runs/router-lora-idiom2). Lo desarrolla la organización wizionic y su función principal no es generar texto libre, sino clasificar la intención del usuario y devolver una decisión estructurada en JSON que indica a qué módulo debe enrutarse una petición (por ejemplo, "Cloud" para generación de imágenes). El modelo tiene 752.393.024 parámetros y se distribuye únicamente en formato GGUF cuantizado.

La relevancia de este modelo es acotada y muy específica: está diseñado para integrarse en el orquestador Lemonade (versión 2026.48.3), donde ocupa la "routing slot" y decide el enrutamiento de peticiones dentro de un pipeline con múltiples módulos. La model card documenta con detalle las incompatibilidades de conversión de tensores con llama.cpp reciente, lo que lo convierte en un artefacto frágil y dependiente de una build concreta del runtime.

Arquitectónicamente hereda la arquitectura `qwen35` del modelo base, con 24 bloques y tensores SSM (`ssm_beta`, `ssm_alpha`) junto con atención (`attn_qkv`, `attn_gate`), lo que sugiere una arquitectura híbrida. El adaptador se entrenó para el enrutamiento de intenciones y el modelo no incluye la torre de visión del base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (hibrida, con tensores SSM y atencion; 24 bloques) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 recomendado por el autor |
| Tipos de cuantizacion | Q5_K_M (552 MB) y Q4_K_M (505 MB); conversion base `--outtype f16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no se publican safetensors en el repo; el dato de parametros proviene de safetensors) |

## Arquitectura y entrenamiento

El modelo es una fusión de un adaptador LoRA ("idiom-pass", runs/router-lora-idiom2) sobre el modelo base Qwen/Qwen3.5-0.8B. La arquitectura resultante se etiqueta como `qwen35` e incluye 24 bloques (`qwen35.block_count` = 24) y tensores de tipo SSM (`ssm_beta`, `ssm_alpha`) combinados con tensores de atención (`attn_qkv`, `attn_gate`), lo que apunta a un diseño híbrido entre atención y mecanismos de estado. No se incluye la torre de visión del modelo base: la exportación es solo de texto. Los ficheros GGUF tienen 320 tensores y no incluyen `nextn_predict_layers` (sin capas de predicción especulativa MTP).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La única métrica de calidad publicada es una "gold score" de 0,988 de coincidencia exacta medida sobre 1.556 filas, evaluada sobre el adaptador fusionado en formato HF, no sobre la cuantización GGUF. El autor advierte además de que la conversión debe hacerse con la build de llama.cpp `5f490d7bf` (nombres de tensor antiguos, sin fusión de `attn_qkv_gate` ni `ssm_beta_alpha`), lo que constituye una restricción técnica relevante para reproducir el artefacto.

## Capacidades

- Enrutamiento de intenciones: devuelve una decisión estructurada en JSON con los campos `modules`, `pure_chat`, `target_module` y `reason`. Ejemplo documentado: ante "draw a red fox in the snow" devuelve `{"modules":["Cloud"],"pure_chat":false,"target_module":null,"reason":"generate an image"}`.
- Clasificación de peticiones hacia módulos externos (por ejemplo, un módulo "Cloud" para generación de imágenes).
- Conversación de texto (tag `conversational`), aunque su uso previsto es la clasificación, no el diálogo abierto.
- Modo de razonamiento: debe permanecer desactivado (`enable_thinking: false`, `--reasoning off` o `--reasoning-budget 0` en llama.cpp).
- No soporta visión: la torre de visión del modelo base no está incluida en los ficheros.
- No hay información publicada sobre tool calling, function calling, uso como agente multi-paso ni capacidades multilingües.

## Casos de uso

- Enrutamiento de peticiones en el orquestador Lemonade: el modelo ocupa la routing slot y decide a qué módulo derivar cada petición del usuario. Es su uso previsto y el único validado por el autor (probado en Lemonade 2026.48.3 con llama-server build 12233).
- Clasificación de intención en asistentes domésticos: integrado en un pipeline tipo Home Assistant, el modelo puede etiquetar peticiones (generación de imagen, chat puro, etc.) antes de enviarlas al servicio correspondiente; el autor recomienda mantener activo el filtro de plausibilidad de Home Assistant hasta confirmar la tasa de falsos positivos.
- Despacho de tareas a servicios cloud: cuando la petición requiere generación de imágenes u otro recurso externo, el modelo emite `modules:["Cloud"]` y el orquestador redirige la llamada.
- Filtro de chat puro frente a tareas: el campo `pure_chat` permite separar conversación de acciones, útil para decidir si se responde directamente o se invoca una herramienta.
- Enrutamiento local de bajo coste: con 505-552 MB en Q4/Q5, cabe en dispositivos con poca memoria y puede ejecutarse junto a otros modelos en el mismo host, sirviendo como capa de decisión barata delante de modelos mayores.
- Clasificación por lotes en pipelines de datos: dado su tamaño reducido, puede procesar grandes volúmenes de peticiones para etiquetarlas por módulo destino antes de un procesamiento posterior.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Gold score (exact match) | 0,988 | Sobre 1.556 filas, medido en el adaptador fusionado HF, no en el GGUF cuantizado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de throughput y latencia tampoco están disponibles.

## Requisitos de hardware

- VRAM estimada: muy baja. El fichero Q5_K_M ocupa 552 MB (577.998.528 bytes exactos) y el Q4_K_M 505 MB; con contexto de 4096 la huella total es de aproximadamente 1-1,5 GB incluyendo KV cache.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Despliegue: llama.cpp mediante llama-server build 12233 (commit `5f490d7bf`), integrado en Lemonade 2026.48.3. No se documenta soporte para vLLM, TGI u Ollama.
- Configuración recomendada: contexto ~4096, temperatura 0, límite de 256 tokens por respuesta, razonamiento desactivado y sin `--spec-type draft-mtp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Wizionic3.5-0.8B-router | 752 M | 4096 (recomendado) | GGUF | Apache 2.0 | Router especializado, dependiente de build concreta de llama.cpp |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | safetensors y otros | no disponible | Modelo generalista del que deriva; incluye torre de visión |
| Routers de intención basados en clasificadores pequeños (BERT/miniLM) | 10-100 M | 512 típico | safetensors, ONNX | variable | Más ligeros y robustos para clasificación, pero sin salida JSON generativa |

No se dispone de datos de rendimiento comparativos publicados entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un modelo de chat general; su salida esperada es JSON de enrutamiento y su uso fuera de ese contexto no está validado.
- Dependencia frágil del runtime: solo funciona con builds de llama.cpp que acepten los nombres de tensor antiguos (`blk.N.attn_qkv.weight`, `blk.N.attn_gate.weight`, `blk.N.ssm_beta.weight`, `blk.N.ssm_alpha.weight`). Un conversor actual de llama.cpp fusiona esos tensores y provoca el fallo `llama-server failed to start`.
- Riesgo de confusión de ficheros: el autor advierte de que entradas de caché de ~554 MB o ~581 MB corresponden a versiones antiguas; el fichero Q5 correcto pesa 577.998.528 bytes.
- Nombres no estándar: los ficheros no contienen "Qwen3.5" en el nombre, por lo que `LemonadeWorkspaceSync.PickRouting` no los selecciona automáticamente; hay que apuntar la routing slot manualmente.
- Riesgo de alucinación en la clasificación: la métrica de 0,988 se midió sobre el adaptador HF, no sobre el GGUF cuantizado, por lo que el rendimiento real del fichero distribuido puede diferir. El autor recomienda mantener el filtro de plausibilidad de Home Assistant hasta medir la tasa de falsos positivos en conversaciones reales.
- Razonamiento desactivado obligatorio: activar el modo thinking degrada el comportamiento esperado.
- Idiomas soportados no documentados: no hay garantía de funcionamiento correcto fuera del idioma o idiomas usados en el adaptador.
- Sin visión: la torre de visión del modelo base no está incluida.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar el comportamiento del modelo en su pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wizionic/Wizionic3.5-0.8B-router
- Organización del autor: https://huggingface.co/wizionic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
