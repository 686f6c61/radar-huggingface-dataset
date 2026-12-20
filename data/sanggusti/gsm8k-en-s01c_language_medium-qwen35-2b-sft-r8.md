# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino (SFT con LoRA) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste por preferencias nativo (serie `s01c_language_medium`). El modelo está entrenado específicamente sobre el conjunto de datos `sanggusti/gsm8k-en-rft` (914 filas, revisión `5c8d0bac`) para mejorar el rendimiento en tareas de razonamiento aritmético del estilo GSM8K en inglés.

Su relevancia radica en que forma parte de un experimento más amplio de transferencia interlingüística: aunque se entrena solo en inglés, se evalúa en varios idiomas de Indonesia (bjn, id, jv, min, su) para medir cómo el ajuste en una lengua de altos recursos afecta al rendimiento en lenguas de bajos recursos. El modelo es un artefacto de investigación, no un modelo de producción, y su licencia MIT permite uso y redistribución sin restricciones comerciales.

Al tratarse de un adaptador LoRA fusionado sobre un modelo base de 2B parámetros con arquitectura textual de la familia Qwen3.5, el tamaño total del repositorio es de 3,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer textual (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 2B (heredados del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en` según la model card); el estudio evalúa también bjn, id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-2B, un transformer de 2B parámetros de la familia Qwen3.5. El entrenamiento se realizó con SFT (supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-en-rft` (914 filas, revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con cobertura 0.914. La configuración LoRA emplea `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección internos `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`. Hiperparámetros: `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True`.

El entrenamiento se enmarca en un estudio de "native preference tuning" con semilla 88 y configuración de serie `s01c_language_medium`. No se documentan detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO adicional. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura de decodificación 0.0 y `max_tokens=2048`, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en inglés, orientada a resolución de problemas aritméticos de tipo GSM8K.
- Razonamiento matemático de varios pasos (el dataset de entrenamiento es GSM8K, problemas de aritmética elemental con solución paso a paso).
- Evaluación documentada en cinco idiomas de Indonesia (bjn, id, jv, min, su) como ancla de transferencia interlingüística, aunque el entrenamiento es exclusivamente en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el razonamiento paso a paso es implícito en la tarea GSM8K.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es textual (`qwen3_5_text`).
- Modo de pensamiento (thinking): no documentado en la model card.

## Casos de uso

- Investigación en transferencia interlingüística: el modelo sirve como punto de comparación para medir cómo el SFT en inglés afecta al rendimiento en lenguas de bajos recursos (bjn, jv, min, su), con métricas de precisión y deltas frente al modelo base ya publicadas.
- Evaluación de técnicas de ajuste por preferencias: útil para reproducir y comparar experimentos de RFT-SFT con LoRA sobre un modelo base pequeño y de licencia permisiva.
- Generación de soluciones aritméticas paso a paso en inglés: el modelo alcanza 0.8036 de precisión en el split nativo `gsm8k-en`, lo que lo hace adecuado para tareas de razonamiento matemático elemental en inglés.
- Prototipado de pipelines de evaluación numérica: el scorer `numeric_match_locale` y el formato de evaluación documentado permiten integrar el modelo en harnesses de evaluación reproducibles con decodificación determinista (temperatura 0.0).
- Base para experimentos de destilación o ajuste adicional: al ser un adaptador LoRA fusionado sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para fine-tuning posterior en otros dominios o idiomas.
- Estudio de robustez multilingüe: los resultados en los splits "round-trip" (rt) permiten analizar la degradación o mejora del modelo cuando las preguntas se traducen de ida y vuelta entre idiomas.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, max_tokens 2048, n=1319, intervalos Wilson 95 %):

| Eval | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| en | nativo (train y eval en inglés) | 0.8036 [0.781, 0.824] | 0.7908 | +1.29 |
| en (pro1) | nativo en reinstanciación pro1 | 0.7574 [0.734, 0.780] | 0.7460 | +1.14 |
| id | ancla en inglés (entrenado en en) | 0.6801 [0.654, 0.705] | 0.6619 | +1.82 |
| id (rt) | split round-trip | 0.7354 [0.711, 0.759] | ? | ? |
| bjn | ancla en inglés | 0.3692 [0.344, 0.396] | 0.3450 | +2.43 |
| bjn (rt) | split round-trip | 0.6467 [0.621, 0.672] | ? | ? |
| jv | ancla en inglés | 0.2835 [0.260, 0.308] | 0.2350 | +4.85 |
| jv (rt) | split round-trip | 0.6785 [0.653, 0.703] | ? | ? |
| min | ancla en inglés | 0.2987 [0.275, 0.324] | 0.2775 | +2.12 |
| min (rt) | split round-trip | 0.6391 [0.613, 0.665] | ? | ? |
| su | ancla en inglés | 0.2737 [0.250, 0.298] | 0.2441 | +2.96 |
| su (rt) | split round-trip | 0.6785 [0.653, 0.703] | ? | ? |

Los deltas frente al modelo base son positivos en todos los casos con referencia disponible, con mejoras más pronunciadas en jv (+4.85) y su (+2.96). No se han publicado comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2B parámetros en safetensors (repo de 3,9 GB), la inferencia en fp16 requiere aproximadamente 4-5 GB de VRAM; en cuantización de 8 bits, en torno a 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070 y superiores; también en GPUs integradas con cuantización agresiva.
- Opciones de despliegue: transformers (biblioteca declarada en la model card); vLLM, llama.cpp, Ollama y TGI son compatibles con modelos Qwen3.5 en safetensors/GGUF, aunque no se documentan explícitamente para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B SFT LoRA) | 2B | no disponible | 0.8036 (nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0.7908 (nativo) | no disponible en la ficha | Hugging Face |
| Modelos de la serie s01c_language_medium | 2B | no disponible | no disponible | MIT | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables externos (por ejemplo, otros modelos de 2B como Gemma-2-2B o Llama-3.2-1B) en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para uso en producción.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en inglés sobre GSM8K, puede presentar sesgos hacia problemas aritméticos de estilo escolar y vocabulario limitado.
- Riesgo de alucinación: no evaluado en la información proporcionada; el entrenamiento sobre GSM8K con solución paso a paso puede inducir respuestas plausibles pero incorrectas en problemas fuera de distribución.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento es exclusivamente en inglés y el rendimiento en lenguas de Indonesia es bajo en el ancla en inglés (0.27-0.37 en jv, min, su, bjn), aunque mejora en los splits round-trip (0.64-0.74).
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial; no obstante, el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el checkpoint es un LoRA fusionado sobre el modelo base; no se documentan cuantizaciones oficiales, ni latencias, ni pruebas de seguridad. Los intervalos de confianza Wilson indican una incertidumbre de ±2-3 puntos porcentuales en las métricas de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-en-pro1`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-rt`, `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-bjn-rt`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-rt`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-min-rt`, `sanggusti/gsm8k-su`, `sanggusti/gsm8k-su-rt` (disponibles en Hugging Face bajo el mismo autor)
- Paper, blog o demo: no disponibles en la información proporcionada.
