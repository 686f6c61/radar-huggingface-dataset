# Xylolabs/LingSante-3.1-air-VL-NVFP4

## Resumen

LingSante-3.1-air-VL-NVFP4 es una compilación cuantizada en NVFP4 (formato FP4 E2M1 con escalas FP8 E4M3 por grupo de 16) del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por Xylolabs. Se trata de un modelo MoE (mixture of experts) con 512 expertos enrutados por capa en las capas 2 a 41, con capacidad de entrada imagen-texto y salida textual (pipeline `image-text-to-text`), orientado a generación de texto e interacción conversacional multimodal.

La relevancia de esta compilación reside en que reduce el peso total a 76,08 GB manteniendo en BF16 sin pérdidas todos los tensores no expertos (codificador visual, proyector multimodal, capas densas 0 y 1, atención KDA y Gated MLA, expertos compartidos, routers, embeddings y `lm_head`), mientras cuantiza únicamente las 61.440 proyecciones de expertos MoE. El proceso emplea calibración OBS/GPTQ con escalas globales unificadas por experto para compatibilidad con FusedMoE de vLLM.

El modelo está pensado para despliegue en infraestructura con aceleración FP4 (por ejemplo, GPU Blackwell o entornos vLLM que soporten `compressed-tensors` con NVFP4) y se distribuye bajo licencia MIT a partir de la revisión `1f398c93` del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atención KDA y Gated MLA (tipo `bailing_moe_v3_vl`) |
| Parámetros totales | no disponible (el recuento del repo no está verificado y no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4: FP4 E2M1 con escalas FP8 E4M3 por grupo de 16 en proyecciones de expertos MoE; BF16 sin pérdidas en el resto de tensores |
| Idiomas soportados | no disponible (la calibración se realizó sobre un corpus bilingüe, sin especificar idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, `compressed-tensors` `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 512 expertos enrutados por capa entre las capas 2 y 41, atención KDA y Gated MLA, capas densas en las posiciones 0 y 1, expertos compartidos, routers y un codificador visual con proyector lineal (`model.visual.*` y `linear_proj.*`, 333 tensores). La compilación cuantiza las 61.440 proyecciones de expertos (`gate_proj`, `up_proj`, `down_proj`) a FP4 E2M1 con escalas FP8 E4M3 por grupo de 16, usando escalas globales unificadas por experto (`w1_weight_global_scale == w3_weight_global_scale`) para compatibilidad exacta con el FusedMoE de vLLM, y tensores `input_global_scale` calibrados por proyección para ejecución W4A16 y W4A4.

La calibración se realizó con OBS/GPTQ sobre un corpus bilingüe. Los 1.123 tensores no expertos se copian bit a bit en BF16 desde la revisión `1f398c93` del modelo base. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e interacción conversacional multi-turno.
- Entrada multimodal imagen-texto (`image-text-to-text`): el codificador visual y el proyector se mantienen en BF16.
- Razonamiento y respuesta a instrucciones (etiquetas think mencionadas en el ecosistema del modelo base, no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la calibración usó un corpus bilingüe sin especificar idiomas.
- Ejecución W4A16 y W4A4 con `compressed-tensors` NVFP4 en vLLM.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con imágenes adjuntas (capturas, documentos, productos) gracias al codificador visual en BF16 y a la naturaleza conversacional del pipeline `image-text-to-text`.
- Análisis de documentos e imágenes en producción: al mantener el proyector y el codificador visual sin cuantizar, es adecuado para tareas de extracción de información de capturas y diagramas con menor degradación que si se cuantizara la torre visual.
- Despliegue en vLLM con aceleración FP4: la compilación está preparada para `vllm serve Xylolabs/LingSante-3.1-air-VL-NVFP4 --trust-remote-code`, con escalas globales unificadas que garantizan compatibilidad con FusedMoE.
- Evaluación de cuantización en pipelines de investigación: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar KL y top-1 frente a RTN NVFP4 y frente al checkpoint BF16 en WikiText-2, Chat y textos held-out.
- Servicio de chat multimodal con presupuesto de memoria ajustado: el peso de 76,08 GB permite planificar el despliegue en nodos con memoria agregada suficiente, manteniendo la calidad de las capas no expertas.
- Integración en entornos con soporte de `compressed-tensors`: útil para equipos que ya operan modelos cuantizados en NVFP4 y quieren añadir un modelo MoE multimodal sin cambiar el stack de inferencia.

## Benchmarks y rendimiento

Datos de precisión frente al checkpoint BF16 del modelo base (posiciones 256..510), publicados en la model card:

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 76,08 GB | 0,072730 | 91,38% | 0,023648 | 95,23% | 0,035247 | 93,47% | 0,043875 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 76,08 GB | 0,136103 | 88,28% | 0,041655 | 93,42% | 0,065250 | 90,42% | 0,081002 | 7/7 |
| RTN NVFP4 mismo tamaño (W4A16) | 76,08 GB | 0,086580 | 90,92% | 0,030016 | 94,08% | 0,045153 | 91,75% | 0,053916 | - |
| RTN NVFP4 mismo tamaño (W4A4) | 76,08 GB | 0,147897 | 87,73% | 0,047137 | 92,84% | 0,075950 | 89,33% | 0,090328 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 76,08 GB en 16 shards safetensors; la VRAM de inferencia debe cubrir los pesos más la caché KV y las activaciones, no cuantificadas en la información disponible.
- Aceleración recomendada: GPU con soporte nativo de FP4 (por ejemplo, generación Blackwell) para aprovechar NVFP4; en GPUs sin FP4 el rendimiento será inferior o requerirá emulación.
- No cabe en GPU de consumo habitual (RTX 4090 con 24 GB, etc.) por el tamaño del checkpoint; requiere nodos multi-GPU o GPUs de centro de datos (A100/H100/Blackwell con memoria agregada suficiente).
- Despliegue: vLLM con `--trust-remote-code` y soporte de `compressed-tensors` NVFP4; no se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LingSante-3.1-air-VL-NVFP4 | no disponible (76,08 GB en disco) | no disponible | NVFP4 (expertos MoE), BF16 resto | MIT | Hugging Face |
| inclusionAI/LingSante-3.1-air-VL (BF16) | no disponible | no disponible | BF16 | MIT (según metadatos del repo derivado) | Hugging Face |
| RTN NVFP4 mismo tamaño (referencia de la model card) | no disponible | no disponible | NVFP4 RTN | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (MoE multimodal de tamaño comparable).

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación medible: Mean KL de 0,043875 en W4A16 y 0,081002 en W4A4 frente al BF16, con top-1 de 91,38% y 88,28% en WikiText-2 respectivamente.
- La ejecución W4A4 degrada más que W4A16; para tareas sensibles a precisión se recomienda W4A16.
- No se especifican idiomas soportados ni evaluación multilingüe; la calibración fue bilingüe sin detallar idiomas.
- No hay información sobre sesgos, alucinación ni evaluación de seguridad del modelo base en la documentación proporcionada.
- Requiere `--trust-remote-code` y código personalizado (`bailing_moe_v3_vl`), lo que implica revisar el código antes de desplegar en producción.
- El soporte de tool calling, agentes y contexto largo no está verificado en esta ficha.
- La licencia MIT del repo derivado no garantiza que el modelo base tenga las mismas condiciones; conviene verificar la licencia de inclusionAI/LingSante-3.1-air-VL antes de uso comercial.
- El recuento de parámetros del repo no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Revisión del modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL/tree/1f398c937d6069994a156689636832c47d8c09be
- Repositorio de herramientas de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md
- CSV de precisión (referenciado en la model card): accuracy-by-size.csv
