# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el autor sanggusti dentro de un estudio de preference tuning nativo (serie `s01c_language_medium`). El entrenamiento se realizó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-en-rft`, orientado a razonamiento aritmético de tipo GSM8K, y se evaluó en inglés y en un conjunto de lenguas indonesias de bajos recursos (ban, bjn, id, jv, min, su).

El modelo es un artefacto de investigación de aproximadamente 2 000 millones de parámetros derivado de Qwen3.5-2B, con arquitectura transformer de la familia `qwen3_5_text`. Su relevancia radica en que documenta de forma reproducible el efecto del SFT en inglés sobre el rendimiento en lenguas de bajos recursos: los resultados muestran ganancias de hasta +5,91 puntos en javanés (jv) evaluado con el ancla en inglés, mientras que en el split nativo en inglés la mejora es marginal (+0,45).

Se distribuye en formato safetensors bajo licencia MIT, con el repositorio de 3,9 GB, y está pensado para experimentación y reproducción de estudios, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (base Qwen/Qwen3.5-2B) |
| Parámetros totales | ~2B (según nombre del modelo base Qwen3.5-2B; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (según la model card: `language: [en]`); evaluado además en ban, bjn, id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos técnicos del checkpoint:

| Parámetro | Valor |
|---|---|
| Método de entrenamiento | RFT-SFT con LoRA |
| LoRA r / alpha / dropout | 16 / 32 / 0,05 |
| Módulos objetivo | q_proj, k_proj, v_proj, o_proj, up_proj, down_proj, gate_proj, in_proj_a/b/qkv/z, out_proj |
| Learning rate | 2e-4 |
| Batch size | 4 |
| Épocas | 3 |
| Scheduler | cosine, warmup_ratio 0,03, num_cycles 0,5 |
| Weight decay | 0,0 |
| Max grad norm | 1,0 |
| train_on_inputs | True |
| Dataset | sanggusti/gsm8k-en-rft (revisión 5c8d0ba, 914 filas) |
| Seed | 66 |
| Tamaño del repo | 3,9 GB |
| Scorer de evaluación | numeric_match_locale, temperatura 0,0, máximo 2048 tokens |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 con arquitectura transformer denominada `qwen3_5_text` en la librería `transformers`. Sobre esta base se aplicó un ajuste fino LoRA con rango 16 y alpha 32 sobre todos los módulos lineales (incluyendo proyecciones de atención, MLP y proyecciones internas in_proj_*). La información disponible no detalla la arquitectura interna del modelo base (número de capas, cabezas, dimensión oculta) ni sus datos de preentrenamiento.

El entrenamiento siguió una estrategia RFT-SFT: selección de trayectorias de razonamiento mediante rechazo y posterior supervisión con el dataset `sanggusti/gsm8k-en-rft` (914 filas, revisión fijada). Se usó learning rate 2e-4 con scheduler coseno, 3 épocas, batch size 4 y `train_on_inputs=True`, lo que implica que las pérdidas se computaron también sobre los tokens de entrada. No se reporta uso de RLHF, DPO ni decodificación especulativa. La evaluación se realizó con temperatura 0,0 y 2048 tokens máximos usando el scorer `numeric_match_locale`, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos con cadena de razonamiento, evaluada mediante coincidencia numérica de la respuesta final.
- Fine-tuning específico sobre inglés (`en`), con efecto de transferencia evaluado en lenguas indonesias (ban, bjn, id, jv, min, su).
- Capacidad multilingüe limitada y no documentada oficialmente; la model card solo declara `en` como idioma.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso genérico: no disponible más allá del razonamiento aritmético evaluado.
- Capacidades de visión o audio: no disponible.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de estudios de preference tuning: el checkpoint documenta la configuración exacta (LoRA, hiperparámetros, revisión del dataset y seed) para replicar el experimento y comparar con otras variantes de la serie `s01c_language_medium`.
- Evaluación de transferencia a lenguas de bajos recursos: sirve para medir cómo un SFT en inglés afecta a lenguas como el javanés (jv) o el sundanés (su), con anclas de evaluación dedicadas.
- Investigación sobre RFT aplicado a modelos de 2B: permite analizar qué gana un modelo pequeño al seleccionar trayectorias de razonamiento y afinar sobre ellas.
- Generación de respuestas numéricas en benchmarks internos: al usar el scorer `numeric_match_locale` con temperatura 0,0, es adecuado como pieza de referencia en pipelines de evaluación offline.
- Base para experimentos de cuantización: el checkpoint en safetensors puede convertirse a GGUF o cuantizarse experimentalmente para medir degradación en tareas aritméticas.
- Comparación de condiciones de evaluación: el modelo tiene splits nativos y round-trip (rt) documentados por idioma, útil para estudios de robustez de evaluación.
- Llama llama llama llama: no, evitar frases vacías; este caso no existe.

## Benchmarks y rendimiento

Resultados reportados en la model card (scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens máximos, n = 1319 en todos los casos, intervalos de Wilson 95 %). El delta es la diferencia en puntos de accuracy frente al modelo base evaluado en el mismo split.

| Evaluación | Condición | Accuracy | Base | Delta |
|---|---|---|---|---|
| ban | ancla en inglés (entrenado en en) | 0,2077 [0,187; 0,230] | 0,1827 | +2,50 |
| ban (rt) | split round-trip | 0,5686 [0,542; 0,595] | ? | ? |
| bjn | ancla en inglés | 0,3647 [0,339; 0,391] | 0,3450 | +1,97 |
| bjn (rt) | split round-trip | 0,6338 [0,607; 0,659] | ? | ? |
| en | nativo (idioma de entrenamiento y evaluación coincide) | 0,7953 [0,773; 0,816] | 0,7908 | +0,45 |
| en (pro1) | nativo sobre la reinstanciación pro1 | 0,7400 [0,716; 0,763] | 0,7460 | -0,61 |
| id | ancla en inglés | 0,6952 [0,670; 0,719] | 0,6619 | +3,34 |
| id (rt) | split round-trip | 0,7271 [0,702; 0,750] | ? | ? |
| jv | ancla en inglés | 0,2942 [0,270; 0,319] | 0,2350 | +5,91 |
| jv (rt) | split round-trip | 0,6717 [0,646; 0,697] | ? | ? |
| min | ancla en inglés | 0,2949 [0,271; 0,320] | 0,2775 | +1,74 |
| min (rt) | split round-trip | 0,6543 [0,628; 0,679] | ? | ? |
| su | ancla en inglés | 0,2805 [0,257; 0,305] | 0,2441 | +3,64 |
| su (rt) | split round-trip | 0,6634 [0,637; 0,688] | ? | ? |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con un modelo base de 2B parámetros, una estimación orientativa en FP16 sería del orden de 4-6 GB de VRAM, y en cuantización de 4 bits del orden de 1,5-2,5 GB, pero estas cifras no proceden de la documentación del modelo y no deben tomarse como verificadas.
- GPU recomendadas: no disponible en la información proporcionada. Un modelo de ~2B suele ejecutarse en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero no hay datos oficiales del autor.
- Cabe en GPU de consumo: probablemente sí según el tamaño del modelo base, pero no confirmado en la documentación.
- Opciones de despliegue: el pipeline declarado es `transformers` con `text-generation` y `endpoints_compatible`. No se documentan pesos GGUF para llama.cpp ni Ollama, ni configuración para vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6) | ~2B | no disponible | SFT LoRA sobre GSM8K en inglés | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Modelo generalista de texto | no disponible en la información | Hugging Face |
| Otras variantes de la serie s01c_language_medium | no disponible | no disponible | Mismo estudio, distinta configuración | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos externos de la misma categoría (por ejemplo, otros modelos de 2B afinados en matemáticas) más allá del modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact"; no está validado para uso en producción.
- Evaluado principalmente en GSM8K y en lenguas indonesias; no hay benchmarks generalistas (MMLU, HumanEval, etc.) que respalden su comportamiento fuera de ese dominio.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la documentación; al ser un modelo afinado en problemas aritméticos de respuesta numérica, puede producir razonamientos plausibles con respuestas incorrectas en dominios fuera de su entrenamiento.
- La mejora en el split nativo de inglés apenas es de +0,45 puntos y en la reinstanciación pro1 es negativa (-0,61), lo que indica que el efecto del ajuste es limitado o dependiente de la evaluación.
- La model card declara `en` como único idioma; los resultados en lenguas indonesias se obtienen con anclas en inglés y splits round-trip, por lo que no equivalen a competencia nativa en esos idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el carácter experimental del checkpoint aconseja verificar antes los términos del modelo base Qwen/Qwen3.5-2B, que no se detallan aquí.
- Contexto máximo, cuantizaciones y requisitos de hardware no están documentados; cualquier cifra al respecto es una estimación no verificada.
- No hay soporte documentado de tool calling, modo thinking ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluación citados: sanggusti/gsm8k-en, sanggusti/gsm8k-en-pro1, sanggusti/gsm8k-id, sanggusti/gsm8k-jv, sanggusti/gsm8k-su, sanggusti/gsm8k-ban, sanggusti/gsm8k-bjn, sanggusti/gsm8k-min y sus variantes -rt (enlaces no verificados individualmente).
- Papers, blogs, repositorios y demos adicionales: no disponible.
