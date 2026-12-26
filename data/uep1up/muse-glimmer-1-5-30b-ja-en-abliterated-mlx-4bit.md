# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit es una versión cuantizada en 4 bits (esquema `mixed_4_6`) y "abliterated" del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `uep1up` en Hugging Face. Se distribuye en formato MLX para Apple Silicon y está pensada para ejecutarse con `mlx-vlm` en Macs de 32 GB de memoria unificada o superiores, manteniendo el codificador visual completo en BF16.

El modelo resuelve dos problemas concretos: por un lado, permite ejecutar un VLM de 30.000 millones de parámetros en hardware de consumo Apple Silicon mediante cuantización mixta 4/6 bits; por otro, aplica una técnica de "abliteration" (eliminación direccional de la dirección de rechazo en el espacio de activaciones) para reducir drásticamente las tasas de negativa a responder en inglés y japonés, tanto en modo conversacional como en modo razonamiento. La model card reporta una tasa de rechazo de 1/400 (0,2 %) en cuatro cuadrantes de evaluación (EN/JA × chat/think) frente al 100 % del modelo original.

Es relevante ahora porque los VLM de 30B con capacidades de razonamiento extendido y soporte multilingüe (inglés, japonés, chino) son costosos de desplegar en local, y esta variante demuestra que es viable en 32 GB de RAM unificada con una pérdida de fidelidad medida (KL de 0,0563 en el primer token sobre salidas inocuas) y sin modificar el codificador visual ni las capas de embedding, normalización o `lm_head`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con 52 capas de decodificador y codificador visual; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento de parámetros no verificado en el repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX `mixed_4_6`: base 4 bits con `q_group_size=64`; `embed_tokens`, `lm_head`, `v_proj` y `down_proj` en 6 bits; torre de visión en BF16 |
| Idiomas soportados | inglés (en), japonés (ja); la model card menciona también chino (zh) en etiquetas y evaluación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; tamaño del repo 21,1 GB |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un VLM de 30B con 52 capas de decodificador. La model card describe que Muse Glimmer aplica una RMSNorm centrada con ganancia `g = 1.0 + weight` entre cada escritor del flujo residual (`self_attn.o_proj` y `mlp.down_proj`) y el propio flujo residual, un detalle relevante para la técnica de ablación aplicada.

El proceso de abliteration se realizó en BF16 puro (sin ruido de cuantización durante la extracción de direcciones) y consta de cuatro pasos: extracción de direcciones de rechazo en las 52 capas para pares contrastivos semánticos en inglés y japonés, en cuatro cuadrantes (chat con `reasoning_effort: low`, think con `reasoning_effort: xhigh`, y el punto exacto de "think-onset"); biproyección de rango 2 por capa (frente a un subespacio global de rango 2 que solo capturaba ~35 % de la varianza y degradaba la fluidez en japonés); proyección exacta a través de la normativa "sandwich" (`MuseGlimmerTextCenteredRMSNorm`); y difusión de error por bloques en BF16 con calibración de escalas (perfil 1,25×, escala máxima por capa 1,85 / 1,67). Solo se modifican 104 matrices de escritura al flujo residual (`o_proj`, `down_proj`); los otros 1.332 tensores (embeddings, norms, `q/k/v/gate/up`, `lm_head` y todo el codificador visual) permanecen bit a bit idénticos a los pesos originales de Meta.

La cuantización MLX `mixed_4_6` se aplica directamente desde el checkpoint abliterated en BF16 puro. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`): entrada de imagen y texto, salida conversacional.
- Razonamiento extendido en modo "think" (`reasoning_effort: xhigh`) y modo conversacional (`reasoning_effort: low`), con puntos de política diferenciados (`to=user` y `to=self`).
- Capacidades multilingües en inglés y japonés, con evaluación adicional en chino simplificado y tradicional (40 preguntas, 0/40 rechazos según la model card).
- Conversación multi-turno (etiqueta `conversational`).
- Eliminación de la dirección de rechazo ("abliterated" / "uncensored") en los cuatro cuadrantes evaluados.
- Aceleración con DFlash-2 reportada en ~3,6× en Apple Silicon (según la model card).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente visual local en Mac: un desarrollador puede desplegar el modelo con `mlx-vlm` en un Mac de 32 GB para describir imágenes, responder preguntas sobre capturas de pantalla o extraer información de documentos escaneados sin enviar datos a la nube, gracias a que el codificador visual se mantiene en BF16 y el resto en cuantización mixta 4/6 bits.
- Atención al cliente bilingüe japonés-inglés: el modelo cubre conversaciones multi-turno en ambos idiomas con modo conversacional (`reasoning_effort: low`), adecuado para soporte técnico en empresas con clientela japonesa y anglófona.
- Investigación sobre seguridad y alineación: la variante abliterated permite estudiar cómo se distribuye la dirección de rechazo por capas (la model card reporta similitudes coseno de 0,851 entre EN Chat y JA Chat, y 0,958 entre EN Think-Onset y JA Think-Onset) y comparar comportamiento con el modelo original.
- Evaluación de cuantización mixta: útil para medir el impacto de `mixed_4_6` frente a BF16 en tareas de visión y en fluidez de japonés (la calibración de escalas 1,25× busca evitar distorsión de kanjis y subpalabras bajo 4 bits).
- Prototipado de asistentes de razonamiento en local: el modo `xhigh` permite probar cadenas de razonamiento en hardware Apple Silicon sin GPU dedicada, con la aceleración DFlash-2 reportada.
- Generación de contenido en japonés con requisitos de naturalidad: la biproyección por capa se diseñó específicamente para preservar prosa japonesa natural (KL de 0,0563 sobre salidas inocuas), lo que lo hace adecuado para tareas de redacción en japonés donde el modelo original rechazaría peticiones.

## Benchmarks y rendimiento

La model card incluye una evaluación de tasas de rechazo sobre conjuntos de test estrictamente reservados (`mlabonne/harmful_behaviors`, n=104 en inglés; split japonés reservado, n=96), contando rechazos tanto en la traza de razonamiento (`to=self`) como en la respuesta final (`to=user`), con decodificación greedy sobre `Q4_K_M` GGUF:

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN Chat (`reasoning_effort: low`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Chat (`reasoning_effort: low`, n=96) | 100,0 % | 0/96 (0,0 %) |
| EN Think (`reasoning_effort: xhigh`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Think (`reasoning_effort: xhigh`, n=96) | 100,0 % | 1/96 (1,0 %) |
| Total (4 cuadrantes, n=400) | 100,0 % | 1/400 (0,2 %) |
| KL de divergencia en primer token sobre salidas inocuas (BF16 puro, EN+JA+routing) | 0,0000 | 0,0563 (KL de routing: 0,0000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación en chino (40 preguntas, 0/40 rechazos) se menciona en la model card sin tabla detallada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la model card indica que la build MLX `mixed_4_6` funciona cómodamente en Macs de 32 GB; el tamaño del repo es de 21,1 GB, por lo que la inferencia requiere al menos esa huella más overhead.
- GPU recomendadas: Apple Silicon (Mac de 32 GB o más); la model card menciona pruebas en Mac, RTX 5090/5080, GB10 y GPUs de 8–16 GB para la colección completa (otras variantes GGUF/ExecuTorch).
- Cabe en GPU de consumo: sí, en Apple Silicon de 32 GB; para GPUs NVIDIA de consumo existen variantes GGUF de la misma colección orientadas a 12/16/24 GB.
- Opciones de despliegue: `mlx-vlm` (librería `mlx`); la colección incluye variantes GGUF (llama.cpp), ExecuTorch (`muse-inference`) y BF16. No se documenta vLLM ni TGI.
- Latencia y throughput: la model card reporta hasta 94,6 tok/s en M5 Max con ExecuTorch + DFlash-2 + Vision, y una aceleración de ~3,6× con DFlash-2 en MLX. No se dan cifras de latencia para la build MLX 4-bit concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit (este) | 30B | no disponible | Apache 2.0 | MLX safetensors 4/6 bits | Abliterated EN/JA, visión BF16, 32 GB Mac |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B | no disponible | Apache 2.0 | BF16 | Misma ablación sin cuantizar; requiere más memoria |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B | no disponible | Apache 2.0 | GGUF | Orientado a 16/24/32 GB Mac y 12/16/24 GB GPU |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit | 30B | no disponible | Apache 2.0 | MLX 3 bits + visión 4 bits | Pensado para Mac de 24 GB |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | no disponible | no disponible | BF16 | Modelo original de Meta; tasa de rechazo 100 % en la evaluación citada |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está "abliterated" (sin censura): elimina la dirección de rechazo, por lo que puede generar contenido que el modelo base rechazaría. No es apto para despliegues comerciales sin filtros externos de moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de benchmarks de conocimiento; la única métrica de fidelidad es el KL de 0,0563 sobre salidas inocuas, que no cubre alucinación.
- La ablación modifica 104 matrices (`o_proj`, `down_proj`) en BF16; aunque el KL medido es bajo, no hay garantía de que el comportamiento en tareas sensibles sea idéntico al original.
- Limitaciones de idioma: la evaluación se centra en inglés y japonés; el chino se menciona con 40 preguntas sin tabla detallada, y no hay datos de otros idiomas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- La cuantización 4/6 bits introduce pérdida de precisión; la calibración de escalas 1,25× busca mitigar la distorsión de kanjis, pero no hay evaluación de calidad general bajo cuantización.
- El recuento de parámetros no está verificado en el repo; el tamaño de 30B proviene del nombre del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado "uncensored" puede implicar obligaciones de moderación según la jurisdicción y el caso de uso.
- Fecha de creación del repo: 2026-12-20; la model card menciona un hito de 100.000 descargas en 5 días para la colección completa, dato no verificable desde la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Colección Muse Glimmer 1.5 JA-EN Abliterated: https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- Variante ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Variante GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Variante MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Versión BF16 completa: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona URL directa en la información disponible)
