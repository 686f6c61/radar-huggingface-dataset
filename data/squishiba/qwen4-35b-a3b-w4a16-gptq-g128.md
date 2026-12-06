# Squishiba/Qwen4-35B-A3B-W4A16-GPTQ-g128

## Resumen

Qwen4-35B-A3B-W4A16-GPTQ-g128 es una cuantización de solo pesos a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Squishiba. Se trata de un transformer de tipo mezcla de expertos (MoE) con arquitectura `qwen4_moe` (clase `Qwen4MoeForConditionalGeneration`), diseñado para generación de texto e imagen-a-texto. La cuantización aplica GPTQ simétrico int4 con grupo de 128 exclusivamente a los pesos de los expertos enrutados, manteniendo el resto de componentes en BF16.

La relevancia de esta ficha radica en que reduce el peso residente en GPU del modelo de lenguaje de aproximadamente 70 GB (BF16) a unos 21 GB medidos, lo que hace viable el despliegue en hardware más modesto. El modelo base cuenta con 56.823.261.843 parámetros totales según los safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parámetros totales y 3 mil millones activos por token; esta discrepancia no queda aclarada en la información disponible.

La publicación es muy reciente (diciembre de 2026), con cero descargas y cero likes, y el propio autor advierte que solo se ha servido en hardware AMD (MI100, gfx908) con un fork de vLLM, sin pruebas en vLLM upstream sobre NVIDIA. El soporte para la arquitectura Qwen4 MoE llegó a la rama `main` de vLLM el 4 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`, `Qwen4MoeForConditionalGeneration`) con atención lineal, expertos compartidos, enrutadores, torre de visión, MTP y tabla de embeddings n-gram PLE |
| Parámetros totales | 56.823.261.843 (según safetensors); la nomenclatura indica 35B totales / 3B activos, discrepancia no aclarada |
| Parámetros activos | 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ int4 simétrico, W4A16, grupo 128, escalas BF16, formato `pack-quantized` de compressed-tensors; solo expertos enrutados cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors `pack-quantized`), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención lineal, expertos compartidos y enrutadores, torre de visión para entrada de imagen, componente MTP (multi-token prediction) y una tabla de embeddings n-gram PLE. Los expertos enrutados representan aproximadamente el 93% de los parámetros del modelo de lenguaje. La cuantización GPTQ se aplica únicamente a estos expertos enrutados, mientras que atención, atención lineal, expertos compartidos, enrutadores, embeddings, lm_head, la tabla PLE, MTP y la torre de visión se mantienen en BF16.

El proceso de cuantización empleó GPTQ con Hessianas por experto (gate/up comparten la Hessiana de entrada; down tiene la suya propia), damping 0.01, bloque 128, grupos contiguos sin act-order ni g_idx, y propagación capa a capa a través de las capas ya cuantizadas. La calibración usó 256 muestras de 2048 tokens de `ultrachat_200k` `train_sft`. Los expertos con menos de 16 tokens de calibración recurrieron a round-to-nearest: 147 casos sobre 40 capas × 256 expertos. GPTQ redujo el error de reconstrucción de salida MoE a 0,44× el de round-to-nearest (media geométrica sobre 40 capas; peor capa 0,54×). No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja compatible con endpoints estilo OpenAI (`chat_template.jinja`, plantilla `tokenizer-compat` de Qwen).
- Entrada de imagen y generación de texto (pipeline `image-text-to-text`); la torre de visión se conserva en el checkpoint y puede activarse omitiendo `--language-model-only`.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque la arquitectura base lo permite.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Componente MTP (multi-token prediction) presente en el checkpoint, aunque el autor indica que las mediciones de rendimiento se hicieron con MTP desactivado.

## Casos de uso

- Despliegue de un MoE multimodal en hardware con VRAM limitada: gracias a la reducción a ~21 GB de pesos residentes en GPU (texto, MTP off, tabla PLE en memoria host), permite servir un modelo de 56.800 millones de parámetros totales en GPUs de 24-48 GB, algo inviable en BF16.
- Servicio de chat conversacional vía API compatible con OpenAI: la inclusión de `chat_template.jinja` permite exponer el modelo en endpoints estilo OpenAI con `vllm serve`, integrándolo en aplicaciones existentes sin adaptadores adicionales.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede recibir imágenes y generar descripciones o respuestas textuales, útil para tareas de image-to-text en pipelines documentales.
- Experimentación e investigación en cuantización de MoE: el checkpoint documenta con detalle la metodología GPTQ por experto, los fallbacks a round-to-nearest y las métricas KL, lo que lo convierte en referencia para estudiar el impacto de la cuantización selectiva de expertos enrutados.
- Inferencia de bajo coste en clústeres AMD: es uno de los pocos checkpoints Qwen4 MoE probados en MI100 (gfx908) con vLLM, con ~19 tok/s a 1 stream y ~107 tok/s agregados a 8 streams, adecuado para entornos con GPUs AMD.
- Evaluación comparativa de métodos de cuantización: al existir una variante AWQ g128 del mismo pipeline, permite comparar GPTQ frente a AWQ sobre el mismo modelo base con métricas de perplejidad y acuerdo top-1.

## Benchmarks y rendimiento

El autor proporciona una evaluación de calidad de cuantización sobre 64 conversaciones de `HuggingFaceH4/ultrachat_200k` `test_sft` (seed 42, 73.010 tokens), con teacher forcing y KL sobre vocabulario completo:

| Variante | Bits/peso experto | NLL (assistant) | PPL (assistant) | KL(bf16‖quant), assistant | KL, todos los tokens | Acuerdo top-1, assistant |
|---|---|---|---|---|---|---|
| BF16 (referencia) | 16 | 1,0432 | 2,838 | 0 | 0 | 1,000 |
| Este repo (GPTQ g128) | 4,125 | 1,0483 | 2,853 | 0,0220 | 0,0875 | 0,953 |
| AWQ g128 (mismo pipeline) | 4,125 | 1,0540 | 2,869 | 0,0318 | 0,1105 | 0,940 |

La perplejidad sobre tokens del asistente aumenta un +0,5% frente a BF16. El autor advierte que es una evaluación pequeña y de un solo dominio, y que no se han ejecutado benchmarks downstream (MMLU, GSM8K, contexto largo, agentic). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21 GB para los pesos del modelo de lenguaje en GPU (medido, solo texto, MTP off, tabla PLE en memoria host). El repo completo ocupa 65,8 GB en disco.
- La tabla de embeddings n-gram PLE ocupa ~41 GB en BF16 y normalmente se mantiene en memoria host, no en VRAM.
- GPUs probadas: AMD MI100 (gfx908) con un fork de vLLM. El autor indica que no se ha probado en vLLM upstream sobre NVIDIA.
- GPU consumer: con ~21 GB de pesos, encajaría en GPUs de 24 GB (RTX 3090, RTX 4090) y superiores, aunque no hay pruebas publicadas en estas tarjetas.
- Opciones de despliegue: vLLM (rama `main` desde 2026-12-04, PR vllm-project/vllm#71659; no incluido en v0.34.0). Comando: `vllm serve <this-repo> --trust-remote-code --language-model-only`. La compatibilidad con llama.cpp, Ollama o TGI no está confirmada.
- Rendimiento medido en MI100: ~19 tok/s a 1 stream y ~107 tok/s agregados a 8 streams. Latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B W4A16 GPTQ g128) | 56,8B totales (3B activos según nomenclatura) | no disponible | GPTQ int4 g128, W4A16 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,8B totales | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Variante AWQ g128 del mismo pipeline | 56,8B totales | no disponible | AWQ int4 g128 | Apache-2.0 | Mencionada en la model card, sin enlace |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Evaluación de calidad limitada: solo 64 conversaciones de un único dominio (`ultrachat_200k`); sin benchmarks downstream (MMLU, GSM8K, contexto largo, agentic).
- Sin pruebas en vLLM upstream ni en NVIDIA: el checkpoint solo se ha servido en AMD MI100 (gfx908) con un fork de vLLM. El rendimiento en producción con vLLM oficial sobre NVIDIA es desconocido.
- Requiere vLLM `main` posterior al 2026-12-04; no funciona con la release v0.34.0.
- La tabla PLE (~41 GB en BF16) debe residir en memoria host, lo que eleva los requisitos de RAM del servidor.
- Discrepancia entre el nombre "35B-A3B" y los 56,8 mil millones de parámetros de los safetensors; no aclarada en la información.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar el `LICENSE` incluido.
- Checkpoint con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Los expertos con menos de 16 tokens de calibración (147 casos) usan round-to-nearest en lugar de GPTQ, lo que puede introducir mayor error en esos expertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Squishiba/Qwen4-35B-A3B-W4A16-GPTQ-g128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- PR de soporte Qwen4 MoE en vLLM: vllm-project/vllm#71659 (rama `main`, 2026-12-04)
- Dataset de evaluación: `HuggingFaceH4/ultrachat_200k`
