# s3t4/banjar-qwen3.5-4b-lora

## Resumen

Banjar-LLM Qwen 3.5-4B LoRA es un adaptador LoRA de 16 bits (`bfloat16`) desarrollado por el usuario `s3t4` sobre el modelo base `unsloth/Qwen3.5-4B` (`Qwen/Qwen3.5-4B`). Su objetivo es la traduccion automatica bidireccional entre banjar (`bjn`) e indonesio (`id`), la consulta lexica bidireccional en diccionario y la explicacion de refranes banjar. El adaptador se entrena mediante SFT con LoRA (`r=16`, `lora_alpha=16`, `lora_dropout=0`) y desactiva el modo de razonamiento (`enable_thinking=False`).

El modelo es relevante porque cubre un par de idiomas de bajos recursos (banjar, hablado en Kalimantan del Sur, Indonesia) con un adaptador ligero de 0,1 GB que se monta sobre un modelo base de 4.000 millones de parametros. Se publica bajo licencia CC BY-SA 4.0 y el subconjunto abierto del dataset de entrenamiento (13.545 registros de entrenamiento, 513 de validacion y 1.350 de test) esta disponible en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen 3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso fija `max_seq_length=1024`) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en `bfloat16`; el base admite cuantizacion segun Unsloth) |
| Idiomas soportados | Banjar (`bjn`) e indonesio (`id`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el transformer `Qwen3.5-4B` mediante LoRA de 16 bits en `bfloat16` con rango `r=16`, `lora_alpha=16` y `lora_dropout=0`. El entrenamiento es SFT supervisado con `enable_thinking=False`, es decir, sin modo de razonamiento activado. Se usaron 20.634 registros de instrucciones de entrenamiento (`sft_train`) y 877 de validacion (`sft_valid`).

El dataset combina fuentes abiertas (Mendeley Banjarese Hulu, NusaX-MT, Wikiquote en banjar y Tatoeba) con textos lexicos y literarios de terceros que no se redistribuyen por derechos de autor. La evaluacion se realiza con decodificacion greedy determinista (`do_sample=False`) sobre conjuntos de test estrictamente separados.

## Capacidades

- Traduccion automatica bidireccional banjar ↔ indonesio.
- Consulta de diccionario lexico bidireccional (significado de palabras banjar en indonesio y viceversa).
- Explicacion de refranes banjar (`pepatah`).
- Generacion de texto conversacional con plantilla de chat nativa de Qwen 3.5.
- Instrucciones mediante plantillas especificas: `Terjemahkan ke bahasa Banjar: ...`, `Terjemahkan ke bahasa Indonesia: ...`, `Apa arti kata Banjar "..." dalam bahasa Indonesia?`, `Apa bahasa Banjarnya "..."?`, `Apa arti pepatah Banjar "..."?`.
- Modo de razonamiento desactivado (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Traduccion de documentos administrativos o educativos del indonesio al banjar: el modelo traduce frases completas con BLEU de 41,21 en `id → bjn` sobre NusaX, adecuado para localizacion de contenidos en Kalimantan del Sur.
- Traduccion inversa de textos banjar a indonesio para acceso a servicios publicos: con BLEU de 54,24 en `bjn → id` sobre NusaX, sirve para digitalizar y comprender documentos en banjar.
- Diccionario y glosario interactivo para hablantes y estudiantes: responde consultas de significado de palabras en ambos sentidos, aunque con exactitud limitada (14,2 %–16,9 % de exact match).
- Explicacion de refranes y patrimonio oral banjar: genera explicaciones de `pepatah` con chrF++ de 39,21, util para aplicaciones culturales o educativas.
- Asistente conversacional bilingue banjar-indonesio en atencion ciudadana: el adaptador usa la plantilla de chat de Qwen 3.5 y puede mantener turnos cortos con `max_seq_length=1024`.
- Etiquetado y normalizacion de corpus para investigacion linguistica: util para preprocesar textos banjar antes de entrenar otros modelos o construir datasets paralelos.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 4B, permite desplegar traduccion banjar en una GPU consumer sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy determinista sobre conjuntos de test separados.

Traduccion automatica (650 pares de frases):

| Subconjunto | Direccion | Baseline copia fuente (BLEU / chrF++) | BLEU del modelo | chrF++ del modelo |
|---|---|---|---|---|
| Mendeley Banjarese Hulu (250 pares) | `bjn → id` | 2,26 / 23,74 | 24,65 | 48,68 |
| Mendeley Banjarese Hulu (250 pares) | `id → bjn` | 2,10 / 25,65 | 23,67 | 52,17 |
| NusaX Official Test (400 pares) | `id → bjn` | 12,33 / 44,50 | 41,21 | 67,04 |
| NusaX Official Test (400 pares) | `bjn → id` | 12,33 / 44,17 | 54,24 | 73,44 |

Lexico y refranes (test separado):

| Tarea | Tamano de test | Metricas | Resultado |
|---|---|---|---|
| Diccionario banjar → indonesio (`leksikon`) | 267 entradas | Substring / Exact / Token-F1 | 14,6 % / 14,2 % / 0,176 |
| Diccionario indonesio → banjar (`leksikon_id2bjn`) | 267 entradas | Substring / Exact / Token-F1 | 18,4 % / 16,9 % / 0,171 |
| Refranes banjar (`pepatah`) | 50 entradas | chrF++ | 39,21 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco; la VRAM depende del modelo base `Qwen3.5-4B`.
- Para el base en `bfloat16` se estiman aproximadamente 8–10 GB de VRAM (4B parametros a 2 bytes mas overhead de activaciones y KV cache).
- Con cuantizacion de 4 bits del base (soportada por Unsloth) se puede reducir a unos 3–4 GB, aunque el adaptador se documenta para carga en 16 bits.
- GPU recomendadas: A100, H100 o RTX 4090 para el base en 16 bits; GPU consumer de 8–12 GB pueden servir con cuantizacion.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained`), transformers con PEFT; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Banjar-LLM Qwen 3.5-4B LoRA (`s3t4`) | Adaptador LoRA sobre base 4B | No disponible | CC BY-SA 4.0 | Traduccion banjar ↔ indonesio, lexico y refranes |
| Banjar-LLM Gemma 4 E4B LoRA (`s3t4/banjar-gemma4-e4b-lora`) | Adaptador QLoRA sobre base Gemma 4 E4B | No disponible | No disponible | Entrenado y evaluado sobre los mismos splits |
| Qwen3.5-4B (`unsloth/Qwen3.5-4B`) | 4B | No disponible | No disponible | Modelo base generalista, sin especializacion en banjar |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en diccionario lexico es bajo: exact match de 14,2 %–16,9 %, por lo que no es fiable como diccionario de consulta exacta.
- El modelo solo cubre banjar e indonesio; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion en traducciones y explicaciones de refranes, especialmente fuera de los dominios del dataset (Mendeley, NusaX, Wikiquote, Tatoeba).
- La longitud de contexto no se documenta; el ejemplo de uso fija `max_seq_length=1024`, lo que limita entradas largas.
- Licencia CC BY-SA 4.0: obliga a compartir derivados bajo la misma licencia y a dar atribucion; revisar implicaciones para uso comercial.
- Parte de los textos de entrenamiento (lexicos y literarios de terceros) no se redistribuye por derechos de autor, lo que limita la reproducibilidad completa del entrenamiento.
- Es un adaptador LoRA: requiere cargar el modelo base `Qwen3.5-4B` y aplicar el adaptador; no es un modelo autonomo.
- El modo de razonamiento esta desactivado (`enable_thinking=False`); el comportamiento con razonamiento activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s3t4/banjar-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset publico: https://huggingface.co/datasets/s3t4/banjar-indonesian-sft
- Modelo relacionado (Gemma 4 E4B LoRA): https://huggingface.co/s3t4/banjar-gemma4-e4b-lora
