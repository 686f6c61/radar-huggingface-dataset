# tiny-random/lingsante-3.1-flash

## Resumen

`tiny-random/lingsante-3.1-flash` es un checkpoint diminuto de inicialización aleatoria derivado de `inclusionAI/LingSante-3.1-flash`, publicado por el usuario `tiny-random`. No es un modelo entrenado ni destinado a producción: su propósito explícito, según la model card, es servir como artefacto de prueba y depuración para validar el pipeline de inferencia y el soporte de la arquitectura `bailing_hybrid` en SGLang. Su relevancia es, por tanto, puramente instrumental: permite a desarrolladores de infraestructura probar el despliegue de un modelo MoE híbrido con expertos en FP8 por bloques sin necesidad de descargar los 573,78 GB del checkpoint original.

El modelo conserva la topología del modelo base a escala reducida: 16 capas de decodificador, 4 capas densas antes del bloque MoE, 16 expertos enrutados con top-k 8, y una anchura oculta de 128 dimensiones. Los pesos se distribuyen en un único archivo `model.safetensors` de 140,91 MB, con 100.157.120 parámetros totales según los metadatos de safetensors. La arquitectura combina atención KDA (Kimi Delta Attention) con MLA (Multi-head Latent Attention), expertos cuantizados en FP8 E4M3 con bloques de 128x128 y una capa MTP (Multi-Token Prediction).

La ficha se centra en describir el artefacto tal como está publicado. Cualquier dato sobre el modelo base original (licencia, idiomas, benchmarks, contexto de entrenamiento) no está disponible en la información proporcionada, ya que la model card de este repositorio tiny no los reproduce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención KDA + MLA (`bailing_hybrid`), capa MTP |
| Parametros totales | 100.157.120 |
| Parametros activos | no disponible (top-k 8 de 16 expertos enrutados, pero sin recuento de activos publicado) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--context-length 2048`) |
| Tipos de cuantizacion | FP8 E4M3 con bloques 128x128 en expertos; BF16 y F32 en carve-outs del checkpoint; el ejemplo de servicio usa `--dtype bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 140,91 MB) |
| Capas de decodificador | 16 (2 ciclos de grupo KDA-MLA de 8) |
| Capas densas antes de MoE | 4 |
| Expertos enrutados / top-k | 16 / 8 |
| Anchura oculta / densa / experto | 128 / 512 / 512 |
| Cabezas de atención / rango KV LoRA / rango Q LoRA | 8 / 512 / 128 |
| Anchura de cabeza QK nope+RoPE / V | 128+64 / 128 |
| Vocabulario / embeddings atados | 157184 / False |
| Capas MTP | 1 |
| Precisión del checkpoint | FP8 128x128 bloques con carve-outs BF16/F32 |
| Elementos de tensor | 40,50M BF16, 18,30K F32, 59,65M F8_E4M3 |

## Arquitectura y entrenamiento

El modelo replica la arquitectura del base `inclusionAI/LingSante-3.1-flash`: un transformer MoE híbrido que intercala atención KDA (Kimi Delta Attention) con MLA (Multi-head Latent Attention) en grupos de 8 capas, precedido por 4 capas densas antes del bloque de expertos. El bloque MoE contiene 16 expertos enrutados con top-k 8, y se añade una capa MTP (Multi-Token Prediction) para decodificación especulativa. Los expertos están cuantizados en FP8 E4M3 con escala por bloques de 128x128, mientras que algunas porciones del checkpoint se mantienen en BF16 o F32.

No hay entrenamiento: los pesos son de inicialización aleatoria, generados por el script `.meta/create_model.py` con el entorno documentado en `.meta/env.json`. La model card indica que el repositorio fue generado por "GPT-6.1-Sol". No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, ya que el artefacto no ha sido entrenado y la model card del base no se reproduce aquí.

La innovación técnica destacable es la preservación de la estructura `bailing_hybrid` a escala tiny, incluyendo la restricción de que el cuantizador Block-FP8 por token requiere una K de anchura 128, por lo que el checkpoint mantiene anchura oculta 128 y particiones TP de 128. Esto permite validar el camino de código de SGLang para esta arquitectura sin ambigüedades de forma.

## Capacidades

- Generación de texto: el modelo puede producir tokens, pero al tener pesos aleatorios la salida es incoherente y sin valor semántico.
- Servicio vía SGLang: la model card confirma que SGLang sirve la arquitectura `bailing_hybrid` KDA/MLA MoE de forma nativa, y el ejemplo con `sglang serve` está verificado.
- Compatibilidad con tool calling, agentes y razonamiento multi-paso: no disponible (no verificable con pesos aleatorios).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.
- Decodificación especulativa vía capa MTP: la arquitectura incluye 1 capa MTP, pero su funcionamiento efectivo no es verificable con pesos aleatorios.

## Casos de uso

- Validación de despliegue en SGLang: servir el checkpoint con `sglang serve --tp 4 --dtype bfloat16 --attention-backend triton --trust-remote-code --context-length 2048` para comprobar que el backend carga la arquitectura `bailing_hybrid` sin errores. Es el caso de uso principal y está verificado en la model card.
- Pruebas de integración de pipelines CI/CD: usar el checkpoint como fixture en tests automatizados que verifiquen el arranque del servidor, la respuesta a peticiones `/v1/chat/completions` y el apagado limpio, sin consumir GPUs de alta gama ni descargar cientos de GB.
- Depuración de cuantización FP8 por bloques: al conservar expertos en FP8 E4M3 con bloques 128x128 y carve-outs BF16/F32, permite reproducir problemas de carga y escalado de pesos cuantizados en un entorno de 140 MB.
- Desarrollo de kernels y backends de atención: probar implementaciones de KDA y MLA contra una topología real (8 cabezas, rango KV LoRA 512, rango Q LoRA 128) sin necesidad de un clúster H200.
- Verificación de particionado tensor-parallel: el checkpoint está pensado para TP=4 con particiones de 128, lo que permite validar la lógica de reparto de pesos entre GPUs en un entorno pequeño.
- Formación y demos: ilustrar en charlas o documentación la estructura de un MoE híbrido con MTP y FP8 por bloques usando un artefacto ligero y descargable en segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un modelo de inicialización aleatoria, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) sería irrelevante y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 140,91 MB; con overhead de activaciones y caché KV para contexto 2048, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: el ejemplo verificado usa TP=4, por lo que se ha probado en un despliegue multi-GPU; también debería funcionar en una única GPU consumer (RTX 3060, RTX 4060, RTX 4090) ajustando `--tp 1`.
- Cabe en GPU consumer: sí, con margen amplio; el checkpoint completo es de 0,2 GB de repositorio.
- Opciones de despliegue: SGLang es la vía verificada (`sglang serve` con `--trust-remote-code`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible. El modelo es demasiado pequeño para que las cifras sean representativas del base.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros checkpoints tiny de la misma familia `LingSante` ni alternativas directamente comparables con la misma arquitectura `bailing_hybrid`. La comparación con el modelo base `inclusionAI/LingSante-3.1-flash` se limita a los datos de la tabla de la model card:

| Aspecto | LingSante-3.1-flash (base) | tiny-random/lingsante-3.1-flash |
|---|---|---|
| Elementos de tensor | 1,49B BF16, 35,38M F32, 570,63B F8_E4M3 | 40,50M BF16, 18,30K F32, 59,65M F8_E4M3 |
| Archivos safetensors | 573,78 GB (54 archivos) | 140,91 MB (1 archivo) |
| Capas decodificador / grupo KDA-MLA | 72 / 8 | 16 / 8 (dos ciclos) |
| Expertos enrutados / top-k | 512 / 8 | 16 / 8 |
| Anchura oculta / densa / experto | 4096 / 10240 / 1280 | 128 / 512 / 512 |
| Cabezas / rango KV LoRA / Q LoRA | 64 / 512 / 1536 | 8 / 512 / 128 |
| Vocabulario | 157184 | 157184 |
| Capas MTP | 1 | 1 |

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: el modelo no ha sido entrenado y produce salidas sin sentido. No debe usarse para generación real, evaluación de calidad ni producción.
- Sesgos conocidos: no evaluables, al no haber entrenamiento ni datos asociados.
- Riesgo de alucinación: total, en el sentido de que toda la salida es aleatoria y no está anclada a ningún dato.
- Limitaciones de contexto o idioma: no disponible; el ejemplo de servicio fija `--context-length 2048`, pero no se documenta el máximo soportado.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada. Antes de cualquier uso, debe consultarse la licencia del modelo base `inclusionAI/LingSante-3.1-flash`.
- Requiere `--trust-remote-code`: el ejemplo de SGLang lo incluye, lo que implica ejecutar código del repositorio; conviene auditar `.meta/create_model.py` antes de servirlo en entornos sensibles.
- Dependencia de SGLang: no se documenta compatibilidad con otros runtimes; el checkpoint está diseñado para el backend `bailing_hybrid` de SGLang.
- Fecha de creación futura: el repositorio figura creado el 2026-12-09, lo que puede indicar metadatos sintéticos o generados; conviene tratarlo como artefacto de prueba, no como release estable.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/lingsante-3.1-flash
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
