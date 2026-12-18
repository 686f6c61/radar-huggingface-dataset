# shadowpa0327/NemoChonk-Nano-95B-A7B-hibana-w3

## Resumen

NemoChonk-Nano-95B-A7B-hibana-w3 es un checkpoint cuantizado a 3 bits (W3) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario shadowpa0327. No es un modelo entrenado desde cero, sino una versión comprimida mediante GPTQ con calibración específica ("Hibana W3") que reduce el tronco (trunk) del modelo a 3,25 bits por peso usando un codebook Lloyd-Max de 8 niveles en E4M3 y escalas de grupo E4M3 cada 32 pesos. El checkpoint ocupa 1,26 GiB y contiene 200 tensores `.safetensors` correspondientes a las 200 proyecciones del tronco, manteniendo el LM head en FP8 y los expertos MoE enrutados en MXFP4.

El modelo base es un MoE de 95B parámetros totales con 7B activos (A7B), lo que lo sitúa en la categoría de modelos grandes pero eficientes en inferencia. La relevancia de esta publicación radica en que demuestra una metodología de cuantización agresiva (3 bits) con calibración on-policy y evaluación de fidelidad de decodificación frente a la referencia BF16, un enfoque útil para desplegar modelos MoE de gran tamaño en hardware con VRAM limitada.

La información disponible es limitada: no hay datos sobre idiomas soportados, benchmarks estándar ni pipeline declarado. La mayoría de los datos técnicos provienen de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con capas GDP, Sparse MQA, FFN Dense Clamped-ReLU^2 y Shortcut MoE) |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (A7B, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3 GPTQ (3,25 bits/peso, codebook Lloyd-Max 8 niveles E4M3, escalas de grupo E4M3 cada 32 pesos); LM head en FP8; expertos MoE enrutados en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (200 archivos + manifest.json con SHA-256) |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un MoE de 95B parámetros totales y 7B activos. La model card describe la composición del tronco cuantizado: 32 capas GDP con proyecciones `mixer.qkvz` [18432, 3072] y `mixer.out` [3072, 1536]; 8 capas Sparse MQA con `mixer.wqkv` [4608, 3072] y `mixer.wo` [3072, 4096]; 4 FFN densas Clamped-ReLU^2 con `ffn.w1` [12288, 3072] y `ffn.w2` [3072, 12288]; y 28 capas Shortcut MoE fijas con `moe.routed_down` [768, 3072], `moe.routed_up` [3072, 768], `shared_experts.w1` [4096, 3072] y `shared_experts.w2` [3072, 4096].

La cuantización se realizó con GPTQ columna a columna (`damping=0.01`) usando covarianzas de activación exactas en FP32 (`H = sum(x^T x)`) recogidas sobre los pesos del tronco en BF16 exacto. El dataset de calibración es `shadowpa0327/NemoChonk-Nano-QAD-SelfOutputs`, con 256 trayectorias on-policy estratificadas (320.910 tokens) balanceadas entre 12 fuentes del dataset y 3 niveles de esfuerzo de razonamiento (`low`, `high`, `max`), más 16 sondas held-out no vistas (27.092 tokens). El error relativo de salida en las sondas held-out se redujo 3,00x frente al redondeo más cercano (de 0,01252 a 0,00417 de media). No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento (el modelo base incluye niveles de esfuerzo de razonamiento `low`, `high`, `max`, según el dataset de calibración).
- Capacidad de decodificación con fidelidad verificada frente a la referencia BF16: 93,75% de acuerdo Top-1 y 99,22% Top-5 en el modo W3 completo; 94,53% Top-1 y 99,22% Top-5 en el modo con proyecciones enrutadas en FP8.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base es de tipo MoE con niveles de esfuerzo de razonamiento.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue de un MoE de 95B en hardware con VRAM limitada: el checkpoint de 1,26 GiB del tronco permite cargar las proyecciones cuantizadas a 3 bits junto con el LM head en FP8 y los expertos en MXFP4, reduciendo drásticamente el espacio de almacenamiento y memoria frente al modelo en BF16.
- Investigación en cuantización de modelos MoE: el checkpoint sirve como referencia reproducible de una metodología GPTQ con calibración on-policy y evaluación de fidelidad de decodificación (Top-1/Top-5, KL, coseno de logits) frente a la referencia BF16.
- Evaluación de técnicas de compresión extrema (3 bits) en arquitecturas con capas GDP, Sparse MQA y Shortcut MoE: permite medir el impacto de la cuantización por tipo de capa y comparar modos (W3 completo frente a proyecciones enrutadas en FP8).
- Fine-tuning o adaptación posterior sobre un tronco cuantizado: al mantener el LM head en FP8 y los expertos en MXFP4, el checkpoint puede integrarse en pipelines de investigación que estudien adaptación sobre pesos de baja precisión.
- Benchmarking de fidelidad de decodificación: los datos de la model card (93,75% Top-1, 99,22% Top-5, KL medio 0,08766 en W3 completo; 94,53% Top-1, KL 0,05238 con proyecciones enrutadas en FP8) permiten validar implementaciones de inferencia propias contra la referencia publicada.
- Reproducción de la calibración: el dataset `shadowpa0327/NemoChonk-Nano-QAD-SelfOutputs` y el script `hibana/weights/nemochonk_w3_calibrate.py` permiten reproducir el proceso de cuantización con los mismos hiperparámetros (`damping=0.01`, 256 trayectorias, 320.910 tokens).

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de decodificación frente a la referencia BF16 (tronco BF16 + LM head BF16) sobre 128 posiciones held-out no vistas (16 trayectorias QAD no vistas × 8 pasos de decodificación teacher-forced de un token):

| Modo | Top-1 Agreement | Top-5 Agreement | KL mean | KL median | Logit Cosine |
|---|---:|---:|---:|---:|---:|
| NF12 baseline (FP8 LM head) | 94,53% | 100,00% | 0,00503 | 0,00036 | 0,99853 |
| W3 Trunk (200) + FP8 LM | 93,75% | 99,22% | 0,08766 | 0,00368 | 0,97830 |
| W3 Trunk (144, FP8 routed_proj) + FP8 LM | 94,53% | 99,22% | 0,05238 | 0,00276 | 0,98542 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint del tronco ocupa 1,26 GiB en disco (200 tensores `.safetensors`); el LM head en FP8 y los expertos MoE enrutados en MXFP4 añaden memoria adicional no cuantificada en la información disponible. No se puede estimar la VRAM total de inferencia sin conocer el tamaño completo del LM head y de los expertos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño total del modelo base (95B parámetros) y de la memoria necesaria para LM head y expertos.
- Opciones de despliegue: no disponible. El formato safetensors y la cuantización GPTQ sugieren compatibilidad con frameworks que soporten GPTQ, pero no se especifica ninguno (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este checkpoint con alternativas concretas. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95B/7B activos, pero no se han proporcionado datos de benchmarks, contexto ni licencia de ese modelo base en la información disponible.

| Aspecto | NemoChonk-Nano-95B-A7B-hibana-w3 | Modelo base (NemoChonk-Nano-95B-A7B-Preview) | Alternativas |
|---|---|---|---|
| Parametros | 95B totales / 7B activos | 95B totales / 7B activos | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | Fidelidad de decodificación: 93,75% Top-1 (W3 completo) | Referencia BF16 | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face (0 descargas, 0 likes) | Hugging Face | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo base no tiene documentación de evaluación en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- Caveats para producción: el checkpoint es una cuantización de 3 bits con pérdida de fidelidad medible (KL medio 0,08766 en W3 completo frente a 0,00503 del baseline FP8; Top-1 de 93,75% frente a 94,53%). El modo con proyecciones enrutadas en FP8 (`HIBANA_NEMOCHONK_W3_ROUTED_PROJ=0`) mejora la fidelidad (Top-1 94,53%, KL 0,05238) a costa de mayor memoria. El repo tiene 0 descargas y 0 likes, y la fecha de creación es 2026-12-18, por lo que no hay evidencia de uso en producción. No se especifican frameworks de inferencia compatibles ni requisitos de hardware.
- El checkpoint contiene solo el tronco cuantizado (200 proyecciones); el LM head y los expertos MoE enrutados se mantienen en FP8 y MXFP4 respectivamente, por lo que no es un checkpoint autónomo completo sin el modelo base y los componentes adicionales.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/shadowpa0327/NemoChonk-Nano-95B-A7B-hibana-w3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset de calibración: https://huggingface.co/datasets/shadowpa0327/NemoChonk-Nano-QAD-SelfOutputs
- Script de calibración mencionado: `hibana/weights/nemochonk_w3_calibrate.py` (no se proporciona URL)
