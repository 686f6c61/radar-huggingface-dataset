# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

Este checkpoint es un adaptador LoRA de ajuste supervisado (SFT) entrenado mediante RFT (Reinforcement Fine-Tuning) sobre el modelo base Qwen/Qwen3.5-2B, un modelo de lenguaje de 2.000 millones de parámetros con arquitectura Qwen3.5-text. Lo publica el usuario sanggusti como parte de un estudio denominado "native-preference-tuning" (configuración s01c_language_medium, semilla 66), orientado a evaluar el ajuste de modelos en tareas matemáticas (GSM8K) y su transferencia a idiomas de bajos recursos.

El modelo está especializado en razonamiento aritmético de tipo GSM8K y se entrena exclusivamente con datos en inglés (914 filas del dataset sanggusti/gsm8k-en-rft), pero su evaluación incluye pruebas cruzadas en indonesio (id), javanés (jv), minangkabau (min), sundanés (su) y banjar (bjn). Es relevante ahora porque documenta empíricamente cómo un ajuste LoRA en inglés afecta al rendimiento matemático en idiomas de bajos recursos, con métricas Wilson 95% y comparación frente al modelo base.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors compatible con transformers, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-text (transformer, arquitectura del modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | 2B (modelo base); adaptador LoRA con r=16 y alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (entrenamiento); evaluación en indonesio, javanés, minangkabau, sundanés y banjar |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros de la familia Qwen3.5. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, así como in_proj_qkv, in_proj_z, in_proj_a, in_proj_b y out_proj, lo que indica módulos de atención lineal o híbrida en el modelo base). El entrenamiento es de tipo RFT-SFT (Reinforcement Fine-Tuning seguido de SFT) con batch size 4, learning rate 2e-4, scheduler coseno, warmup ratio 0,03, 3 épocas, weight decay 0 y max_grad_norm 1,0. Se entrena sobre las entradas (train_on_inputs=True).

Los datos de entrenamiento provienen de sanggusti/gsm8k-en-rft (revisión 5c8d0bac), con 914 filas y cobertura 0,914, exclusivamente en inglés. La evaluación usa el scorer numeric_match_locale con temperatura 0,0 y 2048 tokens máximos, con intervalos Wilson 95% y comparación frente al modelo base fijado en el mismo split. Se evalúan condiciones nativas (idioma de entrenamiento = idioma de evaluación) y anclas en inglés sobre splits en otros idiomas, además de splits round-trip (rt).

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas matemáticos de varios pasos).
- Ajuste específico para responder en inglés en tareas matemáticas.
- Evaluación cruzada en idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés, banjar), aunque el entrenamiento es solo en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base Qwen3.5 puede tenerlo, pero no se documenta aquí.
- Capacidades multilingües: limitadas al inglés en entrenamiento; el rendimiento en otros idiomas se mide solo como transferencia.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de transferencia lingüística en matemáticas: usar el checkpoint para medir cómo un ajuste LoRA en inglés afecta al rendimiento en GSM8K traducido a javanés, sundanés, minangkabau o banjar, comparando con el modelo base mediante el scorer numeric_match_locale.
- Investigación en preference tuning de bajos recursos: reproducir el estudio s01c_language_medium con la semilla 66 y comparar deltas de precisión frente al base en los splits en y rt.
- Generación de soluciones paso a paso en inglés para problemas aritméticos: el modelo alcanza 0,7953 de precisión en el split nativo en inglés (1319 ejemplos), adecuado para prototipos de tutores matemáticos en inglés.
- Benchmarking de adaptadores LoRA: servir como referencia para comparar configuraciones de rango, alpha y módulos objetivo en modelos de 2B.
- Análisis de robustez multilingüe: emplear los splits round-trip (rt) para estudiar la degradación o mejora al reformular problemas entre idiomas.
- Docencia e investigación académica: artefacto de investigación con licencia MIT para estudiar el efecto del ajuste supervisado en la equidad lingüística de modelos pequeños.

## Benchmarks y rendimiento

Datos de la model card (scorer numeric_match_locale, temperatura 0,0, max tokens 2048, intervalos Wilson 95%, n=1319 por evaluación):

| Eval | Condición | Accuracy | Base | Delta |
|---|---|---|---|---|
| bjn | Ancla en inglés (entrenado en en) | 0,3647 [0,339; 0,391] | 0,3450 | +1,97 |
| bjn (rt) | Split round-trip | 0,6338 [0,607; 0,659] | ? | ? |
| en | Nativo (train y eval en inglés) | 0,7953 [0,773; 0,816] | 0,7908 | +0,45 |
| en (pro1) | Nativo en reinstanciación pro1 | 0,7400 [0,716; 0,763] | 0,7460 | -0,61 |
| id | Ancla en inglés | 0,6952 [0,670; 0,719] | 0,6619 | +3,34 |
| id (rt) | Split round-trip | 0,7271 [0,702; 0,750] | ? | ? |
| jv | Ancla en inglés | 0,2942 [0,270; 0,319] | 0,2350 | +5,91 |
| jv (rt) | Split round-trip | 0,6717 [0,646; 0,697] | ? | ? |
| min | Ancla en inglés | 0,2949 [0,271; 0,320] | 0,2775 | +1,74 |
| min (rt) | Split round-trip | 0,6543 [0,628; 0,679] | ? | ? |
| su | Ancla en inglés | 0,2805 [0,257; 0,305] | 0,2441 | +3,64 |
| su (rt) | Split round-trip | 0,6634 [0,637; 0,688] | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el modelo base es de 2B parámetros y el repo ocupa 3,9 GB en safetensors. Como referencia orientativa, un modelo de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información; por tamaño del modelo base (2B) es plausible en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: transformers (library_name declarado); endpoints_compatible según tags. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6 | 2B (base) + LoRA r=16 | no disponible | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible en esta ficha | Hugging Face |
| Otros adaptadores del estudio s01c_language_medium | 2B (base) + LoRA | no disponible | MIT (presumible) | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope".
- Entrenado solo en inglés (914 filas); el rendimiento en otros idiomas es transferencia y puede degradarse (por ejemplo, jv y min rondan 0,28-0,29 en el ancla en inglés).
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K; no hay evaluación en dominios distintos.
- Longitud de contexto no documentada; no se garantiza el manejo de entradas largas.
- Licencia MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias restricciones no reflejadas aquí.
- El delta frente al base es pequeño en inglés (+0,45) y negativo en la reinstanciación pro1 (-0,61), lo que sugiere que la mejora no es uniforme.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumirlas en producción.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Splits de evaluación: sanggusti/gsm8k-en@7b1298ef, sanggusti/gsm8k-id@4123fdb5, sanggusti/gsm8k-jv@2b92d78b, sanggusti/gsm8k-min@d468efb6, sanggusti/gsm8k-su@f1708e79, sanggusti/gsm8k-bjn@87328ed9, y sus variantes rt (enlaces en la model card del autor).
